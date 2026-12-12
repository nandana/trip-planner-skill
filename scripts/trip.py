"""Local snapshot checks and exports. No network, account or live calendar access."""
import argparse
import csv
import html
import json
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

import jsonschema

SCHEMA = Path(__file__).resolve().parents[1] / 'schemas' / 'trip.schema.json'


def validate(plan):
    jsonschema.Draft202012Validator(json.loads(SCHEMA.read_text())).validate(plan)
    people = set(plan['travelers'])
    seen = set()
    active = []
    for item in plan['activities'] + plan['expenses'] + plan['transfers']:
        key = item['id']
        if key in seen:
            raise ValueError('duplicate ID ' + key)
        seen.add(key)
    for a in plan['activities']:
        start, end = (datetime.fromisoformat(a[k]) for k in ('start', 'end'))
        if start >= end or not set(a['people']) <= people:
            raise ValueError('invalid interval or traveler in ' + a['id'])
        if a['status'] in ('selected', 'booked'):
            for b in active:
                if (set(a['people']).intersection(b['people'])
                        and start < datetime.fromisoformat(b['end'])
                        and end > datetime.fromisoformat(b['start'])):
                    raise ValueError('overlap ' + a['id'] + ' / ' + b['id'])
            active.append(a)
    balances = defaultdict(lambda: defaultdict(int))
    for e in plan['expenses']:
        if (e['payer'] not in people or not set(e['shares']) <= people
                or sum(e['shares'].values()) != e['amount']):
            raise ValueError('invalid payer or shares in ' + e['id'])
        ledger = balances[e['currency']]
        ledger[e['payer']] += e['amount']
        for name, share in e['shares'].items():
            ledger[name] -= share
    for t in plan['transfers']:
        pair = {t['sender'], t['recipient']}
        if len(pair) != 2 or not pair <= people:
            raise ValueError('invalid transfer ' + t['id'])
        ledger = balances[t['currency']]
        ledger[t['sender']] += t['amount']
        ledger[t['recipient']] -= t['amount']
    return sorted(active, key=lambda a: datetime.fromisoformat(a['start'])), balances


def settlements(balances):
    for currency, ledger in sorted(balances.items()):
        if sum(ledger.values()):
            raise ValueError('unbalanced currency ' + currency)
        due = [[k, -v] for k, v in sorted(ledger.items()) if v < 0]
        for name, amount in sorted(ledger.items()):
            while amount > 0:
                payer = due[-1]
                part = min(amount, payer[1])
                yield currency, payer[0], name, part
                amount -= part
                payer[1] -= part
                if not payer[1]:
                    due.pop()


def ics_text(text):
    return text.replace(chr(92), chr(92)*2).replace(',', chr(92)+',').replace(';', chr(92)+';')


def fold(line):
    part = ''
    for char in line:
        if len((part + char).encode()) > 75:
            yield part
            part = ' '
        part += char
    yield part


def calendar(plan, events):
    lines = ['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Trip Planner//Itinerary//EN']
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    for event in events:
        lines.extend(['BEGIN:VEVENT',f"UID:{plan['trip_id']}.{event['id']}@trip.invalid",
                      f"SEQUENCE:{plan['revision']}",'DTSTAMP:'+stamp])
        for key in ('start','end'):
            dt = datetime.fromisoformat(event[key]).astimezone(timezone.utc)
            lines.append('DT'+key.upper()+':'+dt.strftime('%Y%m%dT%H%M%SZ'))
        lines.extend(['SUMMARY:'+ics_text(event['title']), 'LOCATION:'+ics_text(event['place']),
                      'STATUS:'+('CONFIRMED' if event['status']=='booked' else 'TENTATIVE'),
                      'END:VEVENT'])
    lines.append('END:VCALENDAR')
    return ('\r\n'.join(x for line in lines for x in fold(line))+'\r\n').encode()


def page(plan, events):
    esc = html.escape
    title = esc(plan['title'])
    parts = [f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{title}</title>
<style>body{{margin:4% auto;padding:1rem;max-width:42rem;color:#15354a;font:17px/1.5 system-ui}}
article{{border-top:1px solid #abc;padding:1rem 0;break-inside:avoid}}h2{{margin:.25rem 0}}
b{{color:#00685c}}small{{color:#456}}@media print{{body{{margin:0}}}}</style>
<main><small>TRIP PLANNER / REVISION {plan['revision']}</small><h1>{title}</h1>"""]
    for a in events:
        parts.append(f"<article><b>{a['status'].upper()}</b><h2>{esc(a['title'])}</h2>"
                     f"{esc(a['place'])}<br><small>{a['start']} → {a['end']}</small></article>")
    return (''.join(parts)+'</main></html>').encode()


def maps(folder, events):
    marks = {}
    for a in events:
        if 'lat' not in a:
            print('Missing coordinates, omitted from map:', a['id'], file=sys.stderr)
            continue
        key = (a['place'].casefold().strip(), a['lat'], a['lon'])
        item = marks.setdefault(key, dict(name=a['place'],address=a.get('address',''),
            latitude=a['lat'],longitude=a['lon'],dates=[],activities=[],
            link='https://www.google.com/maps/search/?api=1&query='+quote(f"{a['lat']},{a['lon']}")))
        item['dates'].append(a['start'][:10])
        item['activities'].append(a['title'])
    root = ET.Element('kml',xmlns='http://www.opengis.net/kml/2.2')
    doc = ET.SubElement(root,'Document')
    features = []
    with (folder/'places.csv').open('w',encoding='utf-8-sig',newline='') as f:
        out = csv.writer(f)
        out.writerow(['name','address','latitude','longitude','dates','activities','link'])
        for item in marks.values():
            for k in ('dates','activities'):
                item[k] = ' | '.join(dict.fromkeys(item[k]))
            out.writerow(["'"+v if isinstance(v,str) and v.lstrip().startswith(('=','+','-','@'))
                          else v for v in item.values()])
            coords = [item['longitude'],item['latitude']]
            features.append(dict(type='Feature',geometry=dict(type='Point',coordinates=coords),properties=item))
            mark = ET.SubElement(doc,'Placemark')
            ET.SubElement(mark,'name').text = item['name']
            ET.SubElement(mark,'description').text = html.escape(item['dates']+' • '+item['activities'])
            ET.SubElement(ET.SubElement(mark,'Point'),'coordinates').text = ','.join(map(str,coords))
    (folder/'places.geojson').write_text(json.dumps(dict(type='FeatureCollection',features=features)),encoding='utf-8')
    ET.ElementTree(root).write(folder/'places.kml',encoding='utf-8',xml_declaration=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', type=Path)
    parser.add_argument('--out', type=Path, help='new private folder for offline exports')
    parser.add_argument('--pdf-font', type=Path, help='optional local TrueType font for PDF')
    parser.add_argument('--traveler', help='export only events attended by this alias')
    args = parser.parse_args()
    if args.pdf_font and not args.out:
        parser.error('--pdf-font requires --out')
    plan = json.loads(args.file.read_text(encoding='utf-8'))
    events, balances = validate(plan)
    print(len(events),'active events. Proposed settlements in minor units:')
    for currency, sender, recipient, amount in settlements(balances):
        print(currency, sender, '->', recipient, amount)
    if args.traveler:
        if args.traveler not in plan['travelers']:
            parser.error('unknown traveler')
        events = [e for e in events if args.traveler in e['people']]
    if args.out:
        args.out.mkdir(mode=0o700, parents=True, exist_ok=False)
        (args.out/'plan.ics').write_bytes(calendar(plan, events))
        (args.out/'plan.html').write_bytes(page(plan, events))
        maps(args.out, events)
        if args.pdf_font:
            try:
                from print_plan import render
                render(args.out/'plan.pdf', plan, events, args.pdf_font)
            except ImportError:
                sys.exit('PDF requires reportlab. Other exports are saved.')


if __name__ == '__main__':
    try:
        main()
    except jsonschema.ValidationError as exc:
        sys.exit('Invalid field at '+exc.json_path+' ('+str(exc.validator)+')')
    except (ValueError, OSError, OverflowError) as exc:
        sys.exit(str(exc))

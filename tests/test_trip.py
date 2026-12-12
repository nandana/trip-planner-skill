import csv
import json
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree
import jsonschema
from scripts import trip

class Checks(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads(Path('examples/group.json').read_text())
        self.a = self.plan['activities']

    def test_splits_and_transfer(self):
        events, ledger = trip.validate(self.plan)
        self.assertEqual(len(events),3)
        self.assertEqual(ledger['EUR'],{'A':4000,'B':-1000,'C':-3000})
        self.assertEqual(sorted(trip.settlements(ledger)),[('EUR','B','A',1000),('EUR','C','A',3000)])

    def test_currency_isolation(self):
        self.plan['expenses'][1]['currency']='USD'
        self.assertEqual(set(trip.validate(self.plan)[1]),{'EUR','USD'})

    def test_overlap(self):
        self.a[1]['people'].append('A')
        with self.assertRaisesRegex(ValueError,'overlap'):
            trip.validate(self.plan)

    def test_cancelled(self):
        self.a[0]['status']='cancelled'
        self.assertEqual(len(trip.validate(self.plan)[0]),2)

    def test_bad_amount(self):
        self.plan['expenses'][0]['amount']+=1
        with self.assertRaisesRegex(ValueError,'shares'):
            trip.validate(self.plan)

    def test_unknown_person(self):
        self.a[0]['people']=['unknown']
        with self.assertRaises(ValueError):
            trip.validate(self.plan)

    def test_duplicate_id(self):
        self.a[0]['id']='art'
        with self.assertRaisesRegex(ValueError,'duplicate'):
            trip.validate(self.plan)

    def test_missing_zone(self):
        self.a[0]['start']='2027-05-15T08:30:00'
        with self.assertRaises(jsonschema.ValidationError):
            trip.validate(self.plan)

    def test_invalid_coords(self):
        self.a[0]['lat']=91
        with self.assertRaises(jsonschema.ValidationError):
            trip.validate(self.plan)

    def test_calendar(self):
        self.a[0]['title']='É'*90+', test'
        data=trip.calendar(self.plan,trip.validate(self.plan)[0])
        self.assertIn(b'DTSTART:20270515T073000Z',data)
        self.assertEqual(data.count(b'BEGIN:VEVENT'),3)
        self.assertNotIn(b'Indoor backup',data)
        self.assertTrue(all(len(x)<=75 for x in data.splitlines()))
        self.assertIn('É'*90,data.decode().replace('\r\n ',''))

    def test_escaped_exports(self):
        self.a[0]['title']='<script>alert(1)</script>'
        self.a[0]['place']='=1+1'
        events=trip.validate(self.plan)[0]
        self.assertNotIn(b'<script>',trip.page(self.plan,events))
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)
            trip.maps(p,events+events)
            features=json.loads((p/'places.geojson').read_text())['features']
            self.assertEqual(len(features),3)
            self.assertEqual(features[0]['geometry']['coordinates'],[-9.136,38.706])
            self.assertEqual(len(ElementTree.parse(p/'places.kml').findall('.//{*}Placemark')),3)
            with (p/'places.csv').open(encoding='utf-8-sig') as f:
                self.assertEqual(list(csv.reader(f))[1][0],"'=1+1")

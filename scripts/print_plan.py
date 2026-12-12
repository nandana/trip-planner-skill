"""Optional printable itinerary with an explicitly supplied Unicode font."""
from html import escape

def render(path, plan, events, font):
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.colors import HexColor
    from reportlab.lib.pagesizes import A4
    from reportlab.platypus import SimpleDocTemplate, Paragraph, KeepTogether, HRFlowable

    face = TTFont('LocalTripFont', str(font))
    text = plan['title'] + ''.join(e['title']+e['place'] for e in events)
    if any(ord(c) not in face.face.charToGlyph for c in text):
        raise ValueError('Choose a font covering all itinerary characters')
    pdfmetrics.registerFont(face)
    doc = SimpleDocTemplate(str(path),pagesize=A4,title='Trip itinerary',author='Trip Planner',
                            leftMargin=44,rightMargin=44,topMargin=42,bottomMargin=42)
    def line(value,size=11,color='#17384C'):
        return Paragraph(escape(value),ParagraphStyle('row',fontName='LocalTripFont',
                         fontSize=size,leading=size*1.35,textColor=HexColor(color),spaceAfter=7))
    teal = '#12685D'
    story = [line('TRIP PLANNER   /   REVISION '+str(plan['revision']),10,teal),
             line(plan['title'],22),line('Local times with UTC offsets',10)]
    for a in events:
        start,end = (a[k].replace('T',' ') for k in ('start','end'))
        story.append(KeepTogether([HRFlowable(width='100%',color=HexColor('#B9CDD2'),spaceBefore=10,spaceAfter=12),
                    line(a['status'].upper(),10,teal),line(a['title'],16),
                    line(a['place']),line(start+'  to  '+end,10)]))
    doc.build(story)

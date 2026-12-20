"""Responsive tables, headings and scrolling for the two SLC language editions."""
from lxml import etree

FORMS = {
    'bn': ('দশা', 'টুরিং যন্ত্রের নির্দেশ। ফাঁকা ঘরে কোনো নির্দেশ নেই।',
           'গ্রিক বর্ণমালা', ('নাম', 'ছোট হরফ', 'বড় হরফ'), 'প্রধান অপারেটর'),
    'mr': ('अवस्था', 'ट्यूरिंग यंत्राच्या सूचना. रिकाम्या घरात कोणतीही सूचना नाही.',
           'ग्रीक वर्णमाला', ('नाव', 'लहान अक्षर', 'मोठे अक्षर'), 'मुख्य संकारक'),
}

CSS = """
.olpcovertitle h1 { margin: .25em auto; font-size: 2rem; }
.olp-wide-equation, .olp-table-scroll { display: block; max-width: 100%; overflow-x: auto; padding: .2em .08em; }
.olp-wide-equation { margin-block: .65rem; }
.olp-wide-equation math[display="block"] { overflow: visible; max-width: none; margin-block: .25rem; }
.olp-inline-wide { display: inline-block; vertical-align: middle; max-width: 100%; overflow-x: auto; }
.olp-table-scroll table { margin: .3em auto; }
.olp-table-scroll caption { font-weight: bold; margin-bottom: .65em; }
.olp-table-scroll th { text-align: start; }
math mtable[rowlines="solid solid"] > mtr:nth-child(2) > mtd {
  border-top: 1px solid currentColor;
  border-bottom: 1px solid currentColor;
  padding: 0;
  font-size: .14em;
  height: 1em;
  line-height: 1;
}
math:lang(bn) mtext { font-family: "Noto Serif Bengali", serif; }
math:lang(mr) mtext { font-family: "OpenLogic Marathi Serif", serif; }
.olp-alphabet td, .olp-alphabet th { border-bottom: 1px solid #999; }
.olp-table-scroll, .olp-inline-wide, .olp-wide-equation { scrollbar-width: auto; }
a { overflow-wrap: anywhere; }
:focus-visible { outline: .15em solid currentColor; outline-offset: .15em; }
@media (max-width: 36em) {
  .olp-table-scroll td, .olp-table-scroll th { padding: .25em; }
  .olp-table-scroll table { font-size: .95em; }
  .olp-inline-wide { display: block; margin-block: .35rem; }
  .olp-native-figure img { width: 100% !important; height: auto; }
  blockquote { margin-inline: .5em; }
}
"""
def enclose(node, tag, css, focus=False):
    parent = node.getparent()
    box = etree.Element(tag, attrib={'class':css})
    if focus:
        box.set('tabindex','0')
    box.tail = node.tail
    node.tail = None
    parent.replace(node, box)
    box.append(node)
    return box

def reading_view(doc, profile, widths):
    lang = doc.get('lang').split('-')[0]
    state, legend, greek, headings, operator = FORMS[lang]
    title, = doc.xpath('//div[@class="olpcovertitle"]/p')
    title.tag = 'h1'
    depth = 0
    for node in doc.xpath('//h1|//h2|//h3|//h4|//h5|//h6'):
        if node.tag == 'h6':
            node.tag = 'h4' if node.get('id','').startswith('olp-reading-') else 'h3'
        if int(node.tag[1]) > depth + 1:
            raise ValueError('Missing parent heading')
        depth = int(node.tag[1])
    tables = doc.xpath('//table')
    if len(tables)!=8:
        raise ValueError('Check the SLC table sequence')
    kinds, *pairs, tape, letters = tables
    cols = kinds.xpath('./thead/tr/th')
    if len(cols)!=3 or operator not in cols[0].text:
        raise ValueError('Check the table of principal operators')
    for cell in cols:
        cell.set('scope','col')
    for pair in pairs:
        rows = pair.xpath('./tbody/tr')
        if len(rows)!=2 or not all(len(row)==1 and len(row.xpath('.//math'))==1 for row in rows):
            raise ValueError('Check the pairs of inference rules')
        pair.set('role','presentation')
    rows = tape.xpath('./tbody/tr')
    if len(rows)!=3 or not all(len(row)==5 for row in rows):
        raise ValueError('Expected two states and three tape symbols')
    for i, row in enumerate(rows):
        if len(row[-1]) or (row[-1].text or '').strip():
            raise ValueError('Nonempty spacer')
        row.remove(row[-1])
        for j, cell in enumerate(row):
            if i==0 or j==0:
                cell.tag='th'
                cell.set('scope','row' if i else 'col')
                if i==j==0:
                    cell.text=state
    cap = etree.Element('caption')
    cap.text = legend
    tape.insert(0,cap)
    header = etree.Element('thead')
    header.append(rows[0])
    tape.insert(1,header)
    rows = letters.xpath('./tbody/tr')
    if len(rows)!=12 or not all(len(row)==6 for row in rows):
        raise ValueError('Expected 24 Greek letters')
    letters.set('class','olp-alphabet')
    cap = etree.Element('caption')
    cap.text = greek
    letters.insert(0,cap)
    header = etree.Element('thead')
    tr = etree.SubElement(header,'tr')
    for j, name in enumerate(headings * 2):
        etree.SubElement(tr,'th',scope='col',id='olp-greek-col-'+str(j)).text=name
    letters.insert(1,header)
    for i,row in enumerate(rows):
        for start in [0,3]:
            start_label = 'olp-greek-letter-'+str(i+(12 if start else 0))
            row[start].tag = 'th'
            row[start].set('id',start_label)
            row[start].set('headers','olp-greek-col-'+str(start))
            for j in [start+1,start+2]:
                row[j].set('headers',start_label+' olp-greek-col-'+str(j))
    for tab in [kinds,tape,letters]:
        enclose(tab,'div','olp-table-scroll',True)
    formulas = doc.xpath('//math')
    if len(formulas)!=widths['count']:
        raise ValueError('Recalculate formula widths for this text')
    for i in widths['wide']:
        math = formulas[i]
        if math.getparent().tag != 'p':
            raise ValueError('Review wide equation placement')
        klass = 'olp-wide-equation' if math.get('display')=='block' else 'olp-inline-wide'
        enclose(math,'span',klass,i in widths['keyboard'])
    style, = doc.xpath('//head/style')
    style.text += CSS
    for k in ('css','epub_css'):
        if k in profile:
            profile[k] += CSS
    profile['modified']='2026-12-19T23:25:00Z'


def tape_outline(data):
    """Outline the scanned square directly on the existing tape grid."""
    from hashlib import sha256
    import re
    if sha256(data).hexdigest() not in {
        'd7ac203a75b4c8e83a17cd70bc8ebb3a0988e7e874a45ef621b2efd0c5106501',
        'f90736942b154d0ab92d7c9ea0d578cf56ab605a6e9cadce3414654d551e1dca',
    }:
        raise ValueError('Check the three head positions against the tape')
    root = etree.fromstring(data)
    ns = '{http://www.w3.org/2000/svg}'
    def vertical(line):
        a,b,c,d,tx,ty = map(float,re.findall(r'[-.0-9]+',line.get('transform')))
        x,y,u,v = map(float,re.findall(r'[-.0-9]+',line.get('d')))
        if b or c or x!=u:
            raise ValueError('Expected a vertical cell edge')
        return a*x+tx,d*y+ty,d*v+ty
    # After the left marker, scan the second numeral in states q1 and q2.
    # In state q3 scan the third numeral while retaining the written zero.
    for i,j in [(4,20),(25,42),(48,64)]:
        x,y,end = vertical(root[i])
        right,_,_ = vertical(root[i+1])
        if not (root[j].xpath('.//*[local-name()="use"]') and x<right and y<end):
            raise ValueError('Tape mask or grid absent')
        thick = (right-x)*0.13
        shape = etree.Element(ns+'rect', fill='none', stroke='#125f99',
                              x=str(x),y=str(y),width=str(right-x),height=str(end-y),
                              rx=str(thick*1.6),ry=str(thick*1.6))
        shape.set('stroke-width',str(thick))
        root.replace(root[j],shape)
    defs = root[0]
    for child in list(defs):
        if child.get('id') not in ('clip-0','clip-3','clip-6'):
            defs.remove(child)
    for path in root:
        if path.get('fill')=='rgb(50%, 50%, 50%)':
            path.set('fill','#35475a')
    return etree.tostring(root, encoding='utf-8')

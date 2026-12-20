"""Bidirectional links between course summaries and localized glossary entries."""
import re
from lxml import etree

def summary_terms(text,inputs,entries):
    rx=re.compile(r'\\olpTerm\{([^}]+)}\{([^{}]+)}')
    seen=[]
    pages=[]
    for number in (1,2,3,4,6,7,8,10,11,12,14,15):
        source=inputs.text(inputs.book+'/include/summary-'+str(number)+'.tex')
        for key,label in rx.findall(source):
            if key not in entries:raise ValueError('unrecognized source term '+key)
            seen.append((key,label));pages.append(number)
    if rx.findall(text)!=seen or len(seen)!=67 or len(set(k for k,l in seen))!=61:
        raise ValueError('different selected glossary terms or label order')
    result=[]
    def term(m):
        key,label=m.groups()
        result.append(dict(key=key,chapter=pages[len(result)],label=label,target=entries[key]['anchor']))
        return r'\hyperlink{'+entries[key]['anchor']+r'}{\emph{'+label+'}}'
    # Keep the print-only no-break box out of the fluid paragraph.
    text=re.sub(r'\\mbox\{(\\olpTerm\{finsequence}\{[^{}]+})}',r'\1',text)
    out=rx.sub(term,text)
    if out.count(r'\olpFolioLinks')!=1 or out.count(r'\nocite{Frege1953}')!=1:
        raise ValueError('book navigation or bibliography selection differs')
    if '{Frege1953}' not in inputs.witness_text('bbl'):
        raise ValueError('1953 Frege edition absent from native bibliography')
    return out.replace(r'\olpFolioLinks','').replace(r'\nocite{Frege1953}',''),result

def bind_summary_links(document,receipt,links):
    records=receipt.get('summary_links',[])
    locale=receipt.get('locale')
    if not records:return
    translated={'bn':'সারাংশ','mr':'सारांश'}[locale]
    for i,(r,link) in enumerate(zip(records,links),1):
        if link.get('href')!='#'+r['target'] or link.get('id'):
            raise ValueError('misbound glossary link')
        anchor='summary-term-'+str(i)
        link.set('id',anchor)
        term=document.xpath('//dt[@id=$v]',v=r['target'])
        if len(term)!=1:raise ValueError('missing localized term')
        body=term[0].getnext()
        if body.tag!='dd':raise ValueError('missing definition')
        refs=body.xpath('./p[@class="glossary-returns"]')
        parent=refs[0] if refs else etree.SubElement(body,'p',{'class':'glossary-returns'})
        chapter=str(r['chapter'])
        if locale=='mr':chapter=chapter.translate(str.maketrans('0123456789','०१२३४५६७८९'))
        if len(parent):parent[-1].tail=' · '
        etree.SubElement(parent,'a',{'href':'#'+anchor}).text=translated+' '+chapter
    if len(document.xpath('//a[starts-with(@href,"#summary-term-")]'))!=len(records):
        raise ValueError('incomplete glossary return links')

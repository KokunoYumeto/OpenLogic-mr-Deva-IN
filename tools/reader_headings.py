"""Project structural headings from the revised unit declarations.

Only heading arguments are changed. Stable part/chapter IDs identify the
source declaration; this never substitutes ordinary prose or formula text.
"""

def _olp_live_path(base, *parts):
    """Resolve edition-relative inputs after the audited locale migration."""
    import json as _olp_json
    from pathlib import Path as _olp_Path
    relative = _olp_Path(*parts).as_posix()
    mapping = _olp_json.loads((base / 'LIVE_PATH_MAP.json').read_text(encoding='utf-8'))
    destination = mapping['relative_files'].get(relative)
    if destination is None:
        destination = relative
        for old, new in sorted(mapping['relative_directories'].items(), key=lambda item: len(item[0]), reverse=True):
            if relative == old or relative.startswith(old + '/'):
                destination = new + relative[len(old):]
                break
    return base / destination

from pathlib import Path
import re
from reader_terms import read_edition_text


def active(text):
    return re.sub(r'(?<!\\)%[^\n]*', '', text)


def argument(text, start):
    while start < len(text) and text[start].isspace():
        start += 1
    if start >= len(text) or text[start] != '{':
        raise ValueError(('Expected heading argument', text[start:start+90]))
    depth=1; end=start+1
    while end < len(text) and depth:
        if text[end] == '\\':
            end += 2
            continue
        if text[end] == '{': depth += 1
        elif text[end] == '}': depth -= 1
        end += 1
    if depth: raise ValueError('Unbalanced heading argument')
    return text[start+1:end-1], start, end


def declarations(root, manifest):
    result={}
    for uid,row in manifest.items():
        path=_olp_live_path(root, row['source_path'])
        raw=active(read_edition_text(path, encoding='utf-8'))
        for m in re.finditer(r'\\ol(part|chapter)\b',raw):
            kind=m.group(1); pos=m.end(); args=[]
            for _ in range(2 if kind=='part' else 3):
                value,begin,pos=argument(raw,pos);args.append(value)
            key=(kind,':'.join(args[:-1])); value={'unit':uid,'title':args[-1],'path':str(path.relative_to(root))}
            if key in result and result[key]['title'] != value['title']:
                # Wrapper alternatives can intentionally share an identifier.
                result[key].setdefault('alternatives',[]).append(value)
            else: result.setdefault(key,value)
    return result


def project_source_headings(root,manifest,text):
    source=declarations(root,manifest)
    matches=list(re.finditer(r'(?m)^\\(part|chapter)\{',text))
    changes=[]; checked=[]; unmapped=[]; edits=[]; in_supplement=False
    for i,m in enumerate(matches):
        kind=m.group(1)
        title,begin,end=argument(text,m.end()-1)
        stop=matches[i+1].start() if i+1<len(matches) else len(text)
        region=text[end:stop]
        if kind=='part':
            direct=re.search(r'\\label\{([^:{}]+):(?:::)?part\}',region)
            if direct:
                ident=direct.group(1)
            else:
                # Two received part headings have no own label; identify the
                # stable part ID of their first represented chapter/section.
                future=text[end:]
                found=re.search(r'\\label\{([^:{}]+):[^:{}]+:(?::chap|[^{}]+:sec)\}',future)
                ident=found.group(1) if found else None
            in_supplement=(ident=='supp')
        else:
            direct=re.search(r'\\label\{([^:{}]+:[^:{}]+):{1,2}chap\}',region)
            if direct:ident=direct.group(1)
            else:
                found=re.search(r'\\label\{([^:{}]+:[^:{}]+):[^{}:]+:sec\}',region)
                ident=found.group(1) if found else None
        source_ident={"lam:ldf":"lam:rep", "nml:axs":"nml:prf"}.get(ident,ident) if kind=="chapter" else ident
        key=(kind,source_ident)
        if in_supplement or key not in source:
            unmapped.append({'kind':kind,'id':ident,'title':title,'reason':'supplementary editorial grouping' if in_supplement else 'no corresponding unit declaration'})
            continue
        declaration=source[key]
        if declaration.get('alternatives'):
            # Match an already selected alternate title where possible.
            choices=[declaration]+declaration['alternatives']
            selected_driver={("part","sfr"):"OLP-0003", ("chapter","fol:syn"):"OLP-0149"}.get(key)
            exact=[d for d in choices if d["unit"]==selected_driver] if selected_driver else [d for d in choices if d["title"]==title]
            if exact:declaration=exact[0]
            elif len({d['title'] for d in choices})>1:
                raise ValueError(('Ambiguous structural heading',key,choices))
        record={'kind':kind,'id':ident,'unit':declaration['unit'],'old':title,'new':declaration['title']}
        checked.append(record)
        if title != declaration['title']:
            edits.append((begin+1,end-1,declaration['title']));changes.append(record)
    for start,end,new in reversed(edits):text=text[:start]+new+text[end:]
    return text,{'schema':'openlogic-mr-revised-source-headings/1','checked':checked,'changed':changes,'unmapped':unmapped}

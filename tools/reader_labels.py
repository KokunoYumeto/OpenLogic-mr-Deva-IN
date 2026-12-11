"""Label availability for the complete edition, independent of assembly order.

Early legacy assemblers originally treated later chapters as absent. The full
reader includes those chapters, so conditional text must consult the complete
source inventory. Stable source IDs are preserved; this does not infer section
membership from a chapter driver's ID.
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
import json,re
from reader_headings import argument

def select_complete_conditionals(text,root):
    keys=complete_label_keys(root)
    marker=r'\oliflabeldef'
    while marker in text:
        start=text.index(marker);pos=start+len(marker);args=[]
        for _ in range(3):
            value,begin,pos=argument(text,pos);args.append(value)
        text=text[:start]+args[1 if args[0] in keys else 2]+text[pos:]
    return text

def complete_label_keys(root):
    manifest=[json.loads(s) for s in (root/'provenance/SOURCE_MANIFEST.jsonl').read_text().splitlines() if s]
    keys=set()
    for row in manifest:
        text=(_olp_live_path(root, row['source_path'])).read_text(encoding='utf-8')
        text=re.sub(r'(?<!\\)%[^\n]*','',text)
        fid=re.search(r'\\olfileid(?:\[mr\])?\{([^{}]+)\}\{([^{}]+)\}\{([^{}]+)\}',text)
        if fid:
            prefix=':'.join(fid.groups())
            keys.add(prefix+':sec')
            keys.update(prefix+':'+label for label in re.findall(r'\\ollabel(?:\[[^]]*\])?\{([^{}]+)\}',text))
        for part,chapter in re.findall(r'\\olchapter\{([^{}]+)\}\{([^{}]+)\}',text):
            keys.update([part+':'+chapter+':chap',part+':'+chapter+'::chap'])
        for part in re.findall(r'\\olpart\{([^{}]+)\}',text):
            keys.update([part+':part',part+':::part'])
        keys.update(re.findall(r'\\label\{([^{}]+)\}',text))
    return keys

def resolve_reader_references(text):
    """Resolve retained forward references and the legacy chapter-colon forms."""
    keys=set(re.findall(r'\\label\{([^{}]+)\}',text))
    changes=[]
    def ref(m):
        key=m[1];actual=key
        if key not in keys and key.endswith('::chap') and key[:-6]+':chap' in keys:
            actual=key[:-6]+':chap'
        if key not in keys and key.endswith(':chap') and key[:-5]+'::chap' in keys:
            actual=key[:-5]+'::chap'
        if actual in keys:
            if actual!=key:changes.append({'source':key,'reader':actual})
            return r'\ref{'+actual+'}'
        return m[0]
    return re.sub(r'\\readerexternalref\{([^{}]+)\}',ref,text),changes

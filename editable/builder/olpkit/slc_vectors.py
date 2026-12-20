"""Match a TeX diagram with its earlier native vector across line-ending conventions."""
from .nativefigures import extract_native_figures,sha
from .figurebinding import checked_asset

def match_line_endings(text,exports):
    def canonical(v):
        return '\n'.join(line.rstrip(' \t') for line in v.replace('\r\n','\n').split('\n'))
    known={}
    for folder,record in exports:
        for entry in record['figures']:
            data=checked_asset(folder,entry['source_file'],entry['source_sha256'])
            v=data.decode('utf-8').replace('\r\n','\n')
            if '\r' in v:raise ValueError('unexpected line separator')
            known.setdefault(canonical(v),set()).add(v)
    changes=[];edits=[]
    for fig in extract_native_figures(text):
        source=fig['source_tex']
        options=known.get(canonical(source),set())
        if not options or source in options:continue
        if len(options)!=1:raise ValueError('ambiguous vector source')
        exact=next(iter(options))
        if text[fig['char_start']:fig['char_end']]!=source:raise ValueError('figure span')
        edits.append((fig['char_start'],fig['char_end'],exact))
        changes.append(dict(index=fig['index'],source=sha(source.encode()),matched=sha(exact.encode())))
    for a,b,v in reversed(edits):text=text[:a]+v+text[b:]
    return text,changes

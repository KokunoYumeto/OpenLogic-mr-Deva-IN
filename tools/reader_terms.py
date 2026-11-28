"""Canonical, token-aware Marathi term projection for the standalone reader.

Only source term tokens and their explicit Marathi postpositions are expanded.
Ordinary prose, formula identifiers, source files, and content hashes are not
rewritten. All assembler paths use the same localized configuration.
"""
from pathlib import Path
from functools import lru_cache
import re

ROOT = Path(__file__).resolve().parents[1]
CONTENT = (ROOT/'mr/content').resolve()
CONFIG = ROOT/'courses/sets-logic-computation/locale/open-logic-config.sty'
DECL = re.compile(r'(?m)^\\mrsettexttoken\{([^{}]+)\}\{([^{}]+)\}\{([^{}]+)\}')
OBLIQUE = re.compile(r'(?m)^\\mrsettokenoblique\{([^{}]+)\}\{([^{}]+)\}\{([^{}]+)\}')
POST = r'(?:पासून|पैकी|साठी|मध्ये|वरील|वरून|विषयी|बद्दल|कडून|कडे|पर्यंत|सारख्या|सारखे|सारखा|सारखी|च्या|चा|ची|चे|ला|ना|ने|नी|शी|वर|खाली|त)'
TOKEN = re.compile(
    r'(?P<comment>(?<!\\)%[^\n]*)'
    r'|(?P<token>!!(?:\^?a|\^)?\{(?P<name>[^{}]+)\}(?P<suffix>[sd])?)'
    r'(?:(?P<space>\s*)(?P<post>'+POST+r')(?=$|[\s~.,;:!?}\])]))?'
    r'|\\(?:use|print)token\{(?P<form>[^{}]+)\}\{(?P<explicit>[^{}]+)\}'
    r'(?:(?P<explicit_space>\s*)(?P<explicit_post>'+POST+r')(?=$|[\s~.,;:!?}\])]))?', re.S)

@lru_cache(maxsize=1)
def forms():
    text=CONFIG.read_text(encoding='utf-8')
    direct={k:(s,p) for k,s,p in DECL.findall(text)}
    oblique={k:(s,p) for k,s,p in OBLIQUE.findall(text)}
    direct['sentences']=('वाक्ये','वाक्ये')
    return direct,oblique

def project_terms(text):
    direct,oblique=forms()
    def replace(match):
        if match['comment'] is not None:return match[0]
        key=' '.join((match['name'] or match['explicit']).split())
        if key not in direct:raise ValueError(f'Unconfigured Marathi term token: {key!r}')
        plural=match['suffix']=='s' if match['name'] else match['form'] in ('p','P','oblique plural')
        post=match['post'] or match['explicit_post']
        space=match['space'] if match['name'] else match['explicit_space']
        if match['explicit']:
            form=' '.join(match['form'].split())
            if form.startswith('oblique'):
                if key not in oblique:raise ValueError(f'Missing oblique token: {key!r}')
                if plural and post=='ने':post='नी'
                if plural and post=='ला':post='ना'
                return oblique[key][plural]+(post or '')
            if form in ('a','A'):return ''
            if form not in ('s','S','p','P','d','D'):
                raise ValueError(f'Unknown token form: {form!r}')
        if post and key in oblique:
            if plural and post=='ने':post='नी'
            if plural and post=='ला':post='ना'
            return oblique[key][plural]+post
        return direct[key][plural]+((space or '')+post if post else '')
    return TOKEN.sub(replace,text)

def read_edition_text(path, *args, **kwargs):
    path=Path(path)
    text=path.read_text(*args, **kwargs)
    return project_terms(text) if path.resolve().is_relative_to(CONTENT) else text

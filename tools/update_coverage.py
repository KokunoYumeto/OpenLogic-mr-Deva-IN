#!/usr/bin/env python3
"""Auditable complete-reader coverage adapter; Python 3.11, standard library.

New code: MIT. Generated TeX adapters: MIT. Content remains CC BY 4.0.

Integration API: apply_coverage(package, upstream, units_tsv). ``package`` has
``lid``, an ``after`` mapping of repository-relative paths to bytes, and
``set(path, bytes_or_text, reason)``. No content/ entry is changed.

The installed copy, tools/update_coverage.py, regenerates the TeX dispatch
table from the editable content files. It also checks actual recorder and
inclusion logs: --audit open-logic-complete. A read of a source file alone is
not counted as a rendered heading; heading events are checked separately.
"""
from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
import hashlib
import io
import json
from pathlib import Path
import posixpath
import re
import sys


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def uncomment(text: str) -> str:
    result = []
    for line in text.splitlines(keepends=True):
        end = len(line)
        for i, char in enumerate(line):
            if char != '%':
                continue
            j = i - 1
            while j >= 0 and line[j] == '\\':
                j -= 1
            if (i - 1 - j) % 2 == 0:
                end = i
                break
        result.append(line[:end] + ('\n' if end < len(line) and line.endswith('\n') else ''))
    return ''.join(result)


def space(text: str, pos: int) -> int:
    while pos < len(text) and text[pos].isspace():
        pos += 1
    return pos


def group(text: str, pos: int, opening: str = '{') -> tuple[str, int]:
    pos = space(text, pos)
    if text[pos:pos + 1] != opening:
        raise ValueError(f'Expected {opening!r} near {text[pos:pos + 50]!r}')
    closing = '}' if opening == '{' else ']'
    begin = pos + 1
    depth, braces, pos = 1, 0, pos + 1
    while pos < len(text):
        c = text[pos]
        if c == '\\':
            pos += 2
            continue
        if opening == '[':
            if c == '{':
                braces += 1
            elif c == '}':
                braces -= 1
            elif not braces and c == '[':
                depth += 1
            elif not braces and c == ']':
                depth -= 1
        else:
            if c == opening:
                depth += 1
            elif c == closing:
                depth -= 1
        if not depth:
            return text[begin:pos], pos + 1
        pos += 1
    raise ValueError('Unterminated TeX argument')


def optional(text: str, pos: int) -> tuple[str | None, int]:
    pos = space(text, pos)
    return group(text, pos, '[') if text[pos:pos + 1] == '[' else (None, pos)


@dataclass(frozen=True)
class Edge:
    command: str
    star: bool
    directory: str | None
    filename: str
    section: str
    target: str

    def key(self, unit: str) -> str:
        if self.command == 'subfile':
            return unit + '|S|' + self.filename
        return '|'.join((unit, 'O', str(int(self.star)), self.directory or '', self.filename))


def edges(source: str, current: str) -> list[Edge]:
    source = uncomment(source)
    if '\\begin{document}' in source:
        source = source.split('\\begin{document}', 1)[1]
    result = []
    for m in re.finditer(r'\\(olimport|subfile)(?![A-Za-z@])', source):
        command = m[1]
        pos = space(source, m.end())
        star = command == 'olimport' and source[pos:pos + 1] == '*'
        directory, pos = optional(source, pos + int(star)) if command == 'olimport' else (None, pos)
        filename, pos = group(source, pos)
        section, pos = optional(source, pos) if command == 'olimport' else ('inherit', pos)
        if not re.fullmatch(r'[A-Za-z0-9_./-]+', filename) or (directory is not None and not re.fullmatch(r'[A-Za-z0-9_./-]+', directory)):
            raise ValueError(f'Nonliteral import needs an explicit adapter in {current}: {filename}')
        base = 'content' if star and directory is not None else posixpath.dirname(current)
        target = posixpath.normpath(posixpath.join(base, directory or '', filename))
        if not target.endswith('.tex'):
            target += '.tex'
        if not target.startswith('content/'):
            raise ValueError(f'Import escapes content: {current} -> {target}')
        result.append(Edge(command, star, directory, filename, section or 'section', target))
    return result


def heading_kind(source: str) -> str:
    source = uncomment(source)
    if '\\begin{document}' in source:
        source = source.split('\\begin{document}', 1)[1]
    m = re.search(r'\\ol(part|chapter|section)(?![A-Za-z@])', source)
    return m[1] if m else 'body'


def detached_namespace(path: str, upstream: Path, unit: str) -> tuple[str, str, str]:
    """Use the source chapter's identifiers for an otherwise detached body.

    This keeps partial references such as [seq][inv] in proof theory bound to
    the original part. Inline imports never use this fallback namespace.
    """
    parent = Path(path).parent
    candidates = [parent / (parent.name + '.tex'), parent / (parent.name + '-complete.tex')]
    for candidate in candidates:
        file = upstream / candidate
        if not file.is_file():
            continue
        source = uncomment(file.read_text(encoding='utf-8-sig'))
        match = re.search(r'\\olchapter(?![A-Za-z@])', source)
        if match:
            _, pos = optional(source, match.end())
            part, pos = group(source, pos); chapter, pos = group(source, pos)
            return part, chapter, 'extra-' + unit
    return 'coverage', 'extra', unit


def tsv_units(path: Path) -> list[dict]:
    with path.open(encoding='utf-8-sig') as stream:
        rows = list(csv.DictReader(stream, delimiter='\t'))
    return [{'id': row['unit'], 'path': row['path in content/']} for row in rows]


SUPPORT = r'''% Generated coverage interface. Original content files are opened directly.
% MIT. Regenerate the map with python3 tools/update_coverage.py.
\makeatletter
\newif\ifolpcovextra
\olpcovextrafalse
\def\olpcovcurrent{ROOT}
\newwrite\olpcovlog
\immediate\openout\olpcovlog=\jobname.coverage.csv
\immediate\write\olpcovlog{event,unit,path,page,context}
\AtEndDocument{\immediate\closeout\olpcovlog}
\newcommand\olpcovdefine[4]{%
  \expandafter\gdef\csname olpcovpath@#1\endcsname{#2}%
  \expandafter\gdef\csname olpcovdir@#1\endcsname{#3}%
  \expandafter\gdef\csname olpcovname@#1\endcsname{#4}}
\newcommand\olpcovmap[2]{\expandafter\gdef\csname olpcovmap@#1\endcsname{#2}}
\newcommand\olpcovbefore[3]{\expandafter\gdef\csname olpcovbefore@#1|#2\endcsname{#3}}
\newcommand\olpcovafter[2]{\expandafter\gdef\csname olpcovafter@#1\endcsname{#2}}
\newcommand\olpcovevent[2]{%
  \immediate\write\olpcovlog{#1,#2,\csname olpcovpath@#2\endcsname,\thepage,\ifolpcovextra added\else normal\fi}}
% Keep the ordinary reader's label behavior. Only added material retains an
% already-defined label, including cleveref metadata, and logs that choice.
\newcommand\olpcovinstalllabels{%
  \NewCommandCopy\olpcovoriginallabel\label
  \RenewDocumentCommand\label{o m}{%
    \ifolpcovextra
      \ifcsname olpcovlabel@##2\endcsname
        \immediate\write\olpcovlog{retained-label,\olpcovcurrent,##2,\thepage,added}%
      \else
        \expandafter\gdef\csname olpcovlabel@##2\endcsname{1}%
        \IfNoValueTF{##1}{\olpcovoriginallabel{##2}}{\olpcovoriginallabel[##1]{##2}}%
      \fi
    \else
      \expandafter\gdef\csname olpcovlabel@##2\endcsname{1}%
      \IfNoValueTF{##1}{\olpcovoriginallabel{##2}}{\olpcovoriginallabel[##1]{##2}}%
    \fi}}
\AddToHook{begindocument/end}{\olpcovinstalllabels}
\NewCommandCopy\olpcovoriginalsection\olsection
\NewCommandCopy\olpcovoriginalchapter\olchapter
\NewCommandCopy\olpcovoriginalpart\olpart
\newif\ifolpcovmarker
\newcommand\olpcovcheckmarker[1]{%
  \olpcovmarkerfalse
  \def\olpcovturkish{tr}\edef\olpcovlanguage{\ollangid}%
  \def\olpcovcandidate{#1}%
  \ifx\olpcovlanguage\olpcovturkish
    \ifx\olpcovcandidate\olpcovturkish
      \olpcovmarkertrue\olpcovevent{source-language-marker-as-metadata}{\olpcovcurrent}%
    \fi
  \fi}
\RenewDocumentCommand\olsection{o m}{%
  \IfNoValueTF{#1}{\olpcovoriginalsection{#2}}{\olpcovoriginalsection[#1]{#2}}%
  \olpcovevent{heading}{\olpcovcurrent}}
\RenewDocumentCommand\olchapter{o m m m}{%
  \IfNoValueTF{#1}{\olpcovoriginalchapter{#2}{#3}{#4}}{%
    \olpcovcheckmarker{#1}%
    \ifolpcovmarker\olpcovoriginalchapter{#2}{#3}{#4}%
    \else\olpcovoriginalchapter[#1]{#2}{#3}{#4}\fi}%
  \olpcovevent{heading}{\olpcovcurrent}}
\RenewDocumentCommand\olpart{o m m}{%
  \IfNoValueTF{#1}{\olpcovoriginalpart{#2}{#3}}{%
    \olpcovcheckmarker{#1}%
    \ifolpcovmarker\olpcovoriginalpart{#2}{#3}%
    \else\olpcovoriginalpart[#1]{#2}{#3}\fi}%
  \olpcovevent{heading}{\olpcovcurrent}}
\newcommand\olpcovinlineproblems{%
  \ifdefined\probd
    \let\prob\probd\let\endprob\endprobd
    \renewenvironment{probtag}[1]{\begin{probd}}{\end{probd}}%
    \renewcommand\theprobd{\thechapter.\arabic{probd}}%
    \renewcommand\theHprobd{coverage.\thechapter.\arabic{probd}}%
    \@addtoreset{probd}{chapter}%
    \setcounter{probd}{0}%
    \renewcommand\memendofchapterhook{}%
    \renewcommand\OLEndChapterHook{}%
  \fi}
\NewCommandCopy\olpcovoriginalsubfile\subfile
\newcommand\olpcovexecute[2]{%
  \expandafter\gdef\csname olpcovseen@#1\endcsname{1}%
  \def\olpcovcurrent{#1}%
  \edef\olfilename{\csname olpcovname@#1\endcsname}%
  \edef\olfilebase{\csname olpcovdir@#1\endcsname/}%
  \def\olpcovinherit{inherit}\def\olpcovrequested{#2}%
  \ifx\olpcovinherit\olpcovrequested\else\def\ol@sectioncs{#2}\fi
  \olpcovevent{include}{#1}%
  % Reset the import package's path for this root-relative source, then
  % restore the exact previous path. Nested rule tables keep their context.
  \edef\olpcovsavedimport{\import@path}%
  \global\let\import@path\@empty
  \edef\olpcovfilename{\csname olpcovpath@#1\endcsname}%
  \expandafter\olpcovoriginalsubfile\expandafter{\olpcovfilename}%
  \global\let\import@path\olpcovsavedimport
  \ifcsname olpcovafter@#1\endcsname\csname olpcovafter@#1\endcsname\fi
  \olpcovevent{complete}{#1}}
\newcommand\olpcovload[2]{%
  \begingroup
  \ifolpcovextra
    \ifcsname olpcovseen@#1\endcsname\olpcovevent{skip-visited}{#1}%
    \else\olpcovexecute{#1}{#2}\fi
  \else\olpcovexecute{#1}{#2}\fi
  \endgroup}
\newcommand\OLCoverageExtra[2]{%
  \begingroup\olpcovextratrue\olpcovinlineproblems
  \olpcovload{#1}{#2}\endgroup}
\newcommand\olpcovdispatch[2]{%
  \ifcsname olpcovmap@#1\endcsname
    \edef\olpcovtarget{\csname olpcovmap@#1\endcsname}%
    \ifcsname olpcovbefore@\olpcovcurrent|\olpcovtarget\endcsname
      \csname olpcovbefore@\olpcovcurrent|\olpcovtarget\endcsname
    \fi
    \edef\olpcovnext{\noexpand\olpcovload{\olpcovtarget}{#2}}\olpcovnext
  \else
    \PackageError{olp-coverage}{Unregistered import #1}{Run python3 tools/update_coverage.py. No source was silently skipped.}%
  \fi}
\RenewDocumentCommand\olimport{s o m o}{%
  \begingroup
  \IfBooleanTF{#1}{\def\olpcovstar{1}}{\def\olpcovstar{0}}%
  \IfNoValueTF{#2}{\def\olpcovdirectory{}}{\def\olpcovdirectory{#2}}%
  \IfNoValueTF{#4}{\def\olpcovsection{section}}{\def\olpcovsection{#4}}%
  \edef\olpcovkey{\olpcovcurrent|O|\olpcovstar|\olpcovdirectory|#3}%
  \olpcovdispatch{\olpcovkey}{\olpcovsection}%
  \endgroup}
\RenewDocumentCommand\subfile{m}{%
  \begingroup\edef\olpcovkey{\olpcovcurrent|S|#1}%
  \olpcovdispatch{\olpcovkey}{inherit}\endgroup}
\newcommand\OLCoverageAbout[1]{%
  \clearpage\olpcovload{#1}{inherit}\clearpage}
\newcommand\OLCoverageRemaining{%
  \begingroup\olpcovextratrue\olpcovinlineproblems
  \olpcovremaining
  \endgroup}
\input{open-logic-coverage-map.tex}
\makeatother
'''


def generated(contents: dict[str, bytes], upstream: Path, units: list[dict], lang: str) -> dict[str, bytes]:
    bypath = {u['path']: u['id'] for u in units}
    if len(bypath) != len(units) or len({u['id'] for u in units}) != len(units):
        raise ValueError('Duplicate unit or path in the coverage registry')
    missing = set(bypath) - set(contents)
    if missing:
        raise ValueError('Expected source unit absent: ' + ', '.join(sorted(missing)))
    native = {p: edges(contents[p].decode('utf-8-sig'), p) for p in bypath}
    english = {p: edges((upstream / p).read_text(encoding='utf-8-sig'), p) for p in bypath}
    kinds = {p: heading_kind(contents[p].decode('utf-8-sig')) for p in bypath}
    for p, imports in native.items():
        for edge in imports:
            if edge.target not in bypath:
                raise ValueError(f'{p} imports an unregistered unit {edge.target}')
    # Ordering is taken from upstream's actual nested imports, including the
    # inline subfile rule tables. The supplied registry orders disconnected
    # alternatives after the main graph; it is not used to flatten subtrees.
    ordered, active, seen = [], set(), set()
    def visit(path: str) -> None:
        if path in active:
            raise ValueError('Circular upstream content graph at ' + path)
        if path in seen:
            return
        if path not in bypath:
            raise ValueError('Upstream import absent from unit registry: ' + path)
        active.add(path); seen.add(path); ordered.append(path)
        for edge in english[path]:
            visit(edge.target)
        active.remove(path)
    for path in ('content/open-logic-about.tex', 'content/content.tex'):
        if path in bypath:
            visit(path)
    for unit in units:
        visit(unit['path'])
    inserts = []
    before: dict[tuple[str, str], list[Edge]] = {}
    after: dict[str, list[Edge]] = {}
    for parent, items in english.items():
        present = {e.target for e in native[parent]}
        for i, edge in enumerate(items):
            if edge.target in present or kinds[edge.target] not in ('part', 'chapter'):
                continue
            following = next((e.target for e in items[i + 1:] if e.target in present), None)
            if following:
                before.setdefault((parent, following), []).append(edge)
            else:
                after.setdefault(parent, []).append(edge)
            inserts.append({'parent': parent, 'target': edge.target, 'before': following, 'sectioning': edge.section})
    lines = ['% Generated from live source hashes; do not hand-edit.']
    for path in ordered:
        unit = bypath[path]
        lines.append('\\olpcovdefine{' + unit + '}{' + path + '}{' + posixpath.dirname(path) + '}{' + Path(path).stem + '}')
        for edge in native[path]:
            lines.append('\\olpcovmap{' + edge.key(unit) + '}{' + bypath[edge.target] + '}')
    if 'content/content.tex' in bypath:
        lines.append('\\olpcovmap{ROOT|O|0|content|content}{' + bypath['content/content.tex'] + '}')
    def extra(edge: Edge) -> str:
        return '\\OLCoverageExtra{' + bypath[edge.target] + '}{' + edge.section + '}'
    for (parent, following), items in sorted(before.items()):
        lines.append('\\olpcovbefore{' + bypath[parent] + '}{' + bypath[following] + '}{' + ''.join(extra(e) for e in items) + '}')
    for parent, items in sorted(after.items()):
        lines.append('\\olpcovafter{' + bypath[parent] + '}{' + ''.join(extra(e) for e in items) + '}')
    lines.append('\\newcommand\\olpcovremaining{%')
    for path in ordered:
        # A detached body has no file id. Give only detached bodies a stable
        # namespace; bodies imported inline inherit the native caller's id.
        unit = bypath[path]
        if kinds[path] == 'body':
            part, chapter, section = detached_namespace(path, upstream, unit)
            lines.append('  \\begingroup\\olfileid[' + lang + ']{' + part + '}{' + chapter + '}{' + section + '}\\olpcovload{' + unit + '}{inherit}\\endgroup%')
        else:
            lines.append('  \\olpcovload{' + unit + '}{section}%')
    lines.append('}')
    manifest = {
        'version': 1, 'lang': lang,
        'policy': 'Preserve native nested imports; insert missing upstream structural imports before their next common sibling; visit remaining upstream-ordered roots with their native subtrees and suppress only added duplicate units.',
        'units': [{'id': bypath[p], 'path': p, 'sha256': sha(contents[p]), 'heading': kinds[p], 'order': i + 1} for i, p in enumerate(ordered)],
        'injections': inserts,
        'inline_subfiles': [{'parent': p, 'target': e.target} for p in ordered for e in native[p] if e.command == 'subfile'],
        'root_part_order': [bypath[e.target] for e in english.get('content/content.tex', []) if kinds[e.target] == 'part'],
        'metadata_adaptations': ([{'match': 'exact [tr] optional argument of olpart/olchapter in the Turkish edition', 'action': 'consume the source language marker without passing it as a short title; preserve every other optional short title; log each execution', 'evidence': 'supplied Turkish all722-support.tex already removes these exact language markers'}] if lang == 'tr' else []),
        'upstream_input_sha256': {p: sha((upstream / p).read_bytes()) for p in ordered},
    }
    return {
        'open-logic-coverage.sty': SUPPORT.encode(),
        'open-logic-coverage-map.tex': ('\n'.join(lines) + '\n').encode(),
        'COVERAGE.json': (json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode(),
    }


def install_driver(source: bytes, about: str) -> bytes:
    text = source.decode('utf-8-sig')
    support = '\\input{open-logic-coverage.sty}'
    if support not in text:
        if text.count('\\begin{document}') != 1:
            raise ValueError('Complete driver needs one begin{document}')
        text = text.replace('\\begin{document}', support + '\n\n\\begin{document}', 1)
    old = '\\include{content/open-logic-about}'
    new = '\\OLCoverageAbout{' + about + '}'
    if old in text:
        text = text.replace(old, new, 1)
    elif new not in text:
        raise ValueError('Complete driver has no known about-file include')
    marker = '\\olimport[content]{content}'
    if marker not in text:
        raise ValueError('Complete driver has no known content aggregate import')
    if '\\OLCoverageRemaining' not in text:
        text = text.replace(marker, marker + '\n\n\\OLCoverageRemaining', 1)
    return text.encode()


def apply_coverage(package, upstream: Path, units_tsv: Path) -> None:
    """Add reproducible coverage files to a make_layout.Package instance."""
    units = tsv_units(Path(units_tsv))
    files = generated(package.after, Path(upstream), units, package.lid)
    before = {p: b for p, b in package.after.items() if p.startswith('content/')}
    for name, data in files.items():
        package.set(name, data, 'Auditable complete-reader unit coverage; original content opened directly')
    package.set('tools/update_coverage.py', Path(__file__).read_bytes(), 'Regenerate import map from editable sources and audit actual inclusion/recorder logs')
    about = next(u['id'] for u in units if u['path'] == 'content/open-logic-about.tex')
    for name in list(package.after):
        if re.fullmatch(r'open-logic-complete(?:-[A-Za-z0-9_-]+)?\.tex', name):
            source=uncomment(package.after[name].decode('utf-8-sig'))
            if '\\begin{document}' not in source and re.search(r'\\input\s*\{open-logic-complete(?:\.tex)?\}',source):
                # Font/notation selector wrappers input the instrumented base
                # driver and therefore inherit its coverage hooks exactly once.
                continue
            package.set(name, install_driver(package.after[name], about), 'Retain upstream complete driver and add observed all-unit coverage')
    rc = package.after.get('latexmkrc', b'').decode()
    begin, end = '# BEGIN OLP COVERAGE PREFLIGHT', '# END OLP COVERAGE PREFLIGHT'
    rc = re.sub(re.escape(begin) + r'.*?' + re.escape(end) + r'\n?', '', rc, flags=re.S)
    rc += '\n' + begin + '''
# A clone needs Python 3.11+ and the unchanged upstream beside locale/<langid>.
if (-e 'tools/update_coverage.py' && -e '../../sty/open-logic.sty') {
  my $olp_coverage_python = $ENV{'PYTHON'} || 'python3';
  system($olp_coverage_python, 'tools/update_coverage.py', '--upstream', '../..') == 0
    or die "Open Logic coverage preflight failed; no build was started.\\n";
}
''' + end + '\n'
    package.set('latexmkrc', rc, 'Regenerate the coverage map before latexmk reads complete-driver dependencies')
    if before != {p: b for p, b in package.after.items() if p.startswith('content/')}:
        raise AssertionError('Coverage generation changed authoritative content bytes')


def regenerate(locale: Path, upstream: Path) -> dict:
    prior = json.loads((locale / 'COVERAGE.json').read_text(encoding='utf-8'))
    # Keep unit membership fixed to the audited previous main+supplement set.
    units = [{'id': u['id'], 'path': u['path']} for u in prior['units']]
    contents = {u['path']: (locale / u['path']).read_bytes() for u in units}
    files = generated(contents, upstream, units, prior['lang'])
    for name, data in files.items():
        path = locale / name
        if not path.is_file() or path.read_bytes() != data:
            path.write_bytes(data)
    return json.loads(files['COVERAGE.json'])


def audit(locale: Path, job: str) -> dict:
    manifest = json.loads((locale / 'COVERAGE.json').read_text(encoding='utf-8'))
    units = {u['id']: u for u in manifest['units']}
    events_path = locale / (job + '.coverage.csv')
    fls_path = locale / (job + '.fls')
    with events_path.open(encoding='utf-8') as stream:
        events = list(csv.DictReader(stream))
    included = {r['unit'] for r in events if r['event'] == 'include'}
    completed = {r['unit'] for r in events if r['event'] == 'complete'}
    headed = {r['unit'] for r in events if r['event'] == 'heading'}
    inputs = set(); cwd = locale
    for line in fls_path.read_text(encoding='utf-8', errors='replace').splitlines():
        if line.startswith('PWD '):
            cwd = Path(line[4:])
        elif line.startswith('INPUT '):
            p = Path(line[6:]); inputs.add((cwd / p if not p.is_absolute() else p).resolve())
    expected = set(units)
    missing_fls = [u for u in expected if (locale / units[u]['path']).resolve() not in inputs]
    hash_mismatch = [u for u in expected if sha((locale / units[u]['path']).read_bytes()) != units[u]['sha256']]
    missing_headings = [u for u in expected if units[u]['heading'] != 'body' and u not in headed]
    root_order = manifest['root_part_order']; first_root = []
    for r in events:
        if r['event'] == 'include' and r['unit'] in root_order and r['unit'] not in first_root:
            first_root.append(r['unit'])
    errors = {
        'missing_inclusion': sorted(expected - included), 'missing_completion': sorted(expected - completed),
        'unexpected_inclusion': sorted(included - expected), 'missing_recorder_input': sorted(missing_fls),
        'source_hash_mismatch': sorted(hash_mismatch), 'missing_rendered_heading': sorted(missing_headings),
        'root_part_order_mismatch': [] if first_root == root_order else [first_root, root_order],
    }
    return {
        'job': job, 'expected_units': len(expected), 'included_units': len(included),
        'completed_units': len(completed),
        'recorder_units': len(expected) - len(missing_fls), 'heading_units': len(headed),
        'root_part_order': {'expected': root_order, 'observed': first_root},
        'skipped_added_duplicates': sum(r['event'] == 'skip-visited' for r in events),
        'retained_labels': [r for r in events if r['event'] == 'retained-label'],
        'errors': errors, 'status': 'PASS' if not any(errors.values()) else 'FAIL',
        'evidence_sha256': {'coverage_log': sha(events_path.read_bytes()), 'recorder': sha(fls_path.read_bytes())},
        'scope': 'Unit inclusion, actual heading execution, source hashes and root-part order only; TeX exit status, references, layout and PDF text need their independent checks.',
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--locale', type=Path, default=Path.cwd())
    parser.add_argument('--upstream', type=Path, default=Path('../..'))
    parser.add_argument('--audit', metavar='JOB')
    parser.add_argument('--out', type=Path)
    args = parser.parse_args(argv)
    locale, upstream = args.locale.resolve(), args.upstream.resolve()
    if args.audit:
        result = audit(locale, args.audit)
        text = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
        if args.out:
            args.out.parent.mkdir(parents=True, exist_ok=True); args.out.write_text(text, encoding='utf-8')
        else:
            print(text, end='')
        return 0 if result['status'] == 'PASS' else 1
    result = regenerate(locale, upstream)
    print(f"Coverage map: {len(result['units'])} units, {len(result['injections'])} structural insertions, {len(result['inline_subfiles'])} native inline subfiles.")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

#!/usr/bin/env python3
"""Auditable complete-reader coverage adapter; Python 3.11, standard library.

New code: MIT. Generated TeX adapters: MIT. Content remains CC BY 4.0.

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


SUPPORT = r'''% Generated coverage interface. Original content files are opened directly.
% MIT. Regenerate the map with python3 tools/update_coverage.py.
\makeatletter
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
\newcommand\olpcovevent[2]{%
  \immediate\write\olpcovlog{#1,#2,\csname olpcovpath@#2\endcsname,\thepage,normal}}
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
\NewCommandCopy\olpcovoriginalsubfile\subfile
\newcommand\olpcovexecute[2]{%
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
  \olpcovevent{complete}{#1}}
\newcommand\olpcovload[2]{%
  \begingroup
  \olpcovexecute{#1}{#2}%
  \endgroup}
\newcommand\olpcovdispatch[2]{%
  \ifcsname olpcovmap@#1\endcsname
    \edef\olpcovtarget{\csname olpcovmap@#1\endcsname}%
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
    # inline subfile rule tables. Other files are available as source only.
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
    book_units = [bypath[p] for p in ordered]
    different = [p for p in bypath if native[p] != english[p]]
    if different:
        raise ValueError('Imports must match the upstream edition in order and target: ' + ', '.join(different))
    for unit in units:
        visit(unit['path'])
    lines = ['% Generated from live source hashes; do not hand-edit.']
    for path in ordered:
        unit = bypath[path]
        lines.append('\\olpcovdefine{' + unit + '}{' + path + '}{' + posixpath.dirname(path) + '}{' + Path(path).stem + '}')
        for edge in native[path]:
            lines.append('\\olpcovmap{' + edge.key(unit) + '}{' + bypath[edge.target] + '}')
    if 'content/content.tex' in bypath:
        lines.append('\\olpcovmap{ROOT|O|0|content|content}{' + bypath['content/content.tex'] + '}')
    manifest = {
        'version': 2, 'lang': lang,
        'policy': 'The complete volume follows the upstream imports, including repeated uses. Other translated files remain available as separate sources.',
        'book_units': book_units,
        'source_only': [bypath[p] for p in ordered if bypath[p] not in book_units],
        'units': [{'id': bypath[p], 'path': p, 'sha256': sha(contents[p]), 'heading': kinds[p], 'order': i + 1} for i, p in enumerate(ordered)],
        'injections': [],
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

def regenerate(locale: Path, upstream: Path) -> dict:
    prior = json.loads((locale / 'COVERAGE.json').read_text(encoding='utf-8'))
    # Keep the complete source inventory separate from the book selection.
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
    expected = set(manifest['book_units'])
    outside = set(manifest['source_only'])
    if expected & outside or expected | outside != set(units):
        raise ValueError('Inconsistent coverage manifest')
    ordered_events = [r['unit'] for r in events if r['event'] == 'include']
    other = [u for u in outside if (locale / units[u]['path']).resolve() in inputs]
    missing_fls = [u for u in expected if (locale / units[u]['path']).resolve() not in inputs]
    hash_mismatch = [u for u in units if sha((locale / units[u]['path']).read_bytes()) != units[u]['sha256']]
    missing_headings = [u for u in expected if units[u]['heading'] != 'body' and u not in headed]
    root_order = manifest['root_part_order']; first_root = []
    for r in events:
        if r['event'] == 'include' and r['unit'] in root_order and r['unit'] not in first_root:
            first_root.append(r['unit'])
    errors = {
        'source_only_read': sorted(other),
        'unexpected_context': [i for i in events if i['context'] != 'normal'],
        'missing_inclusion': sorted(expected - included), 'missing_completion': sorted(expected - completed),
        'unexpected_inclusion': sorted(included - expected), 'missing_recorder_input': sorted(missing_fls),
        'source_hash_mismatch': sorted(hash_mismatch), 'missing_rendered_heading': sorted(missing_headings),
        'root_part_order_mismatch': [] if first_root == root_order else [first_root, root_order],
    }
    return {
        'job': job, 'source_files': len(units), 'source_only': len(outside), 'input_order': ordered_events, 'expected_units': len(expected), 'included_units': len(included),
        'completed_units': len(completed),
        'recorder_units': len(expected) - len(missing_fls), 'heading_units': len(headed),
        'root_part_order': {'expected': root_order, 'observed': first_root},
        'skipped_added_duplicates': sum(r['event'] == 'skip-visited' for r in events),
        'retained_labels': [r for r in events if r['event'] == 'retained-label'],
        'errors': errors, 'status': 'PASS' if not any(errors.values()) else 'FAIL',
        'evidence_sha256': {'coverage_log': sha(events_path.read_bytes()), 'recorder': sha(fls_path.read_bytes())},
        'scope': 'Coverage of the upstream book selection, heading execution, all source hashes and part order. Check the rendered text, layout and links separately.',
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

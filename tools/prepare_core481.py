"""Assemble 50 complete Marathi chapters through OLP-0481 without TeX."""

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

from reader_terms import read_edition_text

import hashlib
import json
import re
import runpy
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build" / "core"
prior_namespace = runpy.run_path(str(ROOT / "tools" / "prepare_core474.py"))
base = read_edition_text(BUILD / "openlogic-mr-core.tex", encoding="utf-8")
prior = json.loads(read_edition_text(BUILD / "INPUTS.json", encoding="utf-8"))

assert base.count("एकोणपन्नास संपूर्ण प्रकरणे") == 1
base = base.replace("एकोणपन्नास संपूर्ण प्रकरणे", "पन्नास संपूर्ण प्रकरणे", 1)
old_coverage = (
    "मूळ 722 स्रोत-एककांपैकी OLP-0004 ते OLP-0474, एकूण 471 स्रोत-एकके "
    "आणि 412 वाचक-विभाग. उर्वरित 251"
)
new_coverage = (
    "मूळ 722 स्रोत-एककांपैकी OLP-0004 ते OLP-0481, एकूण 478 स्रोत-एकके "
    "आणि 417 वाचक-विभाग. उर्वरित 244"
)
assert base.count(old_coverage) == 1
base = base.replace(old_coverage, new_coverage, 1)

for command in (r"\newcommand{\Taut}", r"\newcommand{\PL}", r"\newcommand{\RK}"):
    assert base.count(command) == 1
for command in ("Ptemp", "Htemp", "Ftemp", "Gtemp", "Since", "Until"):
    assert (r"\newcommand{\%s}" % command) not in base
temporal_macros = "\n".join(
    r"\newcommand{\%s}{\mathord{\mathsf{%s}}}" % (command, symbol)
    for command, symbol in (
        ("Ptemp", "P"), ("Htemp", "H"), ("Ftemp", "F"),
        ("Gtemp", "G"), ("Since", "S"), ("Until", "U"),
    )
)
macro_anchor = r"\newcommand{\ltrue}{\top}"
assert base.count(macro_anchor) == 1
base = base.replace(macro_anchor, macro_anchor + "\n" + temporal_macros, 1)
title_tail = "आणि सामान्य मोडल तर्कशास्त्र},pdfauthor="
assert base.count(title_tail) == 1
base = base.replace(title_tail, "आणि सामान्य मोडल तर्कशास्त्र, तसेच उपयोजित मोडल तर्कशास्त्र},pdfauthor=", 1)

selected_modal = prior_namespace["selected_modal"]
replace_tokens = prior_namespace["replace_tokens"]
strip_wrapper = prior_namespace["strip_wrapper"]
references = prior_namespace["references"]
tag_references = prior_namespace["tag_references"]
available = prior_namespace["available"]
external = prior_namespace["external"]
convert_section = prior_namespace["convert_section"]

part_path = ROOT / "content/applied-modal-logic/applied-modal-logic.tex"
part = selected_modal(read_edition_text(part_path, encoding="utf-8"))
assert r"\olpart{aml}{" in part
editorial = re.search(r"\\begin\{editorial\}.*?\\end\{editorial\}", part, re.S)
assert editorial

folder = ROOT / "content/applied-modal-logic/temporal-logic"
driver = selected_modal(read_edition_text(folder / "temporal-logic.tex", encoding="utf-8"))
assert r"\olchapter{aml}{tl}{" in driver
imports = re.findall(r"\\olimport\{([^}]+)\}", driver)
assert imports == [
    "introduction",
    "temporal-logic-semantics",
    "properties-accessibility",
    "extra-temporal-operators",
    "possible-histories",
]
available.update({"aml:part", "aml:tl:chap"})
files = []
for name in imports:
    path = folder / (name + ".tex")
    raw = read_edition_text(path, encoding="utf-8")
    content = selected_modal(raw)
    file_id = re.search(r"\\olfileid\{([^}]+)\}\{([^}]+)\}\{([^}]+)\}", content)
    assert file_id and list(file_id.groups())[:2] == ["aml", "tl"], path
    parts = list(file_id.groups())
    prefix = ":".join(parts)
    available.add(prefix + ":sec")
    available.update(prefix + ":" + item for item in re.findall(r"\\ollabel\{([^}]+)\}", content))
    available.update(re.findall(r"\\label\{([^}]+)\}", content))
    files.append((name, content, parts, prefix))
external.difference_update(available)

title = replace_tokens(r"कालिक तर्कशास्त्रे")
assert "!!" not in title and r"\usetoken" not in title
chunks = [
    r"\part{उपयोजित मोडल तर्कशास्त्र}\label{aml:part}",
    replace_tokens(editorial.group()),
    r"\chapter{" + title + r"}\label{aml:tl:chap}",
]
for name, raw, parts, prefix in files:
    content = strip_wrapper(raw)
    content, removed = re.subn(r"\\olfileid\{[^}]+\}\{[^}]+\}\{[^}]+\}", "", content, count=1)
    assert removed == 1, name
    content = replace_tokens(content)
    content = convert_section(content, prefix)
    content = re.sub(r"\\ollabel\{([^}]+)\}", lambda match: r"\label{" + prefix + ":" + match.group(1) + "}", content)
    content = re.sub(r"\\olref((?:\[[^]]*\])*)\{([^}]+)\}", lambda match: references(match, parts), content)
    content = re.sub(r"\\Olref\{([^}]+)\}", lambda match: r"\ref{" + prefix + ":" + match.group(1) + "}", content)
    content = re.sub(
        r"\\(?:c|C)ref\{([^}]+)\}",
        lambda match: " आणि ".join(r"\ref{" + item.strip() + "}" for item in match.group(1).split(",")),
        content,
    )
    content = re.sub(r"\\tagrefs\{((?:[^{}]|\{[^{}]*\})*)\}", tag_references, content, flags=re.S)
    assert "!!" not in content, (name, re.findall(r"!!.{0,35}", content)[:8])
    leftover = re.search(
        r"\\(?:iftag|tagitem|tagblock|tagenumerate|tagprob|tagendprob|"
        r"probtag|usetoken|printtoken|Article|article|olref|Olref|ollabel|"
        r"olsection|olfileid|tagrefs|Cref|cref)",
        content,
    )
    assert not leftover, (name, leftover.group(0) if leftover else "")
    chunks.append(content)

notes_marker = r"\chapter*{स्रोतावरील संपादकीय नोंदी}"
assert base.count(notes_marker) == 1
before, notes = base.split(notes_marker, 1)
notes = notes_marker + notes
assert notes.count(r"\end{enumerate}") >= 1
new_note = r"""
\item \textbf{OLINC-209}: कालिक भाषेतील सूत्रनिर्मितीच्या
नियमात मूळ इंग्रजीत साधा \(F\) आला आहे; त्याच
विभागातील संकारकांची यादी आणि सत्यतेची व्याख्या
\(\Ftemp\) वापरतात. मराठी नियमात \(\Ftemp\)
ठेवून ही एक-चिन्हीय विसंगती दुरुस्त केली आहे.
मूळ इंग्रजी बाइट्स बदललेले नाहीत.
"""
notes = notes.replace(r"\end{enumerate}", new_note + r"\end{enumerate}", 1)
out = before + "\n".join(chunks) + "\n" + notes
for original, projection in prior["reader_symbol_projections"].items():
    out = out.replace(original, projection)
out = re.sub(
    r"\\readerexternalref\{([^}]+)\}",
    lambda match: r"\ref{" + match.group(1) + "}" if match.group(1) in available else match.group(0),
    out,
)
out = "\n".join(line.rstrip() for line in out.splitlines()) + "\n"

manifest = [
    json.loads(line)
    for line in read_edition_text(ROOT / "provenance/SOURCE_MANIFEST.jsonl", encoding="utf-8").splitlines()
    if line.strip()
]
inputs = list(prior["input_units"])
for row in manifest[474:481]:
    path = _olp_live_path(ROOT, row["source_path"])
    inputs.append({
        "unit_id": row["unit_id"],
        "path": path.relative_to(ROOT).as_posix(),
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    })
assert len(inputs) == 478 and inputs[-1]["unit_id"] == "OLP-0481"
assert out.count(r"\chapter{") == 50
assert len(re.findall(r"\\section(?:\[[^]]*\])?\{", out)) == 417
assert "478 स्रोत-एकके आणि 417 वाचक-विभाग" in out
assert "!!" not in out
assert not re.search(r"![A-Z]", out)
labels = re.findall(r"\\label\{([^}]+)\}", out)
assert len(labels) == len(set(labels)), "Cumulative reader labels must be unique"

(BUILD / "openlogic-mr-core.tex").write_text(out, encoding="utf-8", newline="\n")
prior.update(
    input_units=inputs,
    scope="478 source units, 417 reader sections, fifty complete chapters",
    external_reference_labels=sorted(external),
    source_issue_ids_added=prior.get("source_issue_ids_added", []) + ["OLINC-209"],
    part_driver_units_not_rendered_as_sections=prior.get(
        "part_driver_units_not_rendered_as_sections", []
    ) + ["OLP-0475"],
    chapter_driver_units_not_rendered_as_sections=prior.get(
        "chapter_driver_units_not_rendered_as_sections", []
    ) + ["OLP-0476"],
)
(BUILD / "INPUTS.json").write_text(json.dumps(prior, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({
    "prepared": "build/core/openlogic-mr-core.tex",
    "units": len(inputs),
    "sections": 417,
    "chapters": 50,
    "external_references": len(external),
    "sha256": hashlib.sha256(out.encode()).hexdigest(),
}, ensure_ascii=False))

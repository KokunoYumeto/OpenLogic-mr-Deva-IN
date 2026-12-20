"""Translate TeX alignment and line-break conventions before Pandoc builds MathML."""
import re
def digital_notation(source):
    # The optional [t] and [b] adjust baseline placement. A TeX reader keeps
    # the native input. MathML uses rows and should contain neither bracket.
    source,options=re.subn(r'(\\begin\{aligned\})\s*\[[bt]\](?=\s*&)',r'\1',source)
    # A two-line equation can have a continuation sign on both sides of
    # the line break. Its reflowable version needs only the right-hand one.
    source,breaks=re.subn(r'=\s*(?:\{\}\s*)?(\\\\\s*(?:\\begin\{aligned\}\s*)?&\s*=)',r'\1',source)
    return source,dict(vertical_alignment=options,continued_equality=breaks)


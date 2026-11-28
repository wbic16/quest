#!/usr/bin/env python3
"""Extract the text layer from the held arXiv HTML (stdlib only).
Block elements become line breaks; table cells tab-separated;
LaTeXML math is rendered from its alttext where present."""
import re
import sys
from html.parser import HTMLParser

BLOCK = {"p", "div", "section", "article", "h1", "h2", "h3", "h4", "h5",
         "h6", "li", "tr", "table", "figure", "figcaption", "blockquote",
         "pre", "ul", "ol", "dl", "dt", "dd", "header", "footer"}
SKIP = {"script", "style", "nav", "head"}


class Ext(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.skip = 0
        self.in_math = 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
            return
        if self.skip:
            return
        if tag == "math":
            self.in_math += 1
            alt = dict(attrs).get("alttext")
            if alt:
                self.out.append(" $" + alt + "$ ")
            return
        if self.in_math:
            return
        if tag in BLOCK:
            self.out.append("\n")
        elif tag in ("td", "th"):
            self.out.append("\t")
        elif tag == "br":
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip -= 1
            return
        if self.skip:
            return
        if tag == "math":
            self.in_math -= 1
            return
        if self.in_math:
            return
        if tag in BLOCK:
            self.out.append("\n")

    def handle_data(self, data):
        if self.skip or self.in_math:
            return
        self.out.append(data)


src = open(sys.argv[1], encoding="utf-8").read()
p = Ext()
p.feed(src)
text = "".join(p.out)
text = re.sub(r"[ \t]+", " ", text)
text = re.sub(r" *\n *", "\n", text)
text = re.sub(r"\n{3,}", "\n\n", text)
open(sys.argv[2], "w", encoding="utf-8").write(text.strip() + "\n")
print(f"{len(text)} chars")

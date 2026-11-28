#!/usr/bin/env python3
"""Extract readable text from the held LaTeXML HTML of arXiv:2611.34924v1.
Math elements are replaced by their alttext (TeX source) where present."""
import re
import sys
from html.parser import HTMLParser

BLOCK = {
    "p", "div", "section", "article", "h1", "h2", "h3", "h4", "h5", "h6",
    "li", "tr", "table", "figure", "figcaption", "blockquote", "pre",
}


class Extractor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.skip = 0  # inside script/style
        self.math_depth = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("script", "style"):
            self.skip += 1
            return
        if self.skip:
            return
        if tag == "math":
            alt = a.get("alttext")
            if alt:
                self.out.append(" $" + alt.strip() + "$ ")
                self.math_depth += 1
            else:
                self.math_depth += 1
            return
        if self.math_depth:
            return
        if tag in BLOCK:
            self.out.append("\n")
        if tag in ("h1", "h2", "h3"):
            self.out.append("\n## ")
        elif tag == "h4":
            self.out.append("\n### ")

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            if self.skip:
                self.skip -= 1
            return
        if self.skip:
            return
        if tag == "math":
            if self.math_depth:
                self.math_depth -= 1
            return
        if self.math_depth:
            return
        if tag in BLOCK:
            self.out.append("\n")

    def handle_data(self, data):
        if self.skip or self.math_depth:
            return
        self.out.append(data)


def main():
    src = open("paper.html", encoding="utf-8").read()
    ex = Extractor()
    ex.feed(src)
    text = "".join(ex.out)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n\s*\n+", "\n\n", text)
    lines = [ln.strip() for ln in text.split("\n")]
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text)
    open("paper.txt", "w", encoding="utf-8").write(text)
    print("chars:", len(text))
    print("lines:", text.count("\n") + 1)


if __name__ == "__main__":
    main()

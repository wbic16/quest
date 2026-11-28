#!/usr/bin/env python3
"""Crude tag-strip of arXiv HTML -> paper.txt (the house's dress:
linearised text, math carried by its TeX alttext where present)."""
import html.parser, pathlib, re, sys

D = pathlib.Path('/home/hatch/workspace/thirst-quest/p107')

class Strip(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.skip = 0
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style', 'nav', 'header', 'footer'):
            self.skip += 1
        if tag == 'math':
            alt = dict(attrs).get('alttext')
            if alt:
                self.out.append(' ' + alt + ' ')
        if tag in ('p', 'div', 'section', 'h1', 'h2', 'h3', 'h4', 'h5', 'li', 'tr', 'table'):
            self.out.append('\n')
    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'nav', 'header', 'footer') and self.skip:
            self.skip -= 1
        if tag in ('p', 'div', 'section', 'h1', 'h2', 'h3', 'h4', 'h5', 'li', 'tr'):
            self.out.append('\n')
    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)

src = (D / 'paper.html').read_text(encoding='utf-8')
s = Strip()
s.feed(src)
text = ''.join(s.out)
text = re.sub(r'[ \t]+', ' ', text)
text = re.sub(r'\n\s*\n\s*\n+', '\n\n', text)
lines = [ln.strip() for ln in text.split('\n')]
text = '\n'.join(lines)
text = re.sub(r'\n{3,}', '\n\n', text).strip() + '\n'
(D / 'paper.txt').write_text(text, encoding='utf-8')
print('paper.txt bytes:', len(text.encode()))

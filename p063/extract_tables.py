#!/usr/bin/env python3
"""Fallback table extraction (moat-prep census/refs panicked on this
paper's bibliography): every <table> in the held HTML as
{caption, rows:[[cell,...]]} -> paper.html.tables.json (SPEC shape)."""
import json, re
from html.parser import HTMLParser

class T(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tables = []
        self.cur = None; self.row = None; self.cell = None
        self.cap = None; self.in_cap = False
    def handle_starttag(self, tag, attrs):
        if tag == 'table':
            self.cur = {'caption': '', 'rows': []}
        elif self.cur is not None and tag == 'tr':
            self.row = []
        elif self.cur is not None and tag in ('td', 'th'):
            self.cell = []
        elif self.cur is not None and tag == 'caption':
            self.in_cap = True; self.cap = []
    def handle_endtag(self, tag):
        if tag == 'table' and self.cur is not None:
            self.tables.append(self.cur); self.cur = None
        elif tag == 'tr' and self.cur is not None and self.row is not None:
            if self.row: self.cur['rows'].append(self.row)
            self.row = None
        elif tag in ('td', 'th') and self.cell is not None:
            txt = re.sub(r'\s+', ' ', ''.join(self.cell)).strip()
            if self.row is not None: self.row.append(txt)
            self.cell = None
        elif tag == 'caption' and self.in_cap:
            self.cur['caption'] = re.sub(r'\s+', ' ', ''.join(self.cap)).strip()
            self.in_cap = False
    def handle_data(self, data):
        if self.cell is not None: self.cell.append(data)
        elif self.in_cap: self.cap.append(data)

src = open('paper.html', encoding='utf-8').read()
p = T(); p.feed(src)
json.dump(p.tables, open('paper.html.tables.json', 'w'), indent=1)
print(f"{len(p.tables)} tables")
for i, t in enumerate(p.tables):
    print(i, len(t['rows']), 'rows |', t['caption'][:90])

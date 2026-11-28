#!/usr/bin/env python3
"""Read scrolls from build_research_phext.py by computed 9D
coordinate. The builder's SCROLLS entries are (advance, text);
coordinates follow from counting advances in the house's
delimiter map. Usage: builder_read.py <coord> [coord...]
Coordinates are given as chapter.section.scroll within the
first library/shelf/series/collection/volume/book, i.e.
'107.2.2', or as full '1.2.495' concept form — both resolve
against the computed map by their last three components when
the leading components are 1.1.1/1.1.1."""
import ast
import sys

BUILDER = '/home/hatch/workspace/research-tracker/build_research_phext.py'
ADV = {'scroll': 8, 'section': 7, 'chapter': 6, 'book': 5,
       'volume': 4, 'collection': 3, 'series': 2, 'shelf': 1,
       'library': 0}


def load_scrolls():
    src = open(BUILDER).read()
    tree = ast.parse(src)
    for node in tree.body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', '') == 'SCROLLS':
            return ast.literal_eval(node.value)
    raise SystemExit('SCROLLS not found')


def compute(scrolls):
    coord = [1] * 9
    out = {}
    first = True
    for advance, text in scrolls:
        if first:
            first = False
        else:
            lvl = ADV[advance]
            coord[lvl] += 1
            for d in range(lvl + 1, 9):
                coord[d] = 1
        key = '.'.join(str(x) for x in coord)
        out[key] = text
    return out


def main():
    scrolls = load_scrolls()
    cmap = compute(scrolls)
    for want in sys.argv[1:]:
        parts = want.split('.')
        hit = None
        for key, text in cmap.items():
            if key.split('.')[-3:] == parts[-3:] and key.startswith('1.1.1.1.1.1'):
                hit = text
                break
        print(f'######## {want} ########')
        print(hit if hit is not None else 'NOT FOUND')
        print()


if __name__ == '__main__':
    main()

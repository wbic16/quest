#!/usr/bin/env python3
"""Positional phext scroll reader: print scrolls at given 9D
coordinates from a .phext file. Delimiter map per the builder:
library \x01, shelf \x1f, series \x1e, collection \x1d,
volume \x1c, book \x1a, chapter \x19, section \x18, scroll \x17.
Usage: read_scrolls.py <phext> <coord> [coord...]"""
import sys

LEVELS = ['\x01', '\x1f', '\x1e', '\x1d', '\x1c', '\x1a', '\x19', '\x18', '\x17']


def walk(text, depth, prefix, want, out):
    if depth == 9:
        out['.'.join(str(x) for x in prefix)] = text
        return
    parts = text.split(LEVELS[depth])
    for i, p in enumerate(parts, start=1):
        walk(p, depth + 1, prefix + [i], want, out)


def main():
    path = sys.argv[1]
    coords = sys.argv[2:]
    raw = open(path, 'rb').read().decode('utf-8')
    out = {}
    walk(raw, 0, [], set(coords), out)
    for c in coords:
        a, b, cc = c.split('/')
        key = '.'.join([a, b, cc])
        txt = out.get(key)
        print(f'######## {c} ########')
        print(txt if txt is not None else 'NOT FOUND')
        print()


if __name__ == '__main__':
    main()

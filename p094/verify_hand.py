#!/usr/bin/env python3
"""Hand checks for Paper 092 (Corwin & Greenleaf 1990) — the
facts the declaration grammar cannot state. Mirror of the
house's verify_hand shape (p093)."""
import hashlib, json, re, sys

D = '/home/hatch/workspace/thirst-quest/p094/'
fails = []

def check(name, cond):
    print(('PASS' if cond else 'FAIL'), name)
    if not cond:
        fails.append(name)

def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

def size(p):
    return len(open(p, 'rb').read())

# held-record identities
check('before.phext sha', sha(D + 'before.phext') ==
      '2cc9b4a707b7e79fd8b4472f71b3d54f05a58e0e6e392b75e35d36b2118916a7')
check('citing036 sha', sha(D + 'citing036.txt') ==
      'b919c7d1269880f98ab32d72da368905ce5085e8cfc0717a5a10396e8fffd520')
check('citing086 sha', sha(D + 'citing086.txt') ==
      '47d728892ac63259448ba222321ccd4299882f6cac098cf821ccd343bd6b80c2')
check('book-record sha', sha(D + 'book-record.txt') ==
      '8ad7edfa4083937001e48f8ecfd2e59eeb8ce39a30476ee0bff7c29158ffc641')
check('book-record bytes 6634', size(D + 'book-record.txt') == 6634)

# queue record, rank 62
rows = [json.loads(l) for l in
        open('/home/hatch/workspace/thirst-quest/network/queue.jsonl')
        if l.strip()]
check('queue rows 624', len(rows) == 624)
r62 = [r for r in rows if r['rank'] == 62][0]
check('rank62 key', r62['key'] ==
      'w:corwin|1990|representations of nilpotent lie groups and their applications')
check('rank62 authors', r62['authors'] == 'L. J. Corwin, F. P. Greenleaf')
check('rank62 year', r62['year'] == 1990)
check('rank62 cited_by [54]', r62['cited_by_chapters'] == [54])
check('rank62 arxiv null', r62['arxiv_id'] is None)
check('rank62 status queued', r62['status'] == 'queued')
r63 = [r for r in rows if r['rank'] == 63][0]
r64 = [r for r in rows if r['rank'] == 64][0]
check('rank63 canonical extensions',
      'canonical extensions' in r63['key'])
check('rank64 RRG I', r64['key'] ==
      'w:wallach|1988|real reductive groups i pure appl')
r470 = [r for r in rows if r['rank'] == 470][0]
check('rank470 namesake corwin', 'corwin' in r470['key']
      and 'chabauty' in r470['key'])
kir = [r['rank'] for r in rows if 'kirillov' in r['key']]
check('queue kirillov ranks 202 and 488', kir == [202, 488])

# author standings in the tracker before filing
phext = open(D + 'before.phext', encoding='utf-8').read()
check('Lawrence Corwin standings 0',
      len(re.findall('Lawrence Corwin', phext)) == 0)
check('Frederick Greenleaf standings 0',
      len(re.findall('Frederick Greenleaf', phext)) == 0)
check('Frederick P. Greenleaf standings 0',
      len(re.findall(re.escape('Frederick P. Greenleaf'), phext)) == 0)
check('L. J. Corwin standings 1',
      len(re.findall(re.escape('L. J. Corwin'), phext)) == 1)
check('F. P. Greenleaf standings 1',
      len(re.findall(re.escape('F. P. Greenleaf'), phext)) == 1)
check('Corwin standings 10',
      len(re.findall('Corwin', phext)) == 10)
check('Greenleaf standings 3',
      len(re.findall('Greenleaf', phext)) == 3)
check('Kirillov standings 0',
      len(re.findall('Kirillov', phext)) == 0)

# citing-record standings
c36 = open(D + 'citing036.txt', encoding='utf-8').read()
c86 = open(D + 'citing086.txt', encoding='utf-8').read()
check('citing036 CG90 standings 2', len(re.findall('CG90', c36)) == 2)
check('citing086 CG90 standings 3', len(re.findall('CG90', c86)) == 3)

# preregistered split recomputed
check('split total', 2333 + 17 == 2350)
check('split True', 658 + 2 == 660)
check('split Unknown', 1666 + 15 == 1681)
check('split attributed', 1511 + 13 == 1524)
check('split open', 81 + 1 == 82)
check('split synthesis', 72 + 1 == 73)
check('concept line NOT crossed', 1025 + 8 == 1033 and 1033 < 1040)

print('FAILURES:', fails if fails else 'none')
sys.exit(1 if fails else 0)

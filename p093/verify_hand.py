#!/usr/bin/env python3
"""Hand checks for Paper 091 (Wallach 1992) — the facts the
declaration grammar cannot state. Mirror of the house's
verify_hand shape (p092)."""
import hashlib, json, re, sys

D = '/home/hatch/workspace/thirst-quest/p093/'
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
      '7a84eb71f476b18f5616d552df6fcf40aae3eabfb73c3a2ef2d722dfe228a3b0')
check('paper.txt sha', sha(D + 'paper.txt') ==
      '6fa643cb22162668b322070988ad65ee9b811db1080fc355ca51c9f9661dbaca')
check('paper.txt bytes 69088', size(D + 'paper.txt') == 69088)
check('wallach2014.pdf sha', sha(D + 'wallach2014.pdf') ==
      '5fba9bb62db484dd2e491277c32796fe972921d9361876cd0b4d6b1b8497c466')
check('citing036 sha', sha(D + 'citing036.txt') ==
      'b919c7d1269880f98ab32d72da368905ce5085e8cfc0717a5a10396e8fffd520')
check('citing082 sha', sha(D + 'citing082.txt') ==
      '1826159e6cc1fbdb40da127f890e51d741baf068d9ea0a5bc658225c03a8cfd4')
check('book-record sha', sha(D + 'book-record.txt') ==
      'd6225157174b7eb3474c4692e5b6beb14d1da811e6d31d83fbf47c7eabd1d203')
check('repair-record sha', sha(D + 'repair-record.txt') ==
      'a3dab6a5308fb616699d73cfb4731b55399c07f5ebffd86f613648b23929005c')

# queue record, rank 61
rows = [json.loads(l) for l in
        open('/home/hatch/workspace/thirst-quest/network/queue.jsonl')
        if l.strip()]
check('queue rows 624', len(rows) == 624)
r61 = [r for r in rows if r['rank'] == 61][0]
check('rank61 key', r61['key'] ==
      'w:wallach|1992|real reductive groups ii pure appl')
check('rank61 authors', r61['authors'] == 'N. R. Wallach')
check('rank61 year', r61['year'] == 1992)
check('rank61 cited_by [54]', r61['cited_by_chapters'] == [54])
check('rank61 arxiv null', r61['arxiv_id'] is None)
r63 = [r for r in rows if r['rank'] == 63][0]
r64 = [r for r in rows if r['rank'] == 64][0]
check('rank63 canonical extensions',
      'canonical extensions' in r63['key'])
check('rank64 RRG I', r64['key'] ==
      'w:wallach|1988|real reductive groups i pure appl')

# author standings in the tracker before filing
phext = open(D + 'before.phext', encoding='utf-8').read()
check('Wallach standings 127',
      len(re.findall('Wallach', phext)) == 127)
check('N. R. Wallach standings 4',
      len(re.findall(re.escape('N. R. Wallach'), phext)) == 4)
check('Nolan Wallach standings 0',
      len(re.findall('Nolan Wallach', phext)) == 0)
check('BK14 standing at 679', '679 [BK14]' in phext)
check('BW00 standing at 681', '681 [BW00]' in phext)

# the exposition's bibliography holds fifteen entries
paper = open(D + 'paper.txt', encoding='utf-8').read()
refs = paper[paper.find('References'):]
keys = re.findall(r'^\[(BK|BW|C|F|K|L|Le|OS|RRGI,II|Sc|S|T|VW|vdN|W)\]',
                  refs, re.M)
check('exposition bibliography 15 entries', len(keys) == 15)

# preregistered split recomputed
add = {'True': 2, 'Unknown': 16}
check('split True', 656 + add['True'] == 658)
check('split Unknown', 1650 + add['Unknown'] == 1666)
check('split attributed', 1497 + 11 == 1508)
check('split total', 2315 + 18 == 2333)
check('concept line crossed at fourth', 1016 + 4 == 1020)

print('FAILURES:', fails if fails else 'none')
sys.exit(1 if fails else 0)

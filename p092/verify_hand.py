#!/usr/bin/env python3
"""Hand checks for Paper 090 (Hecht & Taylor 1998),
beside the harness declarations at p092.check: the
census cross-check, the publisher's-record checks,
the citing-chain verifications, the frontier
standings re-verified, the queue record, and the
filing arithmetic the harness cannot state."""
import hashlib
import json
import re
import subprocess
import sys

D = '/home/hatch/workspace/thirst-quest/p092'
paper = open(f'{D}/paper.txt').read()
rec = open(f'{D}/springer-record.txt').read()
c36 = open(f'{D}/citing036.txt').read()
c84 = open(f'{D}/citing084.txt').read()
c85 = open('/home/hatch/workspace/thirst-quest/p086/paper.txt').read()
queue = [json.loads(l) for l in open('/home/hatch/workspace/thirst-quest/network/queue.jsonl') if l.strip()]
before = open(f'{D}/before.phext', 'rb').read()
fails = []


def chk(label, cond, detail=''):
    print(('PASS ' if cond else 'FAIL ') + label + (f' — {detail}' if detail else ''))
    if not cond:
        fails.append(label)


# -- held scope and identity --
chk('before.phext is the Pass #47 state',
    hashlib.sha256(before).hexdigest() == '413902f8ca7f111778bb89e7278640aea5187446cc5ddc326aca2a6b4d375e42')
info = subprocess.run(['pdfinfo', f'{D}/paper-preview.pdf'],
                      capture_output=True, text=True).stdout
chk('the preview PDF holds exactly 2 pages', 'Pages:           2' in info)
chk('the held text carries both page heads',
    'A REMARK ON CASSELMAN' in paper and '140                  HENRYK HECHT' in paper)
chk('the census three numbered results stand once each',
    paper.count('1. Theorem.') == 1 and paper.count('2. Proposition.') == 1
    and paper.count('3. Proposition.') == 1)
chk('the held text stops inside the proof of Proposition 3',
    paper.rstrip().endswith('Kashiwara.'),
    'the extraction ends on the Schmid footnote, after the resolutions sentence')

# -- the publisher's record --
refs = re.findall(r'^\d\. ', rec, flags=re.M)
chk('the publisher record carries exactly 8 references', len(refs) == 8, f'{len(refs)}')
chk('the DOI stands in the record', '10.1007/978-1-4612-4162-1_7' in rec)
chk('reference [4] is the authors own 1993 theorem',
    'A comparison theorem for\n   n-homology, Compositio Mathematica 86 (1993), 189-207.' in rec)
chk('reference [8] is Wallach 1983, LNM 1024',
    'Lecture Notes in Mathematics 1024' in rec)

# -- the citing chain --
chk('Chapter 54 bibliography carries the work as [HT98], pp. 139-146',
    'A remark on Casselman’s comparison theorem , Geometry' in c36 and '139–146' in c36)
chk('Chapter 54 spends Proposition 3 in its Theorem 5.1 proof',
    '[ HT98 , Proposition' in c36)
chk('Paper 084 bibliography [11] is the 1993 comparison theorem',
    'A comparison theorem for $\\mathfrak{n}$ -homology. Compositio Math. 86' in c84)
chk('Paper 084 recalls the proof of Proposition 3 entire',
    'we recall' in c84 and 'proof in [12]' in c84)
chk('Paper 085 does not cite the work',
    len(re.findall('Hecht', c85)) == 1, 'its one Hecht standing is the CHM bibliography entry')

# -- the queue and the frontier standings --
chk('the queue stands at 624 rows', len(queue) == 624)
r60 = [r for r in queue if r['rank'] == 60][0]
chk('rank 60 is the remark, queued, cited by Chapter 54',
    r60['key'].startswith('w:hecht|1998') and r60['status'] == 'queued'
    and r60['cited_by_chapters'] == [54])
r63 = [r for r in queue if r['rank'] == 63][0]
chk('frontier [2] Casselman 1989 stands at rank 63',
    'canonical extensions' in r63['key'])
raw = before.decode('utf-8')
chk('frontier [5] Kashiwara-Schmid 1994 stands at would-be 631',
    '631 [13] Kashiwara-' in raw)
chk('frontier [8] Wallach 1983 stands at would-be 667',
    "Wallach's asymptotic" in raw and 'expansions at 667' in raw)
chk('Matsuki stands nowhere in the tracker (frontier [6] is new)',
    'Matsuki' not in raw)

# -- author standings (check #98 legs 1-3 are author_scan.py) --
chk('Joseph Taylor by full name stands nowhere in the tracker',
    len(re.findall(re.escape('Joseph Taylor'), raw)) == 0
    and len(re.findall(re.escape('Joseph L. Taylor'), raw)) == 0)
chk('Henryk Hecht by full name already stands (Paper 089)',
    len(re.findall(re.escape('Henryk Hecht'), raw)) == 6)

# -- filing arithmetic the harness cannot state --
ni = (9 + 0.5 * 0) / 1016
chk('NI recomputes to 0.0089', abs(ni - 0.0089) < 0.00005, f'{ni:.6f}')
chk('the chapter spans 8 pages, of which 2 are held',
    146 - 139 + 1 == 8 and 140 - 139 + 1 == 2)

print()
print('ALL HAND CHECKS PASS' if not fails else f'HAND CHECK FAILURES: {fails}')
sys.exit(1 if fails else 0)

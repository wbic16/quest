#!/usr/bin/env python3
"""Paper 103 hand check — assertion groups the harness grammar cannot carry:
file hashes, the exponent arithmetic (recomputed with mpmath), the citation
spot-verifications' inputs, author-name standings, and text-term counts."""
import hashlib, pathlib
import mpmath as mp

D = pathlib.Path('/home/hatch/workspace/thirst-quest/p108')

def sha(p):
    return hashlib.sha256((D / p).read_bytes()).hexdigest()

ok = []
def chk(label, cond):
    ok.append((label, bool(cond)))
    print(('PASS' if cond else 'FAIL'), label)

# --- held-file identities (measured, never completed from a prefix) ---
chk('paper.pdf sha256', sha('paper.pdf') == '9c941a918c5e5cea1624adee676c010efb85b60b3cd77455640cd578f54f6bc9')
chk('paper.pdf size 823350', (D / 'paper.pdf').stat().st_size == 823350)
chk('paper.txt sha256', sha('paper.txt') == '438f9cdfc3527120a77716817eca75735819a39a7a2202e5ba9833ed66344d83')
chk('before.phext sha256', sha('before.phext') == '1a9e8770a375305764a78b14200f95018cde1330db2ff331684d5d4b5d1906eb')

pt = (D / 'paper.txt').read_text(encoding='utf-8')
before = (D / 'before.phext').read_text(encoding='utf-8')

# --- the theorem as printed (fragments from the held text) ---
chk('Thm 1.1 eps', 'ε := 5 × 10−6' in pt)
chk('Thm 1.1 C', 'C := 238' in pt.replace('2\n38', '238') or 'C := 2' in pt)
chk('R0 def (held line, superscript split by extraction)', 'R0 := e4×10' in pt)
readme = (D / 'subdir_README.md').read_text(encoding='utf-8')
chk('R0 def (README plain form)', 'e^{4 \\times 10^6}' in readme)
chk('footnote Cogentic', 'entirely obtained by Cogentic' in pt)
chk('footnote Gemini 4', 'using Gemini 4' in pt)
chk('no byline names on page 1', 'Yang Cai' not in pt.split('Abstract')[0])

# --- exponent arithmetic, recomputed ---
eps = mp.mpf('5e-6'); C = mp.mpf(2) ** 38; Cp = 750 * C
chk('C = 2^38', C == 274877906944)
chk('Cprime = 750*C', Cp == 206158430208000)
# low-rank closure: C must exceed (240 + ln(16/9))/ln2 * e^20
need = (240 + mp.log(mp.mpf(16) / 9)) / mp.log(2) * mp.e ** 20
chk('low-rank closure: need < C', need < C)
chk('low-rank slack in (1.5, 1.75)', 1.5 < C / need < 1.75)
# Section 3.1 bias-ceiling term: 480*sqrt((r+2) r^{-3.2 eps}) / r^{1/2-eps} at ln r = 4e6
chk('3.1 term ratio = 480 e^-12 < 0.08', abs(480 * mp.e ** -12 - mp.mpf('0.0029492')) < mp.mpf('0.0001'))
# Prop A.3: geometric sum and the 750 constant
s = 10 / (1 - (mp.mpf(3) / 4) ** mp.mpf('0.25'))
chk('A.3 geometric sum in (144, 146)', 144 < s < 146)
chk('A.3 final: 5 * 150 = 750', 5 * 150 == 750)
chk('A.3 r=2 step: 2 + 145*2^(1/2-eps) < 150*2^(1/2-eps)',
    2 + 145 * 2 ** (mp.mpf('0.5') - eps) < 150 * 2 ** (mp.mpf('0.5') - eps))
# (3.1) chain: r^eps >= e^20 > 2^28 at r >= R0
chk('e^20 > 2^28', mp.e ** 20 > 2 ** 28)
# crossover computations (the house's own, filed as such)
g = lambda t: eps * t + mp.log(t / mp.log(2)) - mp.log(Cp)
lo, hi = mp.mpf('1e6'), mp.mpf('4e6')
for _ in range(100):
    mid = (lo + hi) / 2
    if g(mid) < 0: lo = mid
    else: hi = mid
cross = (lo + hi) / 2
chk('crossover vs Lovett bound: ln r in (3.4e6, 3.6e6)', mp.mpf('3.4e6') < cross < mp.mpf('3.6e6'))
chk('parity with bare sqrt(r): ln r = ln(Cp)/eps in (6.5e6, 6.7e6)',
    mp.mpf('6.5e6') < mp.log(Cp) / eps < mp.mpf('6.7e6'))
atR0 = Cp * mp.e ** (-eps * mp.mpf('4e6'))
chk('at R0 the bound is ~4.25e5 * sqrt(r)', mp.mpf('4.2e5') < atR0 < mp.mpf('4.3e5'))
chk('at R0 the bound beats sqrt(r) log2 r (ratio < 0.08)', atR0 / (mp.mpf('4e6') / mp.log(2)) < mp.mpf('0.08'))

# --- author / provenance standings in the entering book ---
for name in ['Cogentic', 'Lovett', 'Nisan', 'Sudakov', 'Tomon', 'Pisier', 'Slepian',
             'Beckner', 'Bonami', 'Kotlov', 'Linial', 'Gavinsky',
             'Yang Cai', 'Vineet Gupta', 'Yanchen Jiang', 'Christopher Liaw',
             'Aranyak Mehta', 'Grigoris Velegkas', 'Di Wang']:
    chk(f'book count {name} == 0', before.count(name) == 0)

# --- system terms in the held text ---
low = pt.lower()
for term in ['phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'bickford', 'sbor', 'scroll']:
    chk(f'paper term {term} == 0', low.count(term) == 0)
chk('paper term coordinate == 8 (math usage)', low.count('coordinate') == 8)

fails = [l for l, c in ok if not c]
print(f'\n{len(ok) - len(fails)}/{len(ok)} hand assertions PASS')
raise SystemExit(1 if fails else 0)

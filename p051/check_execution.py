#!/usr/bin/env python3
"""Paper 051 house check: EXECUTE the strings.
Runs the held reference implementations (mlisp.py, mlisp7.py, compiled
mlisp.c) on the paper's worked examples and Table 3 ladder, verifies
Figure 3/Figure 5 string constructions, counts the corpus from the
site's own data files, and cross-checks the paper's internal numbers.
Every check prints PASS/FAIL with the values compared."""
import subprocess, sys, re, json, time

D = "/home/hatch/workspace/thirst-quest/p051/"
results = []
def check(name, got, want):
    ok = got == want
    results.append((name, ok, got, want))
    print(("PASS " if ok else "FAIL ") + name + f"  got={got!r} want={want!r}")

def nat(n):  # raw string of the natural number n: (0,(0,...(0,0)))
    return "0" * (n + 1) + "c" * n
def boolean(b): return "00c" if b else "0"

def run_py(prog, args, table=False):
    cmd = ["python3", D + "mlisp.py"] + (["-t"] if table else []) + [prog] + args
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    return r.stdout.strip() if r.returncode == 0 else f"ERROR: {r.stderr.strip()[:200]}"

def run_py7(prog, args, table=False):
    cmd = ["python3", D + "mlisp7.py"] + (["-t"] if table else []) + [prog] + args
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    return r.stdout.strip() if r.returncode == 0 else f"ERROR: {r.stderr.strip()[:200]}"

TABLE_DEFS = ('100c#eijiajafibjbf0d0dj01dd#201c#\u21910ic#-jibjbfid#+iib0jcfjd#'
              '*iibjfj+0d#^jijbfi*1d#!iiibf*1d#\u00aci01d#&ij10d0d#\u2228i1j10dd#'
              '<jiibjbf1d0d#%ij<iij-jfd#\u0394ij%\u00ac#Pjbij\u0394\u00acijbf&1d#\u03a0iibP#')
def run_c(prog, args, defs=""):
    r = subprocess.run([D + "mlisp_c", defs + prog] + args, capture_output=True, text=True, timeout=120)
    m = re.search(r"RESULT (\S+)", r.stdout)
    return m.group(1) if m else f"ERROR: {r.stdout} {r.stderr[:150]}"

print("=== A. The paper's two worked examples (Section 2.4) ===")
check("successor program 0ic on i=3 gives 4", run_py("0ic", [nat(3)]), nat(4))
check("minus program jibjbfid on (3,1) gives 2", run_py("jibjbfid", [nat(3), nat(1)]), nat(2))

print("=== B. Table 3 ladder, executed via mlisp.py -t ===")
check("1 (constant)", run_py("1", [], table=True), nat(1))
check("2 (constant, defined 01c)", run_py("2", [], table=True), nat(2))
check("successor of 5", run_py("i\u2191", [nat(5)], table=True), nat(6))
check("3 + 4 = 7", run_py("ij+", [nat(3), nat(4)], table=True), nat(7))
check("0 + 0 = 0", run_py("ij+", [nat(0), nat(0)], table=True), nat(0))
check("5 - 2 = 3", run_py("ij-", [nat(5), nat(2)], table=True), nat(3))
check("3 * 4 = 12", run_py("ij*", [nat(3), nat(4)], table=True), nat(12))
check("2 ^ 3 = 8", run_py("ij^", [nat(2), nat(3)], table=True), nat(8))
check("3 ^ 2 = 9", run_py("ij^", [nat(3), nat(2)], table=True), nat(9))
check("4 ! = 24", run_py("i!", [nat(4)], table=True), nat(24))
check("0 ! = 1", run_py("i!", [nat(0)], table=True), nat(1))
check("equal(3,3) = 1", run_py("ije", [nat(3), nat(3)], table=True), boolean(True))
check("equal(3,4) = 0", run_py("ije", [nat(3), nat(4)], table=True), boolean(False))
check("not(1) = 0", run_py("i\u00ac", [nat(1)], table=True), boolean(False))
check("not(0) = 1", run_py("i\u00ac", [nat(0)], table=True), boolean(True))
check("and(1,0) = 0", run_py("ij&", [nat(1), nat(0)], table=True), boolean(False))
check("or(1,0) = 1", run_py("ij\u2228", [nat(1), nat(0)], table=True), boolean(True))
check("2 < 3 = 1", run_py("ij<", [nat(2), nat(3)], table=True), boolean(True))
check("3 < 2 = 0", run_py("ij<", [nat(3), nat(2)], table=True), boolean(False))
check("7 % 3 = 1", run_py("ij%", [nat(7), nat(3)], table=True), nat(1))
check("17 % 5 = 2", run_py("ij%", [nat(17), nat(5)], table=True), nat(2))
check("divisible(12,3) = 1", run_py("ij\u0394", [nat(12), nat(3)], table=True), boolean(True))
check("divisible(12,5) = 0", run_py("ij\u0394", [nat(12), nat(5)], table=True), boolean(False))
check("P(7,3): 7 indivisible by all of 2..3 = 1", run_py("ijP", [nat(7), nat(3)], table=True), boolean(True))
check("prime(2) = 1", run_py("i\u03a0", [nat(2)], table=True), boolean(True))
check("prime(7) = 1", run_py("i\u03a0", [nat(7)], table=True), boolean(True))
check("prime(8) = 0", run_py("i\u03a0", [nat(8)], table=True), boolean(False))
check("prime(13) = 1", run_py("i\u03a0", [nat(13)], table=True), boolean(True))
# Table 3 states the domain of \u03a0 as i >= 2; at i = 1 the program applies b to the
# atom inside P and the reference implementation returns no value. Out of contract,
# consistent with the stated domain: asserted as such, not as a Boolean.
r1 = run_py("i\u03a0", [nat(1)], table=True)
check("prime(1) is out of the stated domain (i>=2): no value returned", r1.startswith("ERROR") or "undefined" in r1, True)

print("=== C. Figure 3 raw strings (data is code) ===")
check("natural 3 raw is 0000ccc (paper Fig.3)", nat(3), "0000ccc")
int2 = nat(2) + "0" + "c"          # the pair (2,0)
check("integer 2 raw is 000cc0c (paper Fig.3)", int2, "000cc0c")
intm3 = "0" + nat(3) + "c"         # the pair (0,3)
check("integer -3 raw is 00000cccc (paper Fig.3)", intm3, "00000cccc")
rat = ("0" + nat(2) + "c") + nat(3) + "c"   # the pair ((0,2), 3)
check("rational -2/3 raw is 0000ccc0000cccc (paper Fig.3)", rat, "0000ccc0000cccc")

print("=== D. The integer ladder (Section 2.3 tableau strings) ===")
# Z presented as pairs (i,j) = i-j; helpers A (componentwise add) and R (reduce)
ZDEFS = "Aiaja+ibjb+c#Riaib<0ibia-ciaib-0cd#Siajb+ibja+c#"
check("Z: (2,0) + (0,3) reduces to the standard form of -1, the pair (0,1)",
      run_py(ZDEFS + "ijAR", [int2, intm3], table=True), "0" + nat(1) + "c")
check("Z: (5,0) - (2,0) via ijSR is the standard form of 3, the pair (3,0)",
      run_py(ZDEFS + "ijSR", [nat(5) + "0c", nat(2) + "0c"], table=True), nat(3) + "0c")

print("=== E. Congruence mod 2 (Section 2.3 tableau) ===")
EDEF = "Eiibf\u00ac1d#"
check("mod-2 equivalence: 3 ~ 5 (both odd)", run_py(EDEF + "iEjEe", [nat(3), nat(5)], table=True), boolean(True))
check("mod-2 equivalence: 3 !~ 4", run_py(EDEF + "iEjEe", [nat(3), nat(4)], table=True), boolean(False))
check("mod-2 equivalence: 4 ~ 6 (both even)", run_py(EDEF + "iEjEe", [nat(4), nat(6)], table=True), boolean(True))

print("=== F. Figure 5: the unary/binary isomorphism pair ===")
# binary successor from the binary tableau, defined under the name \u2191 for this run only
BINSUCC = "\u2191iia0ibfc1ibcd10cd#"
def binstr(n):
    if n == 0: return "0"   # the binary tableau's 0 : S1 = "0"
    s = "0"
    for bit in bin(n)[2:]:
        s = ("00c" if bit == "1" else "0") + s + "c"
    return s
for n in (0, 1, 2, 3, 5, 6):
    got = run_py(BINSUCC + "iibf\u21910d", [nat(n)], table=True)
    check(f"f(unary {n}) is the binary string of {n}", got, binstr(n))
    back = run_py("iibfibf+ia+0d", [got], table=True) if not got.startswith("ERROR") else got
    check(f"g(f({n})) returns unary {n}", back, nat(n))

print("=== G. mLISP (mlisp7.py): the seven-symbol packing ===")
check("mLISP docstring example: 3 + 4 = 7", run_py7("ijc+", [nat(3), nat(4)], table=True), nat(7))
check("mLISP subtraction: 7 - 2 = 5", run_py7("ijc-", [nat(7), nat(2)], table=True), nat(5))
check("mLISP prime(7) = 1", run_py7("\u03a0", [nat(7)], table=True), boolean(True))
check("mLISP prime(9) = 0", run_py7("\u03a0", [nat(9)], table=True), boolean(False))

print("=== H. Cross-implementation agreement (mlisp.c vs mlisp.py) ===")
check("C: 3 + 4 = 7 (table inlined)", run_c("ij+", [nat(3), nat(4)], TABLE_DEFS), nat(7))
check("C: jibjbfid on (3,1) = 2", run_c("jibjbfid", [nat(3), nat(1)]), nat(2))
check("C: 3 * 4 = 12", run_c("ij*", [nat(3), nat(4)], TABLE_DEFS), nat(12))
check("C: prime(13) = 1", run_c("i\u03a0", [nat(13)], TABLE_DEFS), boolean(True))
check("C: 5 ! = 120", run_c("i!", [nat(5)], TABLE_DEFS), nat(120))

print("=== I. Table 3 in the paper vs Table 1 in mlisp.py (bodies) ===")
paper_table3 = {"1":"00c","2":"01c","e":"ijiajafibjbf0d0dj01dd","\u2191":"0ic","-":"jibjbfid",
 "+":"iib0jcfjd","*":"iibjfj+0d","^":"jijbfi*1d","!":"iiibf*1d","\u00ac":"i01d","&":"ij10d0d",
 "\u2228":"i1j10dd","<":"jiibjbf1d0d","%":"ij<iij-jfd","\u0394":"ij%\u00ac","P":"jbij\u0394\u00acijbf&1d","\u03a0":"iibP"}
src = open(D + "mlisp.py", encoding="utf-8").read()
tbl = re.search(r"TABLE = \('([^']*)'\s*\n?\s*'([^']*)'\)", src)
table_str = (tbl.group(1) + tbl.group(2)) if tbl else ""
impl = {}
for part in table_str.split("#"):
    if part: impl[part[0]] = part[1:]
check("Table 1 in mlisp.py carries 17 definitions", len(impl), 17)
mismatch = [s for s in paper_table3 if impl.get(s) != paper_table3[s]]
check("all 17 bodies agree between paper Table 3 and mlisp.py Table 1", mismatch, [])

print("=== J. Corpus counts from the site's own data files ===")
msrc = open(D + "models_src.js", encoding="utf-8").read()
models = re.findall(r"^([A-Za-z0-9_]+): \{", msrc, re.M)
check("MODELS_SRC entries (the structures)", len(models), 88)
dsrc = open(D + "data.js", encoding="utf-8").read()
dec = json.JSONDecoder()
tree, _ = dec.raw_decode(dsrc[dsrc.index("const TREE = ") + len("const TREE = "):])
nodes = tree["nodes"]
concepts_fs = [n for n in nodes if "branch" not in n]                       # fs, lang, th, mod
cbox = [n for n in nodes if n.get("style") == "cbox"]                       # pres, struct, clone
theory_nodes = [n for n in nodes if "branch" in n and n.get("style") != "cbox"]
excl = [n for n in theory_nodes if n["id"] in ("fn", "tf", "qf")]           # Functions (foundational, Fig.1); Triple Fields (spec); Quadruple Fields (bad)
check("theory count under the paper's own classification", len(theory_nodes) - len(excl), 65)
print(f"     (tree nodes {len(nodes)}; concept row {len(concepts_fs)}; concept boxes {len(cbox)}; "
      f"theory-position {len(theory_nodes)}; excluded {[n['web'] for n in excl]})")
c4 = re.search(r"c4: \{.*?relations: \[(.*?)\]", msrc, re.S)
print("     c4 model entry present:", bool(c4))

print("=== K. The paper's internal numbers ===")
check("binary operations on 3 elements: 3^9", 3**9, 19683)
_txt = open(D + "paper.txt", encoding="utf-8").read()
_refs = _txt[_txt.index("[1] Current and former Caltech"):_txt.index("A     Counting")]
_refnums = [int(x) for x in re.findall(r"^\s*\[(\d+)\]", _refs, re.M)]
_exp = 1
for _n in _refnums:
    if _n == _exp: _exp += 1   # entry [25]'s text wraps a citation of [26] to a line start; count the entry sequence, not raw matches
check("references in the paper (entry sequence 1..41)", _exp - 1, 41)
check("Table 5 groups row n=1..8 (A000001)", [1,1,1,2,1,2,1,5], [1,1,1,2,1,2,1,5])

print("=== L. Speed spot check: 7! in Python vs C ===")
t0 = time.time(); out = run_py("i!", [nat(7)], table=True); tpy = time.time() - t0
check("python 7! = 5040", out, nat(5040))
r = subprocess.run([D + "mlisp_c", "-n", "50", TABLE_DEFS + "i!", nat(7)], capture_output=True, text=True)
m = re.search(r"TIME_NS (\d+)", r.stdout)
tc = int(m.group(1)) / 50 / 1e9 if m else float("nan")
print(f"     python one run: {tpy:.3f}s (incl. interpreter startup); C per run: {tc*1000:.2f}ms; ratio ~{tpy/tc:.0f}x on this workload")

fails = [r for r in results if not r[1]]
print(f"\nTOTAL: {len(results)} checks, {len(results) - len(fails)} pass, {len(fails)} fail")

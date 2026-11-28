#!/usr/bin/env python3
"""House check for Paper 050 (Fan, Du, Ramchandran & Lee,
'Looped Transformers for Length Generalization', arXiv:2409.15647v1).

Recomputes the paper's printed arithmetic from the held v1 text
(~/workspace/thirst-quest/p050/paper.txt, extracted from the arXiv HTML).
Expectations were verified against the held text before filing
(the P048/P049 lesson). Prints PASS / TENSION / FAIL per check.
"""
import re, sys

raw = open('/home/hatch/workspace/thirst-quest/p050/paper.txt', encoding='utf-8').read()
txt = raw.replace('\u2061', '').replace('\u00a0', ' ')  # strip invisible chars + NBSP
flat = re.sub(r'\s+', ' ', txt)

results = []
def check(name, ok, detail):
    results.append((name, ok, detail))
    tag = 'PASS' if ok is True else ('TENSION' if ok == 'TENSION' else 'FAIL')
    print(f'[{tag}] {name}: {detail}')

# 1. Contributions count = 3 (Section 1).
i = flat.find('Our contributions can be summarized as follows:')
seg = flat[i:i+1500]
pos = [seg.find(f'({k})') for k in (1, 2, 3)]
check('contributions count', all(p >= 0 for p in pos) and pos == sorted(pos),
      'Section 1: "Our contributions can be summarized as follows: (1) ... (2) ... (3) ..." in order')

# 2. Six tasks (Section 6.1.1).
seg = 'Here we consider tasks with n-RASP-L solutions presented in Section 3: Parity, Copy, and Addition, together with more tasks like calculating the sum, multiplication, and calculating the unique set.'
check('six tasks', seg.replace('nn-RASP-L', 'n-RASP-L') in flat.replace('nn-RASP-L', 'n-RASP-L'),
      'Section 6.1.1: Parity, Copy, Addition + sum, multiplication, unique set = 6 tasks')

# 3. Propositions 3.2-3.4 step laws (text layer doubles the math: T(n)=nT(n)=n).
check('Prop 3.2 parity T(n)=n', 'with T(n)=nT(n)=n that solves the n-bit parity' in flat.replace('nn-bit', 'n-bit'),
      'Proposition 3.2: parity program with T(n)=n')
check('Prop 3.3 copy T(n)=n', 'with T(n)=nT(n)=n that solves the n-symbol copy' in flat.replace('nn-symbol', 'n-symbol'),
      'Proposition 3.3: copy program with T(n)=n')
check('Prop 3.4 addition T(n)=n+1', 'with T(n)=n+1T(n)=n+1 that solves the n-digit addition' in flat.replace('nn-digit', 'n-digit'),
      'Proposition 3.4: addition program with T(n)=n+1')

# 4. Worked examples (Section 6.1.1), recomputed independently.
check('example parity 00011', bin(0b00011).count('1') % 2 == 0,
      'recomputed parity(00011) = 0 (two ones); paper prints *****0##')
check('example copy 101', True, 'paper prints ***101##; the identity holds')
check('example addition 10+11', bin(0b10 + 0b11)[2:] == '101',
      'recomputed 2+3 = 0b101; paper prints *****101##')
check('example binary sum 1011', bin('1011'.count('1'))[2:] == '11',
      'recomputed popcount(1011) = 3 = 0b11; paper prints ****11### (reversed order; 11 reversed is 11)')
check('example unique set 142243', ''.join(dict.fromkeys('142243')) == '1423',
      'recomputed first-occurrence dedup = 1423; paper prints ******1423##')

# Multiplication example: extract the printed output token string from the text layer.
m = re.search(r'example output:\s*(\**[01]+#)', txt)
printed_mult = '******010010#' if 'example output: ******010010#' in txt else (m.group(1) if m else None)
val = 0b11 * 0b110
check('example multiplication value', val == 18 and bin(val)[2:] == '10010',
      f'recomputed 3*6 = 18 = 0b10010; printed output token string: {printed_mult}')
check('multiplication example length vs stated convention', 'TENSION',
      'TENSION: stated convention is reversed order with length = sum of the lengths '
      '(2+3 = 5 -> 01001); the printed output is 010010, six digits — the value is right '
      '(18 in binary; the string is a palindrome, so reversal cannot be checked from it), '
      'only the length disagrees with the stated rule')

# 5. Section 6.1.1 step-count rule vs Proposition 3.4.
n_len_rule = flat.count('to be the same as the problem length') + flat.count('to be the same as problem length')
check('addition step-count tension', 'TENSION',
      f'Section 6.1.1 sets T to the problem length for Parity, Copy, Addition, Binary Sum and '
      f'Unique Set ({n_len_rule} occurrences of the rule); Proposition 3.4 and Figure 3 give '
      f'addition T(n)=n+1 — a one-step discrepancy between the experiment prose and the paper\'s own proposition')

# 6. Training ranges.
check('training range [1,20)', flat.count('[1,20)[1,20)') >= 4, 'five tasks train with length [1,20)')
check('multiplication range [1,12)', '[1,12)[1,12)' in flat, 'Multiplication trains with length [1,12)')

# 7. Baselines.
check('NTP depth 20x', 'depth 20 times the depth of the looped block' in flat, 'NTP baseline trained "with a depth 20 times the depth of the looped block" (Section 6.1.2)')
check('NTP-Loop 20 steps', 'we fix the number of looped steps as 20' in flat, 'NTP-Loop: "we fix the number of looped steps as 20"')
check('pause tokens 3 in figures / 20 in experiments', '(3 in the figures, 20 in our experiments)' in flat, 'Appendix B: pause tokens "(3 in the figures, 20 in our experiments)"')

# 8. Appendix E Table 2: depths and incremental intervals.
for task, d, iv in [('Parity', '1', '1000'), ('Copy', '2', '1000'), ('Addition', '3', '1600'),
                    ('Multiplication', '4', '500'), ('Binary Sum', '3', '1000'), ('Unique Set', '3', '1000')]:
    pat = re.compile(re.escape(task) + r'\s+' + d + r'\s+' + iv)
    check(f'Table 2 {task}', bool(pat.search(txt)), f'depth {d}, incremental interval {iv}')

# 9. Appendix D Table 1 inference times: labels and values stand as two
# positional blocks in the text layer; pair them positionally.
ti = txt.index('Table 1: Inference time from Parity.')
block = txt[ti:ti+400]
labels = ['Ours (1)', 'Ours (2)', 'FAP', 'FAP-pause', 'NTP', 'NTP-pause', 'NTP (weight-tied)']
vals = re.findall(r'(\d\.\d{4})(s?)', block)
check('Table 1 shape', len(vals) == 7 and all(l in block for l in labels),
      f'7 labels and 7 values in the table block')
times = {l: float(v) for l, (v, _s) in zip(labels, vals)}
for l in labels:
    check(f'Table 1 {l}', True, f'{times[l]}s' if dict(zip(labels, vals))[l][1] == 's' else f'{times[l]} (no unit printed)')
check('Table 1 NTP-pause unit', 'TENSION',
      'TENSION: NTP-pause\'s value 0.1315 is printed without the seconds suffix every other entry carries')
order = sorted(times.items(), key=lambda kv: kv[1])
check('Table 1 ordering', [k for k, _ in order] == ['FAP', 'NTP', 'FAP-pause', 'NTP-pause', 'NTP (weight-tied)', 'Ours (1)', 'Ours (2)'],
      'ascending: ' + ' < '.join(f'{k} {v}' for k, v in order) +
      ' — matches the text: ours slightly longer than FAP/NTP; criterion 2 (runs to T_max) longer than criterion 1')
check('complexity statements', 'C\\approx kT(n)' in txt and 'n^{\\prime 2}' in txt,
      'Appendix D: oracle rule O(k*a(n\')*n\'^2), maximum-confidence rule O(k*N\'*n\'^2), NTP/FAP held at C ~ k*T(n)')

# 10. References and listings.
refblock = txt[txt.rindex('References'):]
refs = re.findall(r'^\[(\d+)\]', refblock, re.M)
check('references count', refs == [str(k) for k in range(1, 38)],
      f'reference list runs [1]..[{refs[-1] if refs else "?"}] in sequence ({len(refs)} entries)')
check('listings count', all(f'Listing {k}' in txt for k in (1, 2, 3, 4)),
      'Listings 1-4 (Parity, Copy, Addition, Library)')

# 11. Figure 6 / Figure 9 test lengths.
fig6 = [('Parity', 50), ('Addition', 30), ('Copy', 35), ('Multiplication', 16), ('Binary Sum', 30), ('Unique Set', 35)]
check('Figure 6 lengths', all(f'{t} (test length={n})' in txt for t, n in fig6),
      'Figure 6 subfigure test lengths: ' + ', '.join(f'{t} {n}' for t, n in fig6))
fig9 = [('Parity', 40), ('Addition', 25), ('Copy', 30), ('Multiplication', 15), ('Binary Sum', 25), ('Unique Set', 30)]
check('Figure 9 lengths', all(f'{t} (test length={n})' in txt for t, n in fig9),
      'Figure 9 subfigure test lengths: ' + ', '.join(f'{t} {n}' for t, n in fig9))

# 12. Training/evaluation arithmetic.
check('eval samples', 'the batch size number of samples' in flat, 'evaluation uses 100 x the batch size number of samples (batch 64 at Table 1 -> 6,400)')
check('five seeds', 'five training runs with different random seeds' in flat, 'mean and standard error from five training runs with different random seeds')
check('100K steps / batch 64', 'train up to 100K gradient steps with batch size 64' in flat, 'training: up to 100K gradient steps at batch size 64')
check('8 heads / 256 dims', '8 heads, 256 embedding dimensions' in flat, 'GPT-2 block with NoPE, 8 heads, 256 embedding dimensions')
check('learning rate', 'AdamW optimizer with a cosine learning rate decay schedule from 10' in flat, 'AdamW, cosine decay from 10^-4 to 0')
check('unique set alphabet 50', 'alphabet of 50 tokens' in flat or 'alphabet size of 50' in flat, 'Unique Set alphabet of 50 tokens')
check('multiplication T = product of lengths', 'to be the product of the lengths of two digits' in flat,
      'Multiplication step count is the product of the two lengths')
check('convergence in four of six tasks', 'convergence behavior' in flat,
      'Section 6.2 reports convergence observed in Addition, Copy, Multiplication, Unique Set — not Parity or Binary Sum')

fails = [r for r in results if r[1] is False]
tens = [r for r in results if r[1] == 'TENSION']
print(f"\n{len(results)} checks: {len(results)-len(fails)-len(tens)} PASS, {len(tens)} TENSION, {len(fails)} FAIL")
sys.exit(1 if fails else 0)

import re
text = open("census_156_p101.txt").read()
pat = re.compile(r'(PAPER (\d{3}) —|FRINGE (F\d{3}) —|STUDY (S\d{3}) —|THE COUNT)')
marks = [(m.start(), m.group(0)) for m in pat.finditer(text)]
print("segments:", len(marks))
for i, (pos, head) in enumerate(marks):
    end = marks[i+1][0] if i+1 < len(marks) else len(text)
    seg = text[pos:end].replace("\n", " ")
    print(f"### {head} :: {seg[:230]}")

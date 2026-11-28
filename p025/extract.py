import importlib.util, sys, json
spec = importlib.util.spec_from_file_location("pp", "/home/hatch/workspace/phext/parse_phext.py")
pp = importlib.util.module_from_spec(spec); spec.loader.exec_module(pp)
scrolls = dict()
order = []
for c, t in pp.parse("/home/hatch/workspace/research-tracker/research.phext"):
    scrolls[c] = t; order.append(c)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "toc":
        for c in order:
            t = scrolls[c].strip().splitlines()
            title = t[0].strip('# ').strip() if t else '(empty)'
            print(c, '|', len(scrolls[c]), '|', title[:100])
    elif mode == "get":
        for c in sys.argv[2:]:
            print("="*20, c, "="*20)
            print(scrolls.get(c, "(MISSING)"))

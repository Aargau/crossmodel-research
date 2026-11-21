import re, sys, os
root = sys.argv[1]
targets = sys.argv[2:]
pat = re.compile(r'^\s*(?:public\s+)?(?:meta\s+)?import\s+([A-Za-z0-9_.]+)', re.M)
cache = {}
def imports(mod):
    if mod in cache: return cache[mod]
    path = os.path.join(root, mod.replace('.', '/') + '.lean')
    try:
        txt = open(path, encoding='utf-8').read()
    except OSError:
        cache[mod] = []; return []
    cache[mod] = pat.findall(txt)
    return cache[mod]
for t in targets:
    seen, stack, stacks_hits, lines = set(), [t], set(), 0
    while stack:
        m = stack.pop()
        if m in seen: continue
        seen.add(m)
        for i in imports(m):
            if i.startswith('Stacks'): stacks_hits.add((m, i))
            elif i.startswith('Mordell'): stack.append(i)
    for m in seen:
        p = os.path.join(root, m.replace('.', '/') + '.lean')
        if os.path.exists(p): lines += sum(1 for _ in open(p, encoding='utf-8'))
    print(f"{t}: {len(seen)} Mordell modules, {lines} lines, Stacks imports in closure: {len(stacks_hits)}")
    for m, i in sorted(stacks_hits)[:4]: print("    ", m, "->", i)

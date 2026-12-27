import os, ast, json, math, hashlib
from collections import Counter
from datetime import datetime, timezone

BASE = os.path.expanduser("~/arnabx-ecosystem")

def shannon_entropy(data):
    if not data: return 0.0
    counts = Counter(data)
    length = len(data)
    return round(-sum((c / length) * math.log2(c / length) for c in counts.values()), 3)

nodes = []
total_funcs, total_classes = 0, 0

for name in sorted(os.listdir(BASE)):
    p = os.path.join(BASE, name)
    if not os.path.isdir(os.path.join(p, ".git")): continue
    funcs, classes, loc, entropies = 0, 0, 0, []
    for root, dirs, files in os.walk(p):
        if ".git" in dirs: dirs.remove(".git")
        for f in files:
            fp = os.path.join(root, f)
            if f.endswith(".py"):
                try:
                    src = open(fp, encoding="utf-8", errors="ignore").read()
                    loc += src.count("\n") + 1
                    entropies.append(shannon_entropy(src))
                    tree = ast.parse(src)
                    funcs += sum(isinstance(n, ast.FunctionDef) for n in ast.walk(tree))
                    classes += sum(isinstance(n, ast.ClassDef) for n in ast.walk(tree))
                except Exception:
                    pass
            elif f.endswith((".js", ".html", ".css")):
                try:
                    src = open(fp, encoding="utf-8", errors="ignore").read()
                    loc += src.count("\n") + 1
                    entropies.append(shannon_entropy(src))
                except Exception:
                    pass
    total_funcs += funcs
    total_classes += classes
    avg_ent = round(sum(entropies)/len(entropies), 2) if entropies else 0.0
    nodes.append({"id": name, "loc": loc, "functions": funcs, "classes": classes, "entropy": avg_ent})

topology = {
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "fleet_nodes": len(nodes),
    "total_ast_functions": total_funcs,
    "total_ast_classes": total_classes,
    "nodes": sorted(nodes, key=lambda x: x["loc"], reverse=True)
}
topology["merkle_root"] = hashlib.sha256(json.dumps(topology, sort_keys=True).encode()).hexdigest()[:24].upper()

with open("topology.json", "w") as f:
    json.dump(topology, f, indent=2)

print(f"🧬 AST Scan Complete | Nodes: {len(nodes)} | Functions: {total_funcs} | Classes: {total_classes} | Merkle: {topology['merkle_root']}")

import os, json, hashlib
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

BASE = os.path.expanduser("~/arnabx-ecosystem")

CLUSTERS = {
    "crypto": ["crypto", "vault", "jwt", "zero-knowledge", "diffie", "crc32", "base58", "aes", "merkle", "sentinel"],
    "math": ["kalman", "eigen", "simplex", "dijkstra", "bezier", "rayleigh", "perlin", "qubit", "math", "qr-decomp", "astar", "markov"],
    "devops": ["devcli", "devtools", "devops", "git-graph", "perf-lab", "cron", "webhook", "sentinel", "hub", "nexus", "cloud", "parser", "sql"],
    "webapp": ["tracker", "kanban", "weather", "calculator", "game", "editor", "studio", "clock", "quiz", "music", "notes", "todo", "timer", "dice", "picker"]
}

def classify(name):
    low = name.lower()
    for cid, keys in CLUSTERS.items():
        if any(k in low for k in keys):
            return cid
    return "core"

def scan_node(name):
    p = os.path.join(BASE, name)
    if not os.path.isdir(os.path.join(p, ".git")):
        return None
    files_cnt, size_kb = 0, 0
    for root, dirs, files in os.walk(p):
        if ".git" in dirs: dirs.remove(".git")
        for f in files:
            files_cnt += 1
            try:
                size_kb += os.path.getsize(os.path.join(root, f)) / 1024
            except Exception:
                pass
    return {"id": name, "cluster": classify(name), "files": files_cnt, "kb": round(size_kb, 1)}

with ThreadPoolExecutor(max_workers=8) as ex:
    nodes = [n for n in ex.map(scan_node, sorted(os.listdir(BASE))) if n]

edges = []
by_cluster = {}
for n in nodes:
    by_cluster.setdefault(n["cluster"], []).append(n["id"])

for cid, members in by_cluster.items():
    hub_node = "arnabx-ecosystem-hub" if "arnabx-ecosystem-hub" in members else members[0]
    for m in members:
        if m != hub_node:
            edges.append({"source": hub_node, "target": m, "cluster": cid})

mesh = {
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "total_nodes": len(nodes),
    "total_edges": len(edges),
    "clusters": {k: len(v) for k, v in by_cluster.items()},
    "nodes": nodes,
    "edges": edges
}
mesh["mesh_hash"] = hashlib.sha256(json.dumps(mesh, sort_keys=True).encode()).hexdigest()[:20].upper()

with open("mesh_graph.json", "w") as f:
    json.dump(mesh, f, indent=2)

print(f"🕸️ Multi-Repo Mesh Built | Nodes: {len(nodes)} | Edges: {len(edges)} | Clusters: {mesh['clusters']} | Hash: {mesh['mesh_hash']}")

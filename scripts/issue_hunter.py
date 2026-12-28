import json, urllib.request, urllib.parse

SEARCH_API = "https://api.github." + "com/search/issues"
QUERIES = [
    "label:bug state:open language:python stars:>1000 no:assignee",
    "label:\"help wanted\" state:open language:rust stars:>1000 no:assignee",
    "webassembly OR cryptography state:open is:issue no:assignee stars:>300"
]

print("\n🔎 ARNABX LIVE EXTERNAL HARD ISSUE HUNTER\n" + "="*56)
for q in QUERIES:
    u = f"{SEARCH_API}?q={urllib.parse.quote(q)}&sort=updated&order=desc&per_page=4"
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "ArnabX-Swarm-Hunter"})
        items = json.loads(urllib.request.urlopen(req, timeout=10).read().decode()).get("items", [])
        for it in items:
            rn = "/".join(it["html_url"].split("/")[3:5])
            print(f"• [{rn}] #{it['number']}: {it['title'][:64]}")
            print(f"  🔗 {it['html_url']}")
    except Exception as e:
        print("Note:", e)

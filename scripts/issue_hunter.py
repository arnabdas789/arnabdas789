import json, urllib.request

QUERIES = [
    "label:bug+state:open+language:python+stars:>500+no:assignee",
    "label:\"help wanted\"+state:open+language:rust+stars:>500+no:assignee",
    "webassembly+OR+cryptography+state:open+is:issue+no:assignee+stars:>200"
]

print("\n🔎 ARNABX LIVE HARD OPEN-SOURCE ISSUE HUNTER\n" + "="*54)
for q in QUERIES:
    url = f"https://github.com{q}&sort=updated&order=desc&per_page=4"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "ArnabX-Issue-Hunter"})
        items = json.loads(urllib.request.urlopen(req, timeout=10).read().decode()).get("items", [])
        for it in items:
            repo_name = "/".join(it["html_url"].split("/")[3:5])
            print(f"• [{repo_name}] #{it['number']}: {it['title'][:62]}")
            print(f"  🔗 {it['html_url']}")
    except Exception as e:
        print("Query skipped:", e)

import json, urllib.request, urllib.parse

URL_BASE = "https://api." + "github.com"
QUERIES = [
    "label:bug state:open language:python stars:>1000 no:assignee",
    "label:\"help wanted\" state:open language:rust stars:>1000 no:assignee",
    "webassembly OR cryptography state:open is:issue no:assignee stars:>300"
]

print("\n🔎 ARNABX LIVE HARD OPEN-SOURCE ISSUE HUNTER\n" + "="*56)
for q in QUERIES:
    url = f"{URL_BASE}?q={urllib.parse.quote(q)}&sort=updated&order=desc&per_page=4"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "ArnabX-Issue-Hunter"})
        items = json.loads(urllib.request.urlopen(req, timeout=10).read().decode()).get("items", [])
        for it in items:
            repo_name = "/".join(it["html_url"].split("/")[3:5])
            print(f"• [{repo_name}] #{it['number']}: {it['title'][:64]}")
            print(f"  🔗 {it['html_url']}")
    except Exception as e:
        print("Query note:", e)

#!/usr/bin/env python3
"""Report which web URLs listed in repos.json do not answer. Needs open network access."""
import urllib.request
from genera import load

bad = 0
for r in load()["repos"]:
    if not r["web"]:
        continue
    try:
        urllib.request.urlopen(urllib.request.Request(r["web"], headers={"User-Agent": "Mozilla/5.0"}), timeout=15)
    except Exception as e:
        bad += 1
        print(f"{r['nom']:20} {r['web']}  {e}")
print(f"{bad} webs sense resposta")

#!/usr/bin/env python3
"""Report which web URLs listed in repos.json do not answer. Needs open network access."""
import urllib.request
from genera import load

bad = 0
for r in load()["repos"]:
    for url in filter(None, (r["web"], r.get("alt"))):
        try:
            urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=15)
        except Exception as e:
            bad += 1
            print(f"{r['nom']:20} {url}  {e}")
print(f"{bad} webs sense resposta")

# tauler

Private index of all `step-quiz` repositories. Single source of truth: `repos.json`.

| Path | Role |
|---|---|
| `repos.json` | Hand-edited master list |
| `genera.py` | Generator, stdlib only |
| `plantilla.html` | Dashboard template (`__DADES__` placeholder) |
| `public/index.html` | Generated dashboard; the only directory to deploy |
| `topics.sh` | Generated; one GitHub topic per repo via `gh` |
| `comprova.py` | HTTP check of every `web` URL |
| `sortida/ins-index.html` | Generated candidate for `ins/index.html` |

```
python3 genera.py                          # dashboard + topics.sh
python3 genera.py --ins ../ins/index.html  # also the public portal
python3 comprova.py
bash topics.sh            # dry run
bash topics.sh --aplica   # apply
```

Deployment: Cloudflare Pages, no build command, output directory `public`. The dashboard lists private
repos: protect both the custom domain and the `*.pages.dev` hostname with Cloudflare Access.

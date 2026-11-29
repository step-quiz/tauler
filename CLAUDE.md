# CLAUDE.md — tauler

## Context
Owner: David, secondary-school maths teacher (Catalonia), C programmer. Talk to him in Catalan.
All UI text is Catalan. Markdown documents addressed to an AI are written in English.

## Invariants
- `repos.json` is the only hand-edited data. Never hand-edit `public/index.html`, `topics.sh` or `sortida/`.
- After editing `repos.json` or `plantilla.html`: run `python3 genera.py` and commit the outputs.
- Owner's decision (2026-11-29): the dashboard is public and lists all repos, private ones included
  (names, descriptions, links). Never add private code, secrets or pupil data.
- Python stdlib only; static HTML/CSS/JS; no build step on the host.
- Commit messages must not contain `[skip ci]`, `[ci skip]` or `[cf-pages-skip]` (Cloudflare Pages would not publish).
- ZIP deliveries: archive root = repo root.

## Schema of `repos.json`
- `repos[]`: `nom`, `cat` (key of `categories`, also used as GitHub topic: lowercase, digits, hyphens),
  `desc`, `privat`; optional `web` (default `https://<nom>.step-quiz.net/`, `""` = no web);
  optional `alt` (second link, GitHub Pages `https://step-quiz.github.io/<nom>/`; button "github.io");
  optional `portal` {`seccio`, `ordre`, `titol`, `icona`} = card on the public portal `ins`.
- `portal_extres[]`: portal cards that are not repos (`url`, `etiqueta` required).
- `portal_seccions[]`: `id`, `classe` (CSS class in `ins`), `titol`.
- A repo with `privat: true` must not carry `portal` unless its web is meant to be public.

## Notes
- `logocat` is published at `logo.step-quiz.net`.
- `desc` of private repos comes from their GitHub description or name; their code was not read.
- `topics.sh` only adds topics. Changing a category does not remove the old topic.

# diagrams

Źródła w `src/*.mmd` (Mermaid), obrazy `*.png` osadzane w Markdown.

## Styl

Odręczny (*sketchy*), pastelowe wypełnienia, zaokrąglone ramki. Nagłówek każdego pliku `.mmd`:

```yaml
---
config:
  look: handDrawn
  theme: base
  themeVariables:
    fontFamily: "Patrick Hand"
    fontSize: 22px
    lineColor: "#3b3b3b"
    primaryTextColor: "#2b2b2b"
    clusterBkg: "#fffdf7"
    clusterBorder: "#9a9a9a"
    edgeLabelBackground: "#fffdf7"
    radius: 18
---
```

Węzły zaokrąglone: `A("tekst")`. Kolory przez `classDef`:

| Klasa | Wypełnienie / obrys | Znaczenie |
|---|---|---|
| `start` | `#ffe08a` / `#b8860b` | start, zespół, pomysł |
| `feas` | `#ffb3a7` / `#c0392b` | wykonalność, Business Case |
| `found` | `#a8d8ea` / `#2b6f8f` | podstawy: wymagania, architektura |
| `dev` / `risk` | `#c3e6a5` / `#4a7c2a` | realizacja, ryzyka |
| `later` | `#e6e6e6` / `#7a7a7a` | poza zakresem |

## Renderowanie

```bash
pip install playwright && playwright install chromium
python diagrams/render.py              # wszystkie diagramy
python diagrams/render.py diagrams/src/x.mmd    # jeden
```

Skrypt mocniej „rozmazuje” kreskę niż domyślny Mermaid. Do szybkiego podglądu wystarczy [mermaid.live](https://mermaid.live).

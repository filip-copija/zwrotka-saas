# CLAUDE.md

Kontekst dla asystenta AI pracującego w tym repo.

## Projekt

- **Zwrotka**: SaaS do obsługi zwrotów i reklamacji dla małych i średnich e-sklepów.
- Projekt studencki (UEK, *Projekty IT*, ćwiczenia). Ocenia się **odwzorowanie pracy projektowej**: Business Case, wymagania, organizację pracy, ryzyka. Działające MVP jest dodatkiem, nie warunkiem.
- Metodyki: AgilePM (cykl życia, MoSCoW, timeboxy) i PRINCE2 (role, zarządzanie ryzykiem).
- Zespół 3–4 osoby, praca przez pull requesty.
- Aktualny etap i kolejne kroki: `PLAN.md`. Podjęte decyzje: `docs/decyzje.md`.

## Gdzie co leży

| Ścieżka | Przeznaczenie |
|---|---|
| `docs/` | Dokumenty projektu, numerowane według kolejności powstawania |
| `learning-materials/` | Notatki do nauki pojęć i metodyk |
| `diagrams/src/*.mmd` → `diagrams/*.png` | Diagramy (źródło → obraz) |
| `data/` | Dane źródłowe i przykładowe |

## Dokumenty, notatki, diagramy

- Styl pisania dokumentów i notatek do nauki: `CONTRIBUTING.md`. Obowiązuje także przy tekstach generowanych przez asystenta.
- Styl i renderowanie diagramów: `diagrams/README.md` (render: `python diagrams/render.py`).
- Niczego nie zmyślamy o prowadzącym, terminach ani wymaganiach przedmiotu. Niepewne rzeczy oznaczaj jako **do potwierdzenia**.

## Git

- Proces: zbierz kontekst (`git status`, `git log`), pokaż plan commitów w tabeli, czekaj na akceptację planu i każdego commita osobno.
- Staging tylko po konkretnych ścieżkach.
- Wiadomość commita: Conventional Commits, temat + ewentualnie treść. Na tym koniec: bez stopek (trailerów), bez emoji.
- Tożsamość git = osoba z zespołu, która zleca commit. Nie zmieniaj autora ani konfiguracji hooków.
- Push i operacje na zdalnym repo tylko na wyraźne polecenie.
- Nie usuwaj plików bez potwierdzenia.

# AgilePM i PRINCE2

Dwie metodyki, które łączymy: **AgilePM** odpowiada za to, *jak* dostarczamy rozwiązanie etapami, a **PRINCE2** za to, *jak* projektem zarządzamy i kontrolujemy ryzyko.

<p align="center"><img src="../diagrams/fazy-agilepm.png" alt="Fazy AgilePM" width="820"></p>

## AgilePM: cykl życia

| Faza | Pytanie | Główne produkty | U nas |
|---|---|---|---|
| **Pre-Project** | Czy w ogóle warto zaczynać? | Terms of Reference | zespół, pomysł, problem |
| **Feasibility** (wykonalność) | Czy projekt ma sens biznesowy i techniczny? | Feasibility Assessment, zarys Business Case i planu | Business Case, opcje |
| **Foundations** (podstawy) | Co dokładnie, jak i w jakiej kolejności? | Business Case (baseline), Prioritised Requirements List, architektura, podejście do wytwarzania, Delivery Plan | wymagania + MoSCoW, architektura, sposób pracy, ryzyka |
| **Evolutionary Development** | Budowa w timeboxach | Evolving Solution, plany i przeglądy timeboxów | opcjonalne MVP |
| **Deployment** | Wydanie przyrostu użytkownikom | Deployed Solution, Increment Review | poza zakresem semestru |
| **Post-Project** | Czy osiągnęliśmy zakładane korzyści? | Benefits Assessment | poza zakresem semestru |

### Jak działają kluczowe fazy

- **Feasibility.** Krótka faza, która tanio odsiewa złe pomysły. Nie wchodzi w szczegóły. *Zwrotka:* własny SaaS, gotowe narzędzie czy Do Nothing.
- **Foundations.** Ustala zakres, sposób pracy, ludzi i terminy oraz cykl życia projektu. Wymagania są tu wysokopoziomowe. Na końcu fazy Business Case dostaje baseline. *Zwrotka:* lista wymagań z MoSCoW i zarys architektury, bez szczegółów ekranów.
- **Evolutionary Development.** Szczegóły wymagań powstają w trakcie budowy, w timeboxach trwających 2–4 tygodnie. Termin jest stały, a przy braku czasu wypada zakres Could lub Should.

### To nie jest wodospad

- Po **Deployment** proces wraca do Evolutionary Development (kolejny przyrost), do Foundations (zmiana podstaw), a w razie potrzeby do Feasibility.
- W małych projektach Feasibility i Foundations można połączyć w jedną fazę. U nas granica między nimi jest płynna, bo to mały projekt.

Dokumentacja z ćwiczeń to rozwinięcie faz **Feasibility** i **Foundations**.

## AgilePM: 8 zasad

1. Skup się na potrzebie biznesowej.
2. Dostarczaj na czas.
3. Współpracuj.
4. Nigdy nie obniżaj jakości.
5. Buduj przyrostowo na solidnych podstawach.
6. Rozwijaj iteracyjnie.
7. Komunikuj się stale i jasno.
8. Wykazuj kontrolę.

## AgilePM: kluczowe mechanizmy

- **Stałe czas, koszt i jakość, zmienny zakres.** Gdy brakuje czasu, wycina się wymagania z najniższym priorytetem, a termin zostaje.
- **MoSCoW:** wymagania *Must* zajmują najwyżej ok. **60%** pracy, *Could* ok. 20%. Reszta to bufor, który chroni termin.
- **Timebox:** krótki okres (zwykle 2–4 tygodnie) z celem, zakończony przeglądem.

## PRINCE2: co bierzemy

| Element | Znaczenie |
|---|---|
| **Uzasadnienie biznesowe** | Projekt trwa, dopóki Business Case jest aktualny |
| **Zarządzanie etapami** | Decyzja o kolejnym etapie zapada po przeglądzie poprzedniego |
| **Zarządzanie przez wyjątki** | Kierownictwo reaguje tylko po przekroczeniu ustalonych tolerancji (czas, koszt, zakres) |
| **Komitet sterujący** (Project Board) | **Executive** odpowiada za uzasadnienie biznesowe, **Senior User** reprezentuje użytkowników, **Senior Supplier** reprezentuje wykonawców |

## PRINCE2: zarządzanie ryzykiem

- **Procedura:** identyfikacja → ocena → planowanie reakcji → wdrożenie → komunikacja.
- **Opis ryzyka:** przyczyna → zdarzenie → skutek. Na przykład: *bo* sklepy używają różnych platform, *może* integracja się opóźnić, *przez co* pilot ruszy później.
- **Ocena:** prawdopodobieństwo × wpływ (np. skala 1–5).

| Reakcje na zagrożenia | Reakcje na szanse |
|---|---|
| unikaj · ograniczaj · przenieś · współdziel · zaakceptuj · przygotuj plan awaryjny | wykorzystaj · wzmocnij · współdziel · odrzuć |

Rejestr obejmuje też **szanse**, np. nowe przepisy zwiększają popyt na proste narzędzia do zwrotów.

## Źródła

- [Agile Business Consortium, DSDM Project Framework, rozdz. 6: Process](https://agilebusiness.org/page/ProjectFramework_06_Process)
- [Agile Business Consortium, Glossary](https://www.agilebusiness.org/page/ProjectFramework_18_AppendixAGlossary)
- [AgilePM wiki, DSDM Process](https://agilepm.wiki/dsdm-agile-project-framework/process/)

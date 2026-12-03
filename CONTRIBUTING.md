# Jak tu pracujemy

## Styl dokumentów i notatek

Piszemy **notatki robocze, nie elaboraty**. Dokument ma się dać przeczytać w kilka minut i od razu zrozumieć, co ustaliliśmy i dlaczego.

| Zamiast | Piszemy |
|---|---|
| akapitu z wyliczeniem | listy lub tabeli |
| „system powinien umożliwiać użytkownikowi…” | „Klient zgłasza zwrot” |
| ogólników („wysoka jakość”) | miary („odpowiedź < 2 s”, „99,5% dostępności”) |
| opisu procesu słowami | diagramu + 2–3 zdań komentarza |
| powtarzania definicji | samego pojęcia, wyjaśnionego w notatkach do nauki |

Zasady:

- **Jeden dokument = jeden temat.** Na górze status (*szkic / do przeglądu / gotowe*) i etap projektu.
- **Najpierw wniosek, potem uzasadnienie.**
- **Dokumenty w `docs/` są samodzielne.** Opisują *nasz* projekt i nie tłumaczą teorii.
- **Teoria trafia do `learning-materials/`.** Każde pojęcie, metoda lub skrót z `docs/` ma tam krótkie wyjaśnienie z przykładem z naszego projektu. Nowe pojęcie w dokumencie = nowy wpis w notatkach, w tym samym PR.
- **Fakty mają źródła** (lista na końcu dokumentu). Szacunki oznaczamy jako **założenie**, niepewne informacje jako **do potwierdzenia**.
- Po polsku. Termin angielski w nawiasie przy pierwszym użyciu.

## Notatki do nauki (`learning-materials/`)

- Jeden plik = jeden obszar (np. słowniczek, metodyka, typy produktów), numerowane w kolejności nauki.
- Układ: definicja → jak to działa → przykład w naszym projekcie.
- Tabela lub diagram zawsze, gdy porównujemy kilka rzeczy.

## Diagramy

Styl i renderowanie: [`diagrams/README.md`](diagrams/README.md). W Markdown osadzamy `.png` przez `<img>` ze stałą szerokością, a źródło `.mmd` trzymamy obok.

## Pull requesty i commity

- Gałąź na zmianę → PR → przegląd przez co najmniej jedną osobę → merge.
- PR jest mały i dotyczy jednego tematu. W opisie: co się zmieniło i co sprawdzić.
- Commity w stylu Conventional Commits: `docs(project): …`, `docs(learning): …`, `feat: …`, `chore: …`.
- Ustalenia zmieniające kierunek projektu dopisujemy do `docs/decyzje.md`.

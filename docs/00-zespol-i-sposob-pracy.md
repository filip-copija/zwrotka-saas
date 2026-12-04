# 00. Zespół i sposób pracy

**Status:** szkic, do potwierdzenia z zespołem · **Etap:** Pre-Project

## Na czym stoimy

| Etap | Status | Gdzie |
|---|---|---|
| 0. Zespół i sposób pracy | w toku: wybór ról | ten dokument |
| 1. Pomysł i problem | gotowe (szkic) | [`01-pomysl-i-problem.md`](01-pomysl-i-problem.md) |
| 2. Business Case | rozpoczęty: materiały o konkurencji, cenie i zespole czekają na decyzje | [`02-business-case.md`](02-business-case.md) |
| 3. Wymagania i MVP | do zrobienia | [`03-wymagania-i-mvp.md`](03-wymagania-i-mvp.md) |
| 4. DAR + DPR | do zrobienia | [`04-dar-dpr.md`](04-dar-dpr.md) |
| 5. Rejestr ryzyk | do zrobienia | [`05-rejestr-ryzyk.md`](05-rejestr-ryzyk.md) |
| 6. MVP (opcjonalnie) | do zrobienia | — |

## Role do wyboru

Każda osoba wybiera jedną rolę w ankiecie. Role łączą AgilePM (dostarczanie) z PRINCE2 (nadzór i decyzje).

| Rola | AgilePM | PRINCE2 | Czym się zajmuje | To dla Ciebie, jeśli… | Broni na zajęciach |
|---|---|---|---|---|---|
| **Kierownik projektu** | Project Manager | Project Manager | Plan i status projektu, przeglądy na koniec etapów, rejestr ryzyk, kontakt z prowadzącym | lubisz porządek, harmonogramy i pilnowanie terminów albo znasz pracę PM-a w firmie | plan, sposób pracy, ryzyka |
| **Wizjoner biznesowy** | Business Sponsor + Business Visionary | Executive + Senior User | Wizja produktu i decyzje biznesowe: po co budujemy, dla kogo, które opcje i funkcje mają sens. Na przeglądach gra sklep pilotażowy | myślisz jak założyciel firmy, lubisz rozumieć klienta i rynek | Business Case, MVP |
| **Analityk** | Business Analyst | brak odpowiednika; kontrolę (assurance) przejmuje Project Board | Liczby i wymagania: koszty, przychody i okres zwrotu, ocena ryzyk, wymagania dla raportów, mierniki sukcesu | lubisz dane i sprawdzanie, czy coś się spina (Excel, SQL, BI) | liczby w Business Case, ocena ryzyk |
| **Lider techniczny** | Technical Coordinator | Senior Supplier | Wykonalność i koszt budowy, architektura, narzędzia, testy i Definition of Done, repozytorium, szkice dokumentów | programujesz i projektujesz systemy | DAR + DPR |

- **Project Board** to Wizjoner (Executive i Senior User) oraz Lider techniczny (Senior Supplier). Kierownik projektu prowadzi projekt na co dzień.
- Board zatwierdza decyzje, a jego członkowie kontrolują jakość każdy w swoim obszarze. PRINCE2 na to pozwala, bo członkowie Board odpowiadają za assurance swoich obszarów.

## Zadania na etapach

Każda rola poświęca **30–60 minut tygodniowo**. Szkic dokumentu przygotowuje Lider techniczny, a każda rola wnosi swoją część i przegląda całość.

**Kiedy można zacząć:** **(teraz)**: od razu · **(wstępnie)**: od razu, ale zakres może się zmienić po Business Case · **(po BC)**, **(po wymaganiach)**, **(po DAR)**: po zakończeniu tamtego etapu.

W obrębie etapu wszyscy pracują równolegle. Każdy pisze swoją część, nikt nie czeka na innych. Etap kończy wspólny krok (ok. 15 min).

| Etap | Kierownik projektu | Wizjoner biznesowy | Analityk | Lider techniczny | Wspólny krok |
|---|---|---|---|---|---|
| **2. Business Case** | Harmonogram opcji (45 min) **(teraz)** | Wybór wyróżnika i modelu cenowego z wariantów (45 min) **(teraz)** | Arkusz scenariuszy: koszty, przychody, okres zwrotu (60 min) **(teraz)** | Szkic, koszt budowy **(teraz)** | Board zatwierdza opcję |
| **5. Rejestr ryzyk** (równolegle z BC) | Rejestr i procedura (45 min) **(teraz)** | Ryzyka rynkowe i szanse z oceną (30 min) **(teraz)** | Skala oceny, ocena znanych ryzyk (45 min) **(teraz)** | Ryzyka techniczne z oceną **(teraz)** | Przegląd rejestru |
| **3. Wymagania i MVP** | Wymagania z procesu i przepisów, np. 14 dni na reklamację (45 min) **(teraz)** | Wymagania z perspektywy sklepu (60 min) **(wstępnie)** | Wymagania raportu kosztów, mierniki (45 min) **(wstępnie)** | Wymagania niefunkcjonalne **(teraz)**, makiety **(po BC)** | Głosowanie MoSCoW **(po BC)** |
| **4. DAR + DPR** | Organizacja pracy i narzędzia (45 min) **(teraz)** | Kryteria akceptacji (45 min) **(po wymaganiach)** | Definition of Done **(teraz)**, plan testów **(po wymaganiach)** (45 min) | Architektura **(po wymaganiach)** | Akceptacja DoD |
| **6. MVP** (opcjonalnie) | Plan i przegląd timeboxu (30 min) **(po DAR)** | Scenariusz przeglądu jako klient (30 min) **(po DAR)** | Dane testowe (60 min) **(po wymaganiach)** | Budowa **(po DAR)** | Przegląd MVP |

**Kolejność etapów:** 2 i 5 równolegle → 3 → 4 → 6. Zadania oznaczone **(teraz)** można robić z wyprzedzeniem.

## Decyzje

Decyzja zapada jako krótkie „posiedzenie Project Board” w grupie: propozycja, potem akceptacja Wizjonera i Lidera technicznego. Wynik trafia do [`decyzje.md`](decyzje.md) z informacją, kto zaakceptował.

## Do potwierdzenia

- [ ] Każda osoba wybiera rolę w ankiecie
- [ ] Zespół akceptuje zadania
- [ ] U prowadzącego: czy oceniany jest indywidualny wkład

## Źródła

- [Agile Business Consortium, DSDM: Roles and Responsibilities](https://www.agilebusiness.org/page/ProjectFramework_07_RolesResponsibilities)
- [Knowledge Train, PRINCE2 roles and responsibilities](https://www.knowledgetrain.co.uk/project-management/prince2/prince2-roles-responsibilities)

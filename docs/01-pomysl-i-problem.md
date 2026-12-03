# 01. Pomysł i problem

**Status:** szkic · **Etap:** Pre-Project / Feasibility

## Pomysł

**Zwrotka** to SaaS (Software as a Service), który przejmuje obsługę zwrotów i reklamacji w małym lub średnim e-sklepie:

| Dla kogo | Co dostaje |
|---|---|
| Klient końcowy | Portal zwrotu: wybór produktu, powodu, sposobu nadania, podgląd statusu |
| Obsługa sklepu | Panel zgłoszeń: decyzje, statusy, komunikacja z klientem w jednym miejscu |
| Magazyn | Lista oczekiwanych paczek, przyjęcie i ocena stanu towaru |
| Właściciel sklepu | Analityka: ile kosztują zwroty, które produkty wracają i dlaczego |

## Problem

- Zwroty są codziennością e-handlu: **46%** badanych zwróciło w ciągu roku co najmniej jeden produkt kupiony online [1].
- Obsługa jednego zwrotu przy darmowej dostawie może kosztować sklep **ponad 30 zł** [2].
- W małym sklepie proces jest ręczny (mail, arkusz, telefon do magazynu). Jest wolny, podatny na błędy i nie daje danych o przyczynach zwrotów.
- Rośnie presja regulacyjna. Termin wdrożenia dyrektywy UE wymagającej ułatwienia zwrotów w sklepach internetowych minął 19 czerwca 2026 r. [3]. **Do potwierdzenia:** stan wdrożenia w polskim prawie.

## Dlaczego to projekt na 1–2 lata

Pełny produkt wymaga wielu specjalistów, nie tylko programistów:

| Obszar | Kogo potrzeba |
|---|---|
| Procesy i wymagania | analityk biznesowy, ekspert e-commerce |
| Produkt | UX/UI, frontend, backend |
| Integracje | platformy sklepowe, przewoźnicy, płatności |
| Dane | analityk danych / ML (klasyfikacja przyczyn zwrotów) |
| Utrzymanie SaaS | DevOps, bezpieczeństwo |
| Zgodność | prawo konsumenckie, RODO |
| Rynek | sprzedaż i marketing B2B |

## Elevator speech (ok. 45 s)

**Elevator pitch:**

> Wiesz, że prawie co druga osoba kupująca w internecie oddała w ostatnim roku coś, co zamówiła? Dla małego sklepu to dziesiątki maili, telefony do magazynu i arkusz, które ktoś musi przejrzeć. A jeden zwrot potrafi kosztować ponad 30 zł [1][2].
>
> Tworzymy z zespołem coś takiego jak Zwrotka, słyszałeś? Narzędzie, które bierze to na siebie. Klient zgłasza zwrot albo reklamację w prostym portalu, a sklep ogarnia wszystko w jednym panelu, zamiast przepisywać zgłoszenia godzinami.
>
> I najlepsze: co miesiąc sklep dostaje raport, co wraca i dlaczego. Wie więc, co poprawić, żeby zwrotów było mniej.

**Zakończenie:**

a) **Właściciel sklepu:** „Szukamy kilku sklepów na pilotaż. Wpadniesz na 15 minut pokazu?”

b) **Inwestor:** „W Polsce jest blisko 75 tysięcy e-sklepów [4], a my celujemy w te bez własnego działu obsługi. Pokażę Ci liczby przy kawie?”

c) **Prowadzący / grupa:** „To projekt na rok, dwa dla całego zespołu, od UX po analizę danych. Chętnie pokażemy, jak go zaplanowaliśmy.”

## Wstępni interesariusze

| Interesariusz | Interes w projekcie |
|---|---|
| Właściciel e-sklepu (klient SaaS) | Niższy koszt zwrotów, wiedza o produktach |
| Obsługa klienta sklepu | Mniej ręcznej pracy |
| Magazyn sklepu | Przewidywalne przyjęcia zwrotów |
| Klient końcowy | Prosty i szybki zwrot |
| Przewoźnicy | Wolumen przesyłek zwrotnych |
| Platformy sklepowe | Integracja i ekosystem dodatków |
| Zespół projektowy | Dostarczenie produktu, nauka |

## Źródła

1. Gemius, „E-commerce w Polsce 2026”, za: [poradnikprzedsiebiorcy.pl](https://poradnikprzedsiebiorcy.pl/-zwroty-to-stala-czesc-e-commerce-jak-przygotowac-sklep-na-ich-obsluge)
2. Raport Wygodnych Zwrotów i Arvato, za: [geekweek.interia.pl](https://geekweek.interia.pl/technologia/sztuczna-inteligencja/news-polacy-oddaja-wlasnie-prezenty-do-sklepow-tysiace-zwrotow,nId,22504043)
3. [eska.pl, „57% polskich e-sklepów nie zna nowych przepisów UE”](https://www.eska.pl/rozrywka/ciekawostki/57-polskich-e-sklepow-nie-zna-nowych-przepisow-ue-za-chwile-zaczna-obowiazywac-kary-aa-Gef3-25U2-dee5.html)
4. Dun & Bradstreet, za: [PAP MediaRoom, „Analiza rynku e-commerce w Polsce”](https://www.pap.pl/mediaroom/analiza-rynku-e-commerce-w-polsce)

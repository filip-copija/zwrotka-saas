# SaaS i inne modele dostarczania

**Model dostarczania** opisuje, jak klient dostaje oprogramowanie, jak za nie płaci i kto je utrzymuje. To coś innego niż typ produktu.

| Model | Jak działa | Kto utrzymuje | Jak klient płaci | Przykład |
|---|---|---|---|---|
| **SaaS** | Gotowa aplikacja w przeglądarce | dostawca | abonament | Fakturownia, Slack |
| **On-premise / licencja** | Instalacja na serwerach klienta | klient (dostawca wydaje aktualizacje) | licencja + roczna opłata za wsparcie | starsze systemy ERP |
| **Na zamówienie** (custom) | System budowany dla jednego klienta | zależnie od umowy | projekt: godziny lub ryczałt | systemy wewnętrzne firm |
| **PaaS** | Platforma do uruchamiania własnych aplikacji | dostawca platformy, klient swój kod | za zużycie | Azure App Service, Heroku |
| **IaaS** | Wirtualne serwery, sieć, dyski | dostawca sprzęt, klient resztę | za zużycie | Azure VM, AWS EC2 |
| **Self-hosted open source** | Darmowy kod, instalacja u siebie | klient | za darmo lub płatne wsparcie | GitLab CE, Odoo Community |

IaaS → PaaS → SaaS to kolejne warstwy chmury: im wyżej, tym mniej klient robi sam. Produkt SaaS zwykle działa na IaaS lub PaaS innego dostawcy.

## Co SaaS zmienia w dokumentacji projektu

| Dokument | Konsekwencja |
|---|---|
| Business Case | Korzyści jako przychód cykliczny (MRR, churn), w kosztach stałe utrzymanie i wsparcie |
| Wymagania niefunkcjonalne | Multi-tenancy, dostępność (SLA), kopie zapasowe, RODO, bezpieczeństwo logowania |
| Architektura | Jedna wersja dla wszystkich klientów, aktualizowana na bieżąco, co pasuje do pracy w timeboxach |
| Ryzyka | Mniej ryzyk wdrożeniowych u klienta, więcej po stronie dostawcy: awarie, wycieki, vendor lock-in |
| Opcje Business Case | Modele dostarczania dają gotowe warianty do porównania, np. Do Nothing / wdrożenie na zamówienie / SaaS |

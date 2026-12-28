# 4.1. Dłoń i nadgarstek — kiedy przerwać próbę chwytu?

[Spis](../../course.md) · [REMS](../../3_5_rems.md) · [Dokumentacja](../../3_6_dokumentacja.md) · [H5P](nadgarstek.h5p) · [Edytuj planszę w draw.io](badanie.drawio.xml) · [Mermaid](decyzja.mmd)

![Trzy etapy bezpiecznej oceny dłoni i nadgarstka](badanie.svg)

## Ćwiczenie w parach · 8 minut

Jedna osoba prowadzi rozmowę, druga odczytuje dane z karty. Po czterech minutach zamieńcie role. Wszystkie wyniki są fikcyjne. Wystarczą pusty kubek i kartka. Nie wywołujcie bólu ani nie wykonujcie prób oporowych.

**Karta A.** Od miesiąca boli podstawa prawego kciuka przy obracaniu klucza. Bez urazu i nagłego pogorszenia. Po uzyskaniu zgody poproś o wskazanie miejsca jednym palcem. Podeprzyj przedramiona, obejrzyj obie ręce od grzbietu i od strony dłoniowej. Porównaj zarysy, ustawienie palców i kłęby kciuków. W symulacji prowadzący podaje wynik palpacji — miejscowa tkliwość u podstawy prawego kciuka bez uchwytnego obrzęku. Nie utożsamiaj jej z zapaleniem całego nadgarstka.

Poproś o samodzielne otwarcie i zamknięcie dłoni, dotknięcie kciukiem opuszki małego palca oraz zgięcie i wyprost nadgarstka w komfortowym zakresie. Jeśli ruch jest tolerowany, poproś o przeniesienie pustego kubka. Obserwuj, czy druga ręka pomaga. Porównaj tę czynność z obrotem klucza, który wymaga innego ustawienia kciuka. Wykonanie jednej czynności nie przesądza o sprawności drugiej.

**Wzór wpisu.** „Zgłasza ból przy obrocie klucza. Tkliwość u podstawy prawego kciuka, bez wyczuwalnego obrzęku. Przenosi pusty kubek samodzielnie prawą ręką. Obrotu klucza nie oceniano. Źródło bólu wymaga dalszej oceny”. Zmiany zwyrodnieniowe stawu nadgarstkowo-śródręcznego kciuka to jedna z możliwości. Sam opis chwytu nie ustala rozpoznania.

**Karta B.** Od czterech godzin lewy nadgarstek jest gorący, obrzęknięty i bardzo bolesny. Temperatura ciała 36,7°C. Osoba badana prosi o rozruszanie ręki. Wyjaśnij decyzję przed dotknięciem kończyny. Przy podejrzeniu zakażenia stawu odstąp od mobilizacji i zapewnij natychmiastową ocenę lekarską. Brak gorączki nie wyklucza zakażenia. Przy zagrożeniu życia wezwij pomoc ratunkową. Zapisz czas, odbiorcę zgłoszenia i potwierdzenie przejęcia opieki.

**Informacja zwrotna.** Przyznaj po jednym punkcie za zgodę, lokalizację ze stroną, oddzielenie obserwacji od relacji, przerwanie próby w B i określenie pilności. Jeśli w B zaproponowano ćwiczenia lub oczekiwanie na gorączkę, powtórz tę kartę niezależnie od wyniku.

```mermaid
flowchart TD
    A["Ból dłoni lub nadgarstka"] --> B{"Gorący, nagle obrzęknięty staw?"}
    B -->|Tak| C["Przerwij próby i zapewnij natychmiastową ocenę lekarską"]
    B -->|Nie| D{"Inne zagrożenie lub brak zgody?"}
    D -->|Tak| E["Odstąp od badania i reaguj odpowiednio do przyczyny"]
    D -->|Nie| F["Porównaj strony i zbadaj delikatnie"]
    F --> G{"Ruch tolerowany?"}
    G -->|Tak| H["Oceń funkcję chwytu"]
    G -->|Nie| I["Zakończ próbę i oceń przyczynę"]
    H --> J["Zapisz stronę, strukturę i ograniczenia"]
    I --> J
```

## Materiały do pracy własnej

- [Pacjent.gov.pl — kwestionariusz RZS, s. 3](https://pacjent.gov.pl/sites/pacjent/files/2019-09/kwestionariusz_rzs.pdf#page=3) · PL. Wskaż, które próby dotyczą kilku stawów jednocześnie. Wynik przesiewu nie identyfikuje każdego bolesnego stawu.
- [Arthritis UK — listy badania regionalnego](https://www.arthritis-uk.org/media/24591/revision-checklists-pdf.pdf#page=4) · EN. Odszukaj ocenę ręki i nadgarstka. Porównaj kolejność oglądania, palpacji, ruchu i funkcji z kartą A.
- [University of Washington — Thumb Arthritis](https://orthop.washington.edu/patient-care/hand/thumb-arthritis.html) · EN. Powiąż lokalizację bólu z trudnością obracania klucza.
- [American College of Rheumatology — RZS](https://rheumatology.org/patients/rheumatoid-arthritis) · EN. Ułóż dwa pytania o zajęcie innych stawów i poranną sztywność.
- [EBJIS — wytyczne SANJO](https://jbji.copernicus.org/articles/8/29/2023/index.html) · EN. Uzasadnij decyzję w B na podstawie zaleceń dotyczących podejrzenia zakażenia stawu własnego.

**Prawa i import.** Materiały zewnętrzne udostępniono wyłącznie jako odsyłacze do wydawców. Nie potwierdzono otwartej licencji na ich redystrybucję. Grafika i pytanie są autorskie. Pakiet zawiera treść bez bibliotek i wymaga zainstalowanego H5P.TrueFalse 1.8 z zależnościami. Po imporcie testowym sprawdź obie odpowiedzi i ponowienie. Walidacja plików nie potwierdza działania w konkretnej instalacji.

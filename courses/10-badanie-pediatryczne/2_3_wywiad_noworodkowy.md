# 2.3. Wywiad noworodkowy

[Spis treści](course.md) · [Interaktywne H5P](h5p/02_03_cztery_pola_wywiadu_noworodkowego.h5p)

> Projekt materiału do niezależnego przeglądu pediatrycznego i neonatologicznego. Uczymy się dokumentować fikcyjne informacje oraz przekazywać je uprawnionemu zespołowi. Nie badamy dzieci, nie podejmujemy decyzji o karmieniu ani leczeniu i nie wyznaczamy indywidualnych progów klinicznych. Docelowo 2500–3500 słów, przynajmniej połowa praktyki.

## 2.3.1. Podstawy i swoistość okresu noworodkowego

Wywiad dotyczący noworodka różni się od bezpośredniego wywiadu z pacjentem dorosłym. Źródłem informacji jest najczęściej opiekun oraz dokumentacja opieki okołoporodowej. Relacja opiekuna o zmianie zachowania ma własną wartość, niezależną od posiadania wydruku badania. Trzeba odróżnić informację uzyskaną z relacji od informacji odczytanej z dokumentu, nie uznając różnic za oznakę niewiarygodności rodziny.

WHO [1] opisuje pozytywne doświadczenie opieki po porodzie jako wynik obejmujący spójne informacje, wsparcie i poszanowanie potrzeb dziecka oraz rodziny. Termin kontaktu, jego wykonanie i udokumentowany rezultat stanowią różne informacje. NICE NG194 [2] wskazuje, że zmiana zachowania, trudności związane z karmieniem i zmiana reaktywności niemowlęcia wymagają uwagi, a pojedynczy objaw lub jego brak ma ograniczoną wartość dla wykluczenia poważnej choroby. W rzeczywistej sytuacji ciężkich trudności oddechowych lub braku reakcji należy niezwłocznie wezwać 112/999. Nie czekamy wtedy na uzupełnienie formularza.

| Pole | Modelowy zapis | Ograniczenie |
|---|---|---|
| Źródło | Relacja opiekuna, dokument wypisu | Nie przypisuj dokumentowi treści relacji |
| Czas | Data zdarzenia, data wpisu | Nie utożsamiaj obu dat |
| Zmiana | Opiekun zgłasza inną niż zwykle reakcję | Nie wyprowadzaj przyczyny |
| Kontakt | Informacja o właściwej osobie lub usłudze | Nie zastępuje konsultacji |
| Nieustalone | Brak wyniku lub dokumentu | Nie oznaczaj jako wynik ujemny |

## 2.3.2. Pracownia informacji po wypisie

Uczestnik otrzymuje całkowicie fikcyjny dokument wypisu oraz zapis relacji opiekuna. Dokument ma datę wcześniejszą niż relacja. Dwa pola dotyczą tej samej właściwości, ale pozostałe nie są porównywalne. Zadaniem jest zbudowanie przejrzystej metryki bez tworzenia pozornego rozpoznania. Jeśli dokument informuje o planowanym badaniu, nie oznaczaj go jako wykonanego. Z kolei zakończenie badania nie potwierdza jeszcze, że wynik został przyjęty przez właściwy zespół albo zrozumiany przez rodzinę.

```mermaid
flowchart TD
 A[Relacja opiekuna] --> C[Źródło i czas]
 B[Fikcyjny dokument] --> C
 C --> D{Czy dostępne są porównywalne informacje?}
 D -->|Nie| E[Zachowaj oddzielne wpisy]
 D -->|Tak| F[Porównaj zakres bez rozpoznawania]
 E --> G[Przekazanie do właściwego zespołu]
 F --> G
```

Opis tekstowy: zachowaj oddzielnie relację i dokument, ustal zakres obu źródeł, opisz braki i przekaż informację właściwemu zespołowi. Model nie jest algorytmem decyzji klinicznych. Jeżeli występuje realne bezpośrednie zagrożenie zdrowia lub życia, właściwa pomoc ma pierwszeństwo.

## 2.3.3. Pracownia kart i samoocena

| Karta | Fikcyjna sytuacja | Odpowiedź wzorcowa |
|---|---|---|
| WN1 | Stara karta wypisu zawiera odmienny opis niż aktualna relacja. | Zapisz daty i oba źródła. |
| WN2 | Zaplanowane badanie przesiewowe nazwano wykonanym. | Rozróżnij plan, realizację i wynik. |
| WN3 | Brak wpisu o niepokojącej zmianie opisano jako jej brak. | Oznacz nieustalone pole. |
| WN4 | Trudność w zrozumieniu informacji przypisano złej woli opiekuna. | Zapewnij dostępne objaśnienie i właściwe wsparcie. |
| WN5 | Z samej relacji ustalono konkretną przyczynę objawu. | Nie dokonuj rozpoznania bez odpowiedniej oceny. |
| WN6 | Noworodek z ciężkimi trudnościami oddechowymi ma czekać na wypełnienie karty. | W sytuacji faktycznej natychmiast wezwać 112/999. |

### Stacja dokumentacji i rachunku

W 16 modelowych kartach 12 zawiera udokumentowany termin, dziewięć ma potwierdzenie wykonania, osiem oba. Oba: 50%; tylko termin: cztery; tylko wykonanie: jedna; żadne: trzy. To miara kompletności rejestracji, nie zdrowia dziecka. Wskaż, której informacji brakuje, oraz jak oznaczyć status bez domysłu.

### Stacja komunikacji dostępnej

Przygotuj trzyzdaniową neutralną notatkę o fikcyjnej karcie: co zostało zgłoszone, które źródło dokumentuje inną informację i czego nie ustalono. Następnie zredaguj krótkie objaśnienie dla opiekuna z informacją, gdzie można uzyskać profesjonalną pomoc. Nie wymagamy osobistych opowieści, dokumentów dzieci ani ujawniania informacji medycznych. Kryteria oceny: źródło, czas, neutralny język, niewiadome oraz granica kompetencji. Po 0–2 punkty za każde pole, bez błędu krytycznego polegającego na opóźnianiu pomocy.

## Interaktywne H5P

Cztery klikalne pola, wybierane etapy infografiki, autorski GIF 4 klatki/3,2 s bez zapętlenia, trzy zadania z wyjaśnieniami. Alternatywa tekstowa: tabela pól i karty WN1–WN6. Pakiet content-only wymaga bibliotek z manifestu; próba importu, renderowania oraz dostępności w Moodle pozostaje otwarta.

## Źródła

1. WHO. [Recommendations on maternal and newborn care for a positive postnatal experience](https://www.who.int/publications/i/item/9789240045989). Genewa, 2022.
2. NICE. [Postnatal care, NG194, 1.4.7–1.4.9](https://www.nice.org.uk/guidance/ng194/resources/postnatal-care-pdf-66142082148037#page=25).

Źródła EN odczytano 30.12.2026. Parafrazy, diagram i ćwiczenia autorskie; niezależna recenzja kliniczna i próba importu pozostają otwarte.

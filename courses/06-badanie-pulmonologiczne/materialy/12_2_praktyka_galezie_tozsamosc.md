# 12.2 — Ćwiczenie formujące: mapa kategorii, wielorodzicowość i jeden obiekt

**Moduł 12, temat 12.2: klasyfikacje i skale kliniczne.** Materiał samodzielny, nieoceniany, do pracy na papierze. Czas orientacyjny 60–80 minut. Wszystkie identyfikatory oznaczają fikcyjne karty z katalogu pomocy dydaktycznych, nie osoby, rozpoznania, wyniki ani kody medyczne. Nie posługujemy się rzeczywistymi danymi. Nie jest to instrukcja kodowania klinicznego i nie służy do decyzji medycznych. Przed zastosowaniem na zajęciach materiał wymaga recenzji dydaktycznej.

## 🎯 Co właściwie znaczy policzyć elementy klasyfikacji?

Gdy katalog pomocy edukacyjnych przedstawia jeden rodzaj karty pod dwiema gałęziami, łatwo pomylić liczbę wyświetlonych pozycji z liczbą różnych rzeczy. To istotny problem przy czytaniu każdej rozbudowanej klasyfikacji. W programie kursu temat 12.2 obejmuje klasyfikacje oraz standaryzację. Tutaj cel jest wąski: utrzymać tożsamość obiektu podczas przejścia od sieci pojęć do jednego widoku, odróżnić krawędź bezpośrednią od ścieżki pośredniej i obliczyć sumę unikalnych kart po rozwinięciu gałęzi. Nie analizujemy skal, zmiany kategorii w czasie ani interpretacji wyniku medycznego.

W3C opisuje w dokumentacji SKOS hierarchię pojęć, odróżniając bezpośrednią relację szersze/węższe od domknięcia przechodniego. Dokumentacja WHO ICD-11 również odróżnia zasób pojęciowy Foundation, który może zawierać wiele relacji nadrzędnych, od linearizacji o jednej wybranej relacji nadrzędnej dla każdego elementu w danym widoku. Nasz papierowy przykład nie implementuje żadnego z tych standardów. Pokazuje tylko problem logiczny wspólny dla różnych systemów porządkujących pojęcia. Nie przypisujemy kartom rzeczywistych kodów ICD, nie interpretujemy rozpoznań i nie wybieramy klasyfikacji dla rzeczywistej dokumentacji.

Wprowadźmy cztery elementy czytania schematu:

| Symbol | Pole uwagi | Przykład |
|---|---|---|
| I | identyfikator karty | karta K3 zawsze oznacza ten sam element |
| R | relacja bezpośrednia | K3 ma kategorię rodzica B |
| S | ścieżka pośrednia | K3 przez B trafia też pod Q |
| L | linearyzacja w modelu | dla K3 wybrano jeden opisany rodzic A |

Dwie kopie tabliczki nie stają się przez to dwiema kartami. I odwrotnie: dwa niezależne przedmioty o tym samym tytule nie stają się jednym. Tożsamość musi być jawna. W zbiorze kart fizycznych można napisać identyfikator na odwrocie, w modelu tekstowym wystarcza jawna kolumna. Zmienna liczba krawędzi nie dowodzi zmiany liczby obiektów.

Przyjęte tu krawędzie prowadzą od kategorii szerszej do węższej. Symbole Q, A, B i C oznaczają pojemniki pojęciowe, nie obiekty przeznaczone do liczenia w sumie kart. K1–K6 to obiekty najniższego poziomu. W tabeli przynależność do kilku kategorii jest dozwolona. Gdy chcemy utworzyć jeden widok rozłączny, potrzebna jest odrębna reguła, która wybiera jednego rodzica bez usuwania innych relacji z naszego katalogu źródłowego.

![Cztery pola I, R, S, L: tożsamość, relacja, ścieżka, wybrany widok](../assets/12_2_praktyka_mapa_galezi.svg)

[Interaktywny model H5P: cztery pola](../h5p/12_2_praktyka_mapa_galezi.h5p) — cztery hotspoty, cztery fazy do samodzielnej nawigacji, krótka jednokrotna animacja autorska i trzy pytania z feedbackiem. Dostępny również bez animacji: przeczytaj tabelę I/R/S/L, wykonaj model z kartami i porównaj z kluczem. Pakiet zapisano do repozytorium i sprawdzono statycznie; import i działanie odtwarzacza Moodle nie zostały potwierdzone.

## ✍️ Przykład rozwiązany, krok po kroku

Prowadzący fikcyjną bibliotekę udostępnia trzy teczki: A (schematy), B (teksty), C (ćwiczenia). K1–K6 są sześcioma materiałami, niezależnie od tego, gdzie pojawia się ich odsyłacz. Teczka Q obejmuje wszystkie trzy. Należy odpowiedzieć na pytanie o liczbę różnych materiałów, które znajdziemy w A lub B.

| Karta | Bezpośrednie przypisanie |
|---|---|
| K1 | A |
| K2 | A |
| K3 | A, B |
| K4 | B |
| K5 | B, C |
| K6 | C |

Najpierw wypisujemy zawartość A: K1,K2,K3, czyli trzy. B: K3,K4,K5, też trzy. Przecięcie obejmuje tylko K3. Suma liczebności wynosi 6 wpisów, ale unia 3+3−1=5 materiałów. Brakuje K6, który jest tylko w C. Gdy uwzględnimy również C, liczba wpisów wyniesie 8, lecz unia 6. Są to różne wielkości: osiem miejsc w strukturze i sześć tożsamości.

Następnie spróbujmy sprawdzić, czy Q jest bezpośrednim rodzicem K3. W modelu nie wpisaliśmy takiej krawędzi. Q jest jego przodkiem przez A i przez B. Można narysować dwie ścieżki o dwóch krawędziach każda, ale nie można z tego wyprowadzić dwóch różnych kart ani automatycznie dopisać krawędzi bezpośredniej. Jeżeli pytanie dotyczy wszystkich potomków Q, K3 liczymy raz. Jeśli dotyczy najbliższych dzieci Q, wymieniamy A,B,C. Pytanie o poziom stanowi część definicji obliczenia.

```mermaid
flowchart TD
 Q[Q — katalog] --> A[A]
 Q --> B[B]
 Q --> C[C]
 A --> K1[K1]
 A --> K2[K2]
 A --> K3[K3]
 B --> K3
 B --> K4[K4]
 B --> K5[K5]
 C --> K5
 C --> K6[K6]
```

Alternatywa tekstowa: Q ma dzieci A, B i C; A obejmuje K1,K2,K3; B obejmuje K3,K4,K5; C obejmuje K5,K6. Dwa rozgałęzienia prowadzą do kart K3 i K5. W diagramie każdy unikalny identyfikator reprezentuje jeden węzeł. Kolor nie jest potrzebny do odczytu żadnej relacji.

W odrębnym widoku L wybieramy K3 pod A, K5 pod C, a pozostałe bez zmian. A zawiera wtedy trzy karty, B jedną (K4), C dwie. Liczba wyświetlonych przydziałów to teraz 6. Mimo że B ma mniej materiałów w L, źródłowy katalog nie stracił K3 i K5. Zmieniło się przeznaczenie widoku, a nie liczba materiałów. Zapis obok wykresu powinien o tym informować. Nie można odwrócić widoku L, aby bez dodatkowych informacji odtworzyć wszystkie pierwotne przypisania.

## 🧩 Stanowiska papierowe

### 1. Rozpoznaj kartę, a nie sam podpis

Katalog wystawy ma siedem wierszy. Każdy wiersz wskazuje miejsce odsyłacza.

| Wiersz | ID | tytuł | dział |
|---|---|---|---|
| 1 | K11 | Kształty | A |
| 2 | K12 | Kształty | A |
| 3 | K11 | Kształty | B |
| 4 | K13 | Mapy | B |
| 5 | K14 | Strzałki | B |
| 6 | K14 | Strzałki | C |
| 7 | K15 | Mapy | C |

Wypisz różne identyfikatory, policz wiersze oraz różne tytuły. Ile odsyłaczy prowadzi do K11? Ile różnych kart nosi tytuł Mapy? Zaznacz różnicę między grupowaniem według słowa a grupowaniem według tożsamości. Opisz jeden błąd powstałyby po automatycznym zastąpieniu wszystkich identyfikatorów tytułami. Przygotuj krótką etykietę podsumowania wystawy, która zawiera trzy policzone wielkości i nie używa ogólnego słowa „liczba” bez określenia jednostki.

Dodatkowe utrudnienie: ósmy wiersz nie ma identyfikatora, ale nosi tytuł Strzałki. Czy wolno automatycznie przyłączyć go do K14? Zapisz dwa możliwe wyjaśnienia i granicę liczby tożsamości, jeśli nie wiemy, czy to nowa karta. Nie nadawaj nowego identyfikatora na podstawie domysłu.

### 2. Odróżnij krawędź od ścieżki

Oto skierowane relacje w nowej fikcyjnej tablicy: Q→A, Q→B, A→M, M→K21, B→K21, B→K22. Narysuj sześć relacji na papierze. Jakie są bezpośrednie dzieci Q, A, M i B? Wypisz wszystkie ścieżki od Q do K21 wraz z długością. Czy A jest bezpośrednim rodzicem K21? Czy B jest bezpośrednim rodzicem? Ile razy K21 powinien pojawić się w liście unikalnych potomków Q, jeżeli interesują Cię wyłącznie karty? Napisz różne odpowiedzi dla pytania o bezpośrednie dzieci i o potomków.

Kolega dodaje relację K21→Q. Co stanie się z możliwością wędrowania po schemacie? Zidentyfikuj zamkniętą drogę. W tej konkretnej planszy ustaliliśmy, że hierarchia ma być acykliczna, więc zgłoś sprzeczność modelu i nie wybieraj arbitralnie relacji do usunięcia. To umowa dydaktyczna tej planszy, a nie ogólna instrukcja walidacji wszystkich słowników.

### 3. Zlicz unie trzech gałęzi

| Dział | identyfikatory w katalogu |
|---|---|
| A | K31, K32, K33, K34 |
| B | K32, K34, K35 |
| C | K34, K36, K37 |

Wypełnij cztery rubryki: wpisy A+B+C, różne karty, przecięcie A i B, przecięcie wszystkich trzech. Wypisz też oddzielnie pary A/C i B/C. Sprawdź rachunek na zasadzie włączeń i wyłączeń: dodanie liczebności trzech zbiorów, odjęcie trzech przecięć parami, ponowne dodanie części wspólnej wszystkich. Dlaczego K34 wymaga ponownego dodania? Wykonaj drugie rozwiązanie poprzez skreślenie powtórzeń ID, nie poprzez wymazywanie odsyłaczy z katalogu.

Napisz zdanie dla osoby widzącej tylko tabelę sumaryczną: „Na tablicy było ... wpisów odpowiadających ... różnym kartom”. Zaznacz, że pytanie o liczbę wpisów jest prawidłowe, jeśli celem jest ocena objętości druku. Pytanie o różne karty jest natomiast prawidłowe, jeśli chcemy ustalić zakres zestawu.

### 4. Ten sam katalog, dwa widoki rozłączne

Skorzystaj z kart K31–K37 ze stanowiska 3. Widok L1 wybiera dla K32 kategorię A, a dla K34 kategorię C. Widok L2 wybiera dla obu kategorię B. Przy wszystkich pozostałych pozycjach istnieje jedno przypisanie. Zbuduj dwie tabele z trzema wierszami A/B/C, w każdym wypisz odpowiadające ID i sumę. Zaznacz karty, które zmieniły wybrany rodzic. Porównaj ich liczebności łączne. Czy w L2 pojawiła się dodatkowa karta w katalogu? Czy spadek liczby w A dowodzi usunięcia materiału? Zaproponuj dwie inne reguły wyboru, które zagwarantują jedno miejsce dla każdej karty, lecz nie będą ukrywały źródłowych relacji.

Nie musisz rozstrzygać, który widok jest lepszy. Wybór zależy od celu. Możesz wymyślić zastosowania: rozłączne rozmieszczenie fizycznych egzemplarzy oraz wyszukiwarka wielokryterialna, która pozwala znaleźć ten sam materiał z wielu miejsc. Wyjaśnij różnicę odbiorcy, który chciałby po prostu połączyć liczebności z obu widoków.

### 5. Audyt komunikatu i niewiedzy

Otrzymujesz podsumowanie: „Dział A: 4, dział B: 3, dział C: 3, razem 10 materiałów”. Załącznik źródłowy to tabela ze stanowiska 3, ale wydrukowano tylko dziewięć wierszy. Brakuje ostatniego wiersza C dotyczącego K37. Na drugim arkuszu jest nowa kreska obok K34, bez identyfikatora ani wyjaśnienia. Raport ma zostać poprawiony na potrzeby neutralnego ćwiczenia szkolnego.

Przygotuj trzy osobne zestawienia: pełne znane źródło z zadania 3, niepełny wydruk i dodatkowa nieustalona kreska. Policz odsyłacze oraz unikalne ID w wydruku. Czy kreska jednoznacznie oznacza nowy materiał? Wypisz co wiemy z pełnej tabeli, a co z wydruku bez dostępu do niej. Napisz poprawiony komunikat o zakresie, źródle i jednostce. Następnie zaproponuj pytanie do fikcyjnego autora arkusza, które wyjaśni znaczenie kreski bez sugerowania odpowiedzi.

Na koniec wykonaj kontrolę transferu: sporządź własny mały katalog czterech przedmiotów, w którym dwie pozycje mają po dwóch rodziców. Wypisz sześć krawędzi rodzic→przedmiot, wyznacz dwie możliwe linearizacje i oblicz unikalne przedmioty. Najważniejsza jest spójność identyfikatorów, nie atrakcyjność rysunku.

## 🔗 Źródła i materiały multimedialne

- [WHO — ICD-11 Browser User Guide: Architecture](https://icd.who.int/dev11/Help/Get/architecture/en), EN, dokumentacja pojęć, rozróżnienie Foundation i linearizacji; widok rozwojowy, nie zastępuje obowiązującego wydania ani zaleceń lokalnych.
- [W3C — SKOS Primer](https://www.w3.org/TR/skos-primer/), EN, 18.08.2009, rozdział 4.5: rozróżnienie bezpośrednich relacji od ścieżek pośrednich. Rysunki tutaj są samodzielne, nie kopiują schematów źródłowych.
- [WHO — Release of International Classification of Diseases. ICD-11](https://www.youtube.com/watch?v=-iNwUnGD7sY), 2018, EN, kontekst ogólnego celu klasyfikacji.
- [PAHO TV — Introduction to ICD-11](https://www.youtube.com/watch?v=3TuwNGKGdgA), 21.05.2025, EN.
- [PAHO TV — Introducción a la CIE-11](https://www.youtube.com/watch?v=hv87eDhA6CY), 21.05.2025, ES, językowy wariant materiału wprowadzającego; nie traktuj obu wersji PAHO jako dwóch niezależnych źródeł dowodu.

Metadane odnośników sprawdzono 26.12.2026; nie potwierdzono odtworzenia, kompletności napisów ani licencji do ponownego wykorzystania nagrań. Podano tylko linki. Nie pobieraj ani nie kopiuj filmów do pakietu. Z materiałów korzystaj jako kontekstu klasyfikacji, nie jako instrukcji decyzji medycznych. Jeśli film niedostępny, pogłęb rozumienie na podstawie dwóch dokumentacji i tekstowego modelu.

Przejdź do [osobnego klucza](12_2_praktyka_galezie_tozsamosc_klucz.md) i [samotestu z feedbackiem](12_2_praktyka_galezie_tozsamosc_samotest.md) dopiero po wykonaniu własnych obliczeń. Nie ma ocen, punktów ani progu zaliczenia.

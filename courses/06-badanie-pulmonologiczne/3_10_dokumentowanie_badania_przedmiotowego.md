# 3.10. Dokumentowanie badania przedmiotowego

**Status:** szkic do niezależnego przeglądu klinicznego i pilotażu w Moodle. Ćwiczenie polega na redagowaniu fikcyjnych notatek. Nie uczy stawiania rozpoznań, samodzielnej kwalifikacji ani zastępowania lokalnych zasad dokumentowania.

## 1. Cel: inna osoba ma wiedzieć, co zrobiono i co stwierdzono

Po ćwiczeniu uczestnik potrafi:
1. rozróżnić własną obserwację, relację osoby badanej i informację z wcześniejszego zapisu;
2. opisać metodę, obszar i stronę bez dopisywania wyniku niezbadanemu obszarowi;
3. wskazać warunki i ograniczenia istotne dla porównania kolejnych zapisów;
4. osobno ująć spostrzeżenie i wniosek wymagający dalszej oceny.

Podręcznik *Clinical Methods* odróżnia oglądanie, badanie palpacyjne, opukiwanie i osłuchiwanie klatki piersiowej [1]. W tym warsztacie każdą obserwację przypisuj do tej czynności, której naprawdę dotyczy. Ogólny opis czynności nie jest aktualną wytyczną kliniczną. Brytyjska norma zawodowa GMC podkreśla czytelność, dokładność i bliskość zapisu względem zdarzenia; jako elementy zwykle istotne wskazuje m.in. odpowiednie ustalenia kliniczne, autora oraz czas utworzenia [2]. Przywołano ją jako punkt odniesienia do nauki, nie jako polski akt prawny ani instrukcję dla wszystkich zawodów.

## 2. Znaczenie krótkich sformułowań

| Zapis | Co wolno z niego wnioskować | Czego nie dopisywać |
| --- | --- | --- |
| „W prawym dolnym polu tylnym zapisano określoną cechę osłuchową” | Opis dotyczy danej strony, obszaru i metody. | Że ustalono przyczynę albo że lewa strona była prawidłowa. |
| „Tylne pola niebadane; osoba nie mogła przyjąć pozycji” | Ocenę w tym obszarze ograniczały warunki badania. | „Obustronnie bez zmian”. |
| „Osoba zgłasza gorszą tolerancję wysiłku” | To relacja osoby badanej, z jej zakresu doświadczenia. | Że samodzielnie zmierzono tolerancję wysiłku. |
| „Poprzednia notatka nie określa strony; dziś cechę opisano po prawej” | Dzisiejszy zapis jest umiejscowiony. | Że wynik po prawej stronie jest nowy lub że różnica została potwierdzona. |

~~~mermaid
flowchart TD
    A["Ustal źródło i czas informacji"] --> B["Zapisz metodę, stronę i obszar"]
    B --> C{"Czy ocena objęła deklarowany zakres?"}
    C -->|Tak| D["Zapisz wyłącznie zaobserwowany wynik"]
    C -->|Nie| E["Nazwij obszar pominięty i znane ograniczenie"]
    D --> F["Oddziel obserwację od interpretacji"]
    E --> F
~~~

**Wariant tekstowy:** ustal źródło i czas. Następnie zapisz metodę oraz umiejscowienie. Opisz to, co stwierdzono; wskaż odrębnie, czego nie oceniono lub czego nie da się rozstrzygnąć.

## 3. Warsztat: popraw cztery fikcyjne notatki

| Karta | Materiał do odczytu | Co trzeba poprawić |
| --- | --- | --- |
| D1 | Osłuchiwanie objęło przednie pola. W szkicu wpisano „całość klatki bez odchyleń”. | Ogranicz zapis do zbadanych pól. Nie dopisuj wyniku dla pól tylnych. |
| D2 | W opukiwaniu po prawej opisano cechę, ale w przekazaniu wpisano ją jako wynik osłuchiwania. | Przywróć właściwą metodę i umiejscowienie; nie zmieniaj obserwacji w rozpoznanie. |
| D3 | Osoba zgłasza zmianę, a autor notatki nie wykonał pomiaru. | Wskaż relację osoby oraz brak pomiaru; nie wpisuj zera ani normy. |
| D4 | Poprzedni i bieżący zapis dotyczą różnych pozycji, a wcześniejszy nie podaje obszaru. | Opisz warunki i ograniczoną porównywalność; nie nazywaj tego poprawą ani pogorszeniem bez dalszych danych. |

Pracuj na [karcie zapisu badania (CSV)](materialy/3_10_karta_zapisu_badania.csv) albo na papierze. Ułóż zwięzłe zdanie o tym, co wiadomo, i drugie o ograniczeniu. Partner wskazuje, czy z notatki można odtworzyć źródło, miejsce i warunki obserwacji. Uczestnicy nie wprowadzają prawdziwych danych osobowych. [Trzy pytania GIFT](question-bank/3_10.gift) służą do samokontroli.

## 4. Bibliografia i dostępność

Nie dodano nagrania: przykłady, karta CSV i tekstowy opis diagramu pozwalają wykonać zadanie bez odtwarzacza.

1. Tuteur PG. [Chest Examination](https://www.ncbi.nlm.nih.gov/sites/books/NBK368/?report=reader). W: Walker HK, Hall WD, Hurst JW, red. *Clinical Methods: The History, Physical, and Laboratory Examinations*. Wyd. 3. Boston: Butterworths; 1990. Rozdz. 46. Źródło podręcznikowe, EN; odczyt 5 gru 2026.
2. General Medical Council. [Good medical practice. Domain 3: Colleagues, culture and safety](https://www.gmc-uk.org/professional-standards/the-professional-standards/good-medical-practice/domain-3-colleagues-culture-and-safety). Pkt 69–70, prowadzenie zapisów. Brytyjski standard zawodowy, EN; odczyt 5 gru 2026.

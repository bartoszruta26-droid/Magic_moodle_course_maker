# Zadanie Moodle · RER w dwóch oknach: średnia a iloraz sum

**Powiązanie:** rozdział [4.7. Próby wysiłkowe i testy funkcjonalne](../course.md#47-próby-wysiłkowe-i-testy-funkcjonalne). **Cel:** obliczyć iloraz wymiany oddechowej w zgodnych czasowo oknach i rozróżnić dwa sposoby podsumowania liczb. **Forma:** odpowiedź otwarta, 8 pkt.

## Pojęcie i przykład

RER to iloraz szybkości wydalania CO₂ i pobierania O₂, zapisanych w tych samych jednostkach dla tego samego odcinka. W papierowym modelu używamy minutowych okien i stałych szybkości w każdym oknie, więc w ciągu minuty liczba litrów jest liczbowo równa wartości w litrach na minutę. Można pytać o średnią **dwóch ilorazów** lub o **iloraz łącznych ilości** gazów. To nie są te same pytania.

Przykład: w pierwszym oknie papierowy zapis (CO₂, O₂) to **(0,8; 1,0) l**, w drugim **(2,4; 2,0) l**. Otrzymujemy RER **0,8** i **1,2**. Średnia dwóch wpisów to **1,00**; iloraz sum to **3,2 ÷ 3,0 ≈ 1,07**. Drugi sposób nadaje większą wagę oknu z większą ilością pobranego O₂.

## Zadanie dla uczestnika

| Fikcyjne okno (każde po 1 min) | CO₂ wydalony, l | O₂ pobrany, l |
|---|---:|---:|
| A | 0,9 | 1,0 |
| B | 3,3 | 3,0 |
| C | 1,2 | brak wpisu |

1. Oblicz RER w A i B i wskaż licznik oraz mianownik.
2. Dla A i B oblicz średnią dwóch ilorazów oraz iloraz sum.
3. Wyjaśnij różnicę między wynikami. Czy wolno doliczyć 1,2 l z okna C wyłącznie do licznika i opisać nowy wynik jako RER dla A–C? Uzasadnij.

## Klucz i uzasadnienie

1. **A: 0,9 ÷ 1,0 = 0,9; B: 3,3 ÷ 3,0 = 1,1.** CO₂ jest w liczniku, O₂ w mianowniku.
2. Średnia **(0,9 + 1,1) ÷ 2 = 1,00**. Iloraz sum **(0,9 + 3,3) ÷ (1,0 + 3,0) = 4,2 ÷ 4,0 = 1,05**.
3. Średnia liczy oba okna po równo. W ilorazie sum większy udział ma okno B, w którym zanotowano 3 z 4 litrów O₂. Nie dodajemy C do samego licznika: gazy obejmowałyby różne odcinki czasu. Brak wpisu to nie zero. Wynik **1,05** opisuje tylko A i B.

## Kryteria oceny

- **2 pkt:** poprawny iloraz dla A i B (po 1 pkt).
- **2 pkt:** poprawna średnia i iloraz sum (po 1 pkt).
- **2 pkt:** wskazanie równej wagi w średniej (1) i większego udziału B w ilorazie sum (1).
- **2 pkt:** odrzucenie doliczenia C tylko do licznika (1) i uzasadnienie zgodnością okien lub brakiem odczytu O₂ (1).

**Źródło pojęcia i kontekstu faz próby:** [ERS, stanowisko o standaryzacji badania wysiłkowego CPET](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488712/). Dane i sposób ich agregacji są papierowym ćwiczeniem, nie zaleceniem raportowania ani oceną wysiłku osoby badanej.

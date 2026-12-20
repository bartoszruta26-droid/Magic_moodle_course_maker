# 3.2. Odczyt na ekranie a uśrednianie w czasie

**Cel:** obliczysz średnią z różnej liczby kolejnych próbek i wyjaśnisz, dlaczego jeden krótki spadek może być mniej widoczny na wyświetlaczu niż w danych wejściowych.

## Teoria

Urządzenie może pokazywać nie ostatnią próbkę, lecz wartość obliczoną z kilku poprzednich. W ćwiczeniu użyjemy **średniej kroczącej**: przy każdej nowej próbce liczymy średnią z ostatnich N dostępnych próbek; okno przesuwa się o jedną próbkę. Dłuższe okno może osłabić widoczność krótkiego skoku i sprawić, że jego wpływ pozostanie po powrocie sygnału do poprzedniego poziomu. Badania pulsoksymetrów pokazują, że czas uśredniania może wpływać na opis krótkich spadków. Rzeczywiste urządzenia nie muszą stosować prostej średniej z tego ćwiczenia.

## Przykład rozwiązany

Fikcyjny przebieg ma pięć równomiernie rozmieszczonych próbek: **96, 96, 96, 84, 96**. To jednostki umowne, nie progi kliniczne. Tuż po czwartej próbce średnia z dwóch ostatnich wynosi **(96 + 84) ÷ 2 = 90**, a z czterech ostatnich **(96 + 96 + 96 + 84) ÷ 4 = 93**. Najnowsza próbka w obu przypadkach to 84. Po piątej próbce średnie nadal wynoszą 90 i 93, ponieważ spadek pozostaje w obu przesuniętych oknach.

## Ćwiczenie samodzielne

Nowy fikcyjny przebieg to **100, 100, 100, 80, 100, 100, 100, 100**. Oblicz średnie dla okien z dwóch i czterech próbek po próbkach nr **4, 6 i 8**. Wskaż, które okno przestaje zawierać 80 wcześniej. Czy różnica wskazań po czwartej próbce oznacza, że oba odbiorniki dostały inne dane?

## Odpowiedź i uzasadnienie

| Po próbce | Średnia z 2 | Średnia z 4 |
| --- | ---: | ---: |
| 4 | 90 | 95 |
| 6 | 100 | 95 |
| 8 | 100 | 100 |

Po szóstej próbce okno dwupróbkowe zawiera już wyłącznie próbki 5 i 6. Okno czteropróbkowe nadal obejmuje próbkę 4. Po ósmej żadne okno nie zawiera 80. Różne wskazania wynikają z różnej liczby próbek w rachunku, mimo identycznego wejścia.

Do porównania rzeczywistych zapisów trzeba ustalić m.in. sposób uśredniania, jakość sygnału i warunki pomiaru. Przykład nie służy do ustawiania urządzeń ani interpretowania wyniku konkretnej osoby.

- [Program kursu: moduł 3.2](../course.md)
- [Vagedes, Poets i Dietz: badanie wpływu czasu uśredniania na opis spadków](https://pubmed.ncbi.nlm.nih.gov/22960097/)

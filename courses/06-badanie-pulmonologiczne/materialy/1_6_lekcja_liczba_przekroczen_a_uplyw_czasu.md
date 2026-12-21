# 1.6. Liczba przekroczeń progu a upływ czasu

**Cel:** w fikcyjnym przebiegu o nierównych odstępach odróżnić liczbę wysokich odczytów od czasu rozpiętego między nimi.

## Teoria

Trzy kolejne odczyty ponad progiem mogą rozciągać się na ułamek sekundy albo na kilka sekund. Aby zmierzyć rozpiętość zarejestrowanych odczytów, odejmujemy znacznik czasu pierwszego od znacznika ostatniego. Nawet przy równych odstępach trzy próbki rozpinają **dwa**, nie trzy odstępy. Przy nierównym próbkowaniu nie mnożymy ich liczby przez założony stały krok.

W tym papierowym ćwiczeniu oznaczamy ciąg wtedy, gdy od pierwszej do bieżącej wysokiej próbki minęła co najmniej 1 s, a żadna przerwa między kolejnymi odczytami w tym ciągu nie przekracza 0,5 s. Wysoka próbka to odczyt powyżej umownego progu 10. Po niskim odczycie lub po zbyt długiej przerwie liczymy od nowa. To jawna reguła dla **zarejestrowanych próbek**, nie dowód ciągłego przekroczenia między nimi.

## Rozwiązany przykład

| Przebieg | Czasy wysokich próbek | Rozpiętość | Oznaczenie |
|---|---|---:|---|
| A | 0,0; 0,2; 0,4 s | 0,4 s | nie |
| B | 0,0; 0,5; 1,0 s | 1,0 s | tak, w 1,0 s |

Oba przebiegi mają po trzy próbki, ale tylko B spełnia warunek czasu i maksymalnej przerwy. W B przerwa dokładnie 0,5 s jest dozwolona.

## Zadanie

Kolejne czasy to 0; 0,3; 1,0; 1,1; 1,5; 2,0 s. Wszystkie zapisane wartości to 12. Szkoleniowa tabela wskazuje także, że między 0,3 s a 1,0 s nie było dostępnych dodatkowych odczytów.

1. Wskaż, w której chwili rozpoczyna się nowy ciąg po luce.
2. Oblicz rozpiętość tego ciągu w 1,5 s i 2,0 s. Kiedy nastąpi pierwsze oznaczenie?
3. Czy można z tego wywnioskować, że wartość przez całą pierwszą lukę albo pomiędzy każdym pomiarem pozostawała powyżej progu?

## Odpowiedź i uzasadnienie

1. **W 1,0 s:** poprzednia luka wyniosła 0,7 s, czyli przekroczyła umowną granicę 0,5 s.
2. Rozpiętości to **0,5 s** i **1,0 s**. Od 1,0 s nie ma przerwy większej niż 0,5 s, więc pierwsze oznaczenie następuje w **2,0 s**.
3. **Nie.** Oznaczenie opisuje dostępne odczyty i przyjętą regułę, nie stan niezmierzonych chwil.

Wielkości i reguły są fikcyjne. Nie stosuj ich do ustawień urządzenia lub oceny osoby badanej. Przykład pomiaru nierównych odstępów ze znaczników czasu: [MathWorks: Identify Irregularly Sampled Data](https://www.mathworks.com/help/thingspeak/identify-irregularly-sampled-data.html).

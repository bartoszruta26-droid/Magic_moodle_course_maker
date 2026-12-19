# 4.3. Średnia dwóch raportów a łączny udział czasu w zakresie

**Cel:** obliczysz łączny udział czasu w zakresie z dwóch fikcyjnych raportów i wyjaśnisz, kiedy średnia ich procentów daje inny wynik.

## Teoria

Międzynarodowy konsensus dotyczący ciągłego monitorowania glukozy (CGM) opisuje czas w zakresie jako udział zarejestrowanego czasu albo jako łączny czas. Jeśli dwa niepokrywające się fragmenty używają tych samych granic i tej samej reguły raportowania, łączny udział obliczamy tak: suma zarejestrowanych godzin w zakresie / suma wszystkich zarejestrowanych godzin. Średnia dwóch procentów odpowiada na inne pytanie: jaki był przeciętny procent w raporcie, gdy każdemu raportowi przypisujemy taką samą wagę?

W modelu używamy dokładnych godzin, nie zaokrąglonych procentów z wydruku. Okresy bez danych nie wchodzą do mianownika udziału zarejestrowanego czasu w zakresie. Uwzględnia je natomiast odrębna miara pokrycia: czas zarejestrowany podzielony przez pełne okno. Braku odczytu nie traktujemy jako wartości w zakresie ani poza nim.

## Rozwiązany przykład

W dwóch rozłącznych oknach po 10 godzin otrzymano odpowiednio 6 zarejestrowanych godzin (3 w zakresie) i 10 zarejestrowanych godzin (9 w zakresie). Raporty pokazują 50% i 90%. Średnia raportów to 70%, ale łączny udział zarejestrowanego czasu to (3 + 9) / (6 + 10) = 75%. Pokrycie całych dwóch okien wynosi 16/20 = 80%. Nie wiemy, jakie wartości przypadały na pozostałe cztery godziny.

## Ćwiczenie samodzielne

Dwa fikcyjne, rozłączne okna trwają po 12 godzin. Oba używają tej samej definicji zakresu.

| Okno | Czas zarejestrowany | Czas w zakresie |
| --- | ---: | ---: |
| A | 12 h | 9 h |
| B | 4 h | 1 h |

1. Oblicz średnią dwóch raportowanych procentów i łączny udział w zarejestrowanym czasie.
2. Ile wynosi pokrycie obydwu okien? Czego nie wiadomo o pozostałej części?
3. Co zrobisz, jeśli później okaże się, że raport B zastosował inny zakres, a masz tylko tę tabelę?

## Odpowiedź i uzasadnienie

1. A: 75%; B: 25%. Średnia raportów to 50%. Łączny udział to 10/16 = 62,5%, ponieważ okno A wnosi więcej zarejestrowanych godzin.
2. Pokrycie to 16/24 ≈ 66,7%. Nie można na tej podstawie przypisać żadnej z ośmiu godzin bez danych do zakresu lub poza nim.
3. Nie łączę liczników. Te same jednostki czasu nie czynią definicji zgodnymi. Potrzebuję wyników przeliczonych według tych samych granic albo zapisuję wyniki oddzielnie z wyjaśnieniem.

Liczby służą wyłącznie do nauki interpretacji raportu. Nie są celami terapeutycznymi ani podstawą rozpoznania.

Źródło: [Battelino i wsp., International Consensus on Time in Range, 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6973648/).

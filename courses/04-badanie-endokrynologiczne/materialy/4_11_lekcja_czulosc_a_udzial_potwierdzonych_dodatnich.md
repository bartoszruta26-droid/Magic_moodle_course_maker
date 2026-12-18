# 4.11. Lekcja: czułość a odsetek potwierdzonych wyników dodatnich

**Cel:** na fikcyjnych danych obliczysz udział potwierdzonych wyników dodatnich i wyjaśnisz, dlaczego dwie grupy mogą mieć różny udział mimo takiej samej czułości i swoistości testu.

## Teoria

Czułość odpowiada na pytanie: **jaka część osób, u których niezależna metoda odniesienia potwierdziła badany stan, ma dodatni wynik testu?** Udział potwierdzonych wśród dodatnich, czyli dodatnia wartość predykcyjna, zaczyna od innej grupy: **jaka część wszystkich osób z wynikiem dodatnim miała stan potwierdzony metodą odniesienia?** Rozróżnienie polega na wyborze mianownika. Swoistość liczymy wśród osób, u których metoda odniesienia nie potwierdziła stanu, i pytamy o udział wyników ujemnych. Przy takiej samej czułości i swoistości udział potwierdzonych wśród dodatnich może się zmienić, gdy w porównywanych grupach różni się częstość badanego stanu.

## Przykład rozwiązany

W fikcyjnej grupie 100 kart metoda odniesienia potwierdziła stan w 20. Test był dodatni w 18 z tych 20 oraz w 8 z pozostałych 80. Czułość wynosi **18/20 = 90%**, swoistość wynosi **72/80 = 90%**, a udział potwierdzonych wśród dodatnich wynosi **18/(18 + 8) ≈ 69%**. To trzy różne ułamki, mimo że dwa akurat dają ten sam procent.

## Ćwiczenie samodzielne

Grupa B ma 200 fikcyjnych kart. Stan potwierdzono na 10 kartach, a nie potwierdzono na 190. Test był dodatni na 9 kartach z pierwszej grupy i na 19 z drugiej.

1. Oblicz czułość, swoistość i udział potwierdzonych wśród dodatnich.
2. Porównaj z przykładem. Czy niższy udział potwierdzonych dowodzi, że ten test ma niższą czułość w B?
3. Recenzent widzi 28 wyników dodatnich, ale nie otrzymał wyników metody odniesienia. Czy może obliczyć udział potwierdzonych?

## Odpowiedź i uzasadnienie

1. **9/10 = 90%**, **171/190 = 90%**, **9/(9 + 19) ≈ 32%**.
2. **Nie.** Czułość i swoistość są w tych fikcyjnych tabelach takie same. Stan występował na 20/100 kart w przykładzie, ale tylko na 10/200 w B. Dlatego wyniki dodatnie bez potwierdzenia stanowią większą część wszystkich dodatnich w B.
3. **Nie.** Liczba dodatnich daje mianownik, ale nie mówi, ile z nich potwierdzono. Nie zakładaj, że wszystkie albo żaden.

To ćwiczenie rachunkowe z fikcyjnym testem i fikcyjną metodą odniesienia. Nie ustala progów, badań przesiewowych ani rozpoznania.

- [Program kursu: rozdział 4.11](../course.md#411-diagnostyka-onkologiczna-w-endokrynologii)
- [FDA: raportowanie wyników badań testów diagnostycznych, sekcje 7.1–7.2](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda)

# Moduł 63. Wynik złożony, gdy nie wiadomo, kto spełnił oba kryteria

Rok III · semestr V · [Program kursu](../course.md)

**Cel:** wyznaczyć najmniejszą i największą możliwą liczbę osób spełniających przynajmniej jedno z dwóch kryteriów, gdy znamy liczebności osobno, ale nie znamy ich nakładania.

## Teoria

Wynik złożony „A lub B” liczy osobę tylko raz, nawet jeśli spełnia oba kryteria. Gdy znamy liczbę osób spełniających oba, odejmujemy ją od sumy A i B. Gdy jej nie znamy, nie podstawiamy zera. Najmniejsza możliwa liczba osób z dowolnym wynikiem to liczebność większej grupy: osoby z mniejszej mogą się w niej wszystkie mieścić. Największa to suma dwóch liczebności, ale nie więcej niż liczba obserwowanych osób. Rozumowanie dotyczy dwóch wyników zebranych u tej samej grupy, w tym samym oknie i z kompletną obserwacją.

## Przykład

W grupie 20 fikcyjnych osób po warsztacie 8 zgłosiło trudność A, a 5 trudność B. Nie wiemy, kto zgłosił obie. Jeśli wszystkie 5 osób z trudnością B znajduje się już wśród 8 osób z A, łączny wynik wynosi **8**. Jeśli grupy się nie przecinają, wynosi **13**. Z raportu można podać zakres **8–13 z 20**, nie jedną liczbę. To zakres wynikający z niepełnej tabeli, a nie przedział ufności.

## Zrób samodzielnie

W obu fikcyjnych grupach jest po 12 kompletnych ankiet. W X kryterium A spełniło 9 osób, B spełniło 6. W Y kryterium A spełniło 8 osób, B spełniło 7. W obu grupach nie podano liczby osób spełniających oba kryteria.

1. Wyznacz możliwy zakres wyniku „A lub B” dla X i Y.
2. Czy na podstawie tych danych można rozstrzygnąć, która grupa ma wyższy wynik złożony? Pokaż dwie możliwości.
3. Jakiej jednej informacji potrzeba dla każdej grupy, aby uzyskać dokładną liczebność?

## Odpowiedzi i uzasadnienie

1. **X: 9–12. Y: 8–12.** W obu grupach prosta suma to 15, ale nie można policzyć więcej niż 12 różnych osób. Co najmniej trzy osoby muszą więc spełniać oba kryteria.
2. **Nie.** Gdy w X oba kryteria spełniają 3 osoby, wynik to 12; gdy w Y obie spełnia 7, wynik to 8. Jeżeli w X obie spełnia 6 osób, wynik to 9, a w Y przy trzech wspólnych osobach wynik to 12. Oba układy są zgodne z podanymi liczebnościami.
3. Liczby **osób spełniających oba kryteria** w każdej grupie. Gdy jest ona dostępna, można pracować jak w [karcie wyniku złożonego](1_7_karta_wyniku_zlozonego.csv).

To ćwiczenie z krytycznej oceny raportów, nie ocena preparatu ani zalecenie. Przy rzeczywistym wyniku złożonym trzeba sprawdzić również znaczenie i wkład każdego składnika, nie tylko łączną liczbę.

[Źródło: Cochrane Handbook, rozdział 8, ocena wyników złożonych](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-08).

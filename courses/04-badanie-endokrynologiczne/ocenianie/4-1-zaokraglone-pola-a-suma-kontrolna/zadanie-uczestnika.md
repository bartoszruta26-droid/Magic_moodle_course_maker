# 4.1. Zaokrąglone pola i dokładna suma z rejestru (8 pkt)

**Cel:** Ustalisz zakres średniej na podstawie zaokrąglonych pól, a potem sprawdzisz, co wnosi dokładna suma z tych samych odczytów.

## Teoria

Zapis do jednej cyfry po przecinku nie odtwarza wcześniejszych cyfr. W tej makiecie źródłowe wartości są zapisane w setnych, a przy zaokrąglaniu do dziesiątych dokładne połowy przypisujemy do parzystej cyfry dziesiątych. Najmniejsza i największa dopuszczalna suma dają granice średniej. Znana dokładna suma z tego samego zestawu i tych samych jednostek ustala średnią, ale nie musi wyznaczać poszczególnych odczytów. Suma poza zakresem oznacza niespójność danych lub założeń, nie wyjaśnia jej przyczyny.

## Przykład rozwiązany

Pola wyświetlają 2,0 i 2,2. Suma źródłowa 4,20 daje średnią 2,10. Zarówno para (1,96; 2,24), jak i (2,04; 2,16) ma tę sumę i daje ten sam widok. Średnia znana dokładnie nie pozwala wybrać między tymi parami.

## Zadanie

Stanowisko ćwiczeniowe pokazuje A = 5,2 i B = 5,3. Instrukcja potwierdza źródłowy zapis do dwóch miejsc po przecinku oraz podaną regułę połowy. Nie ma brakujących wierszy i oba odczyty mają tę samą jednostkę umowną.

1. Wskaż najmniejszą i największą możliwą wartość A i B. (2 pkt)
2. Wyznacz najmniejszą i największą możliwą średnią **przed** kolejnym zaokrągleniem. (2 pkt)
3. Rejestr sumowania odczytany niezależnie podaje dokładną sumę 10,50 dla tej samej pary. Podaj średnią i dwie różne pary odczytów zgodne z polami i sumą. (2 pkt)
4. W innym wariancie rejestr dla tej pary podaje 10,60. Co zaznaczysz do sprawdzenia i czego nie wnioskujesz o pojedynczym odczycie? (2 pkt)

Źródło dla reguły zaokrąglania: [NIST GLP 9, NIST IR 6969](https://nvlpubs.nist.gov/nistpubs/ir/2018/NIST.IR.6969-2018.pdf#page=22). To fikcyjne dane, nie pomiar laboratoryjny pacjenta ani przedział niepewności pomiaru.

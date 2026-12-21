# 4.12. Zapis „poniżej granicy oznaczalności” a średnia

**Cel:** wyznaczyć możliwy zakres średniej z niepełnej tabeli i nie zamieniać zapisu „< LOQ” w zmierzoną liczbę.

## Teoria

Granica oznaczalności (LOQ) służy do określenia, od jakiego poziomu metoda daje wynik ilościowy o pożądanej jakości. Zapis „< 6” nie oznacza zera ani 3. W uproszczonym ćwiczeniu przyjmujemy jawnie, że nieznana wartość jest nieujemna i mniejsza niż podana granica. Minimum średniej obliczymy, wstawiając 0 za wpisy „<”. Górną granicę uzyskamy, wstawiając próg; przy co najmniej jednym ścisłym zapisie „<” do tej granicy można się zbliżyć, ale jej nie osiągnąć. To granice z założeń ćwiczenia, nie przedział ufności ani niepewność laboratorium. [Raport EFSA o danych z wynikami poniżej granicy](https://doi.org/10.2903/j.efsa.2010.1557) omawia ten problem w analizie ekspozycji; nie przenosimy jego procedur do diagnostyki.

## Rozwiązany przykład

Tabela ćwiczeniowa ma cztery wpisy: 9, 11, < 8, < 8. Najmniejsza możliwa średnia to (9 + 11 + 0 + 0)/4 = 5. Górna granica to (9 + 11 + 8 + 8)/4 = 9, więc średnia należy do [5; 9). Gdy wstawimy pół progu (4 i 4), otrzymamy 7. To wynik arbitralnego podstawienia, nie odczyt dwóch brakujących wartości.

## Zadanie samodzielne

Liczby podano w fikcyjnych jednostkach.

- Zestaw A: 9, 11, < 6, < 6.
- Zestaw B: 7,5; 7,5; 7,5; 7,5.

1. Oblicz dolną i górną granicę średniej A.
2. Oblicz średnią A przy podstawieniu połowy progu. Porównaj ją ze średnią B.
3. Podaj dwa możliwe uzupełnienia A zgodne z zapisem: jedno, dla którego średnia A jest mniejsza niż B, drugie, dla którego jest większa.

## Odpowiedź i uzasadnienie

1. **[5; 8)**. Minimum to 20/4 = 5, a górna granica 32/4 = 8 nie jest osiągalna.
2. Wstawienie 3 i 3 daje 26/4 = **6,5**. To mniej niż 7,5, ale wniosek dotyczy tylko tego podstawienia.
3. Wartości 2 i 2 dają (20 + 4)/4 = **6**. Wartości 5,8 i 5,8 dają (20 + 11,6)/4 = **7,9**. Obie pary są zgodne z „< 6”. Same zapisy nie rozstrzygają kolejności średnich.

Nie wyprowadza się z tego ćwiczenia rozpoznania ani decyzji o leczeniu. Przy innym zakresie możliwych wartości lub innej niepewności trzeba ustalić założenia od nowa i zachować oryginalny zapis w tabeli.

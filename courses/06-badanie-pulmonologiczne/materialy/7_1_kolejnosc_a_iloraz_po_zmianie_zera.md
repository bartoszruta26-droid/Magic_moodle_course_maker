# 7.1. Większy odczyt czy dwa razy większa wielkość?

**Cel:** Rozpoznasz, kiedy dwa odczyty można uszeregować, ale ich iloraz nie opisuje stosunku mierzonych wielkości.

## Teoria

Jeżeli dla obu liczb zastosujesz to samo przeliczenie `y = a·x + b`, gdzie `a > 0`, większa wartość pozostanie większa. Natomiast iloraz dwóch **odczytów** może zależeć od tego, gdzie ustawiono zero. Gdy przeliczenie polega wyłącznie na wspólnym mnożeniu, ten sam mnożnik skraca się w ilorazie. Gdy dochodzi przesunięcie zera, ta reguła już nie wystarcza. Przed zdaniem „dwa razy tyle” sprawdź, czy obie liczby mają wspólne jednostki i sensowne zero oraz czy mianownik nie jest zerem.

## Przykład rozwiązany

W ćwiczeniu komputerowym symboliczne objętości A i B to odpowiednio 6 i 3 jednostki; 0 oznacza pusty pojemnik w modelu. Po zmianie jednostki `y = 2x` wyświetlacz podaje 12 i 6. W obu zapisach stosunek A do B to 2. Drugi wyświetlacz używa `z = 2x + 4` i pokazuje 16 i 10. Uporządkowanie jest takie samo, ale 16/10 = 1,6 nie jest stosunkiem objętości: pusty model ma na tym ekranie odczyt 4. Po odjęciu od obu odczytów wartości pustego modelu otrzymujemy 12/6 = 2.

## Ćwiczenie samodzielne

Trenażer podał dla prób C i D kolejno 21 i 13 punktów. Dokumentacja trenażera podaje, że `p = 4·v + 5`, gdzie `v` jest umowną objętością modelu. Odpowiedz: (1) która objętość jest większa; (2) czy wolno napisać „21/13 razy większa objętość”; (3) jaki jest rzeczywisty stosunek objętości w tym modelu. Co z pytaniem 3, gdyby dokumentacja potwierdzała tylko, że przeliczenie jest rosnące?

## Odpowiedź i uzasadnienie

1. **C** jest większa: obie próby mają tę samą rosnącą regułę.
2. **Nie.** Liczby 21 i 13 zawierają wspólne przesunięcie o 5 punktów.
3. Po odjęciu 5 i podzieleniu przez 4 otrzymujemy 4 i 2 jednostki, więc stosunek C do D to **2**. Sama informacja o rosnącym przeliczeniu uzasadnia kolejność, ale nie wystarcza do wyznaczenia stosunku.

Źródło: [NIST IR 8101, skala przedziałowa i ilorazowa](https://nvlpubs.nist.gov/nistpubs/ir/2016/NIST.IR.8101.pdf#page=10). To fikcyjne odczyty trenażera, nie wyniki spirometrii ani wskazówki kliniczne.

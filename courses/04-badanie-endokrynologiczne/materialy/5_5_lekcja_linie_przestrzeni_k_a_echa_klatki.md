# 5.5. Linie przestrzeni k na pobudzenie a echa przypisane do klatki

## Cel
Po lekcji rozróżnisz liczbę linii przestrzeni k zbieranych na pobudzenie tej samej objętości od liczby ech RF i gradientowych przypisanych pojedynczej klatce Enhanced MR.

## Teoria
Porównując metadane dwóch fikcyjnych obrazów MR przysadki, najpierw ustal, czego dotyczy licznik. W DICOM `Echo Train Length` (0018,0091) obejmuje linie przestrzeni k uzyskane na jedno pobudzenie danej objętości, niezależnie od tego, do ilu klatek trafiły. Natomiast `RF Echo Train Length` (0018,9240) i `Gradient Echo Train Length` (0018,9241) opisują odpowiednio echa RF i gradientowe na pobudzenie przypisane do **tej klatki**. Nie zakładaj, że ich suma zawsze równa się liczbie linii na pobudzenie. W uproszczonych przykładach poniżej każde echo dostarcza jedną linię.

## Przykład rozwiązany
Jedno pobudzenie daje dwa echa spinowe RF. Pierwsze zapisuje linię do klatki A, drugie do klatki B. Dla każdej klatki wartość `Echo Train Length` to **2**, bo pobudzenie dało dwie linie. Licznik RF dla każdej klatki to **1**, a gradientowy to **0**. Różnica 2 i 1 nie jest niespójnością: liczby odnoszą się do innych zakresów.

## Ćwiczenie samodzielne
W pomiarze P jedno pobudzenie daje dwie linie z dwóch ech gradientowych, po jednej dla klatek C i D. W pomiarze Q jedno pobudzenie daje dwie linie z dwóch ech spinowych RF, obie dla klatki E. Podaj dla każdej klatki kolejno: liczbę linii na pobudzenie, liczbę ech RF klatki i liczbę ech gradientowych klatki. Czy sam pierwszy licznik pozwala rozpoznać typ echa?

## Odpowiedź i uzasadnienie
Klatki C i D: **2, 0, 1** każda. Dwie linie pochodzą z jednego pobudzenia, ale każda klatka otrzymuje tylko jedno echo gradientowe. Klatka E: **2, 2, 0**, bo obie linie z ech RF trafiają do tej samej klatki. Pierwszy licznik jest równy 2 we wszystkich przypadkach, więc nie odróżnia rodzaju echa ani podziału danych między klatki. Te pola opisują sposób zapisu obrazu, nie zmianę w przysadce.

Źródło: [DICOM PS3.3, tabela C.8-89 i przykłady w C.8.13.5.2.1](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.5.2.html).

# 5.6. Indeks wymiaru klatki nie jest jej współrzędną

**Cel:** poprawnie odczytać wektor indeksów w fikcyjnym obiekcie wieloklatkowym DICOM bez zamiany indeksu logicznego na położenie fizyczne.

## Teoria

`Dimension Index Sequence` ustala, do jakich atrybutów odnoszą się kolejne pozycje w `Dimension Index Values` klatki. Pierwsze pole wektora dotyczy pierwszego wymiaru z sekwencji, drugie drugiego itd. Liczby są indeksami logicznymi, zaczynającymi się od 1 w ramach organizacji wymiarów, a nie wartościami atrybutu: np. drugi indeks położenia nie oznacza 2 mm. Faktyczne wartości należy odczytać z atrybutów, które wskazuje definicja wymiaru.

Jeśli indeksowany atrybut opcjonalny nie jest w klatce obecny albo nie ma wartości, DICOM nadal przypisuje indeksom takiego przypadku wspólną, odrębną wartość logiczną. Obecność indeksu nie dowodzi więc obecności wartości źródłowej.

## Rozwiązany przykład

W uproszczonym obiekcie kolejność wymiarów to **etykieta klatki, położenie**. W pozycji oznaczonej tutaj jedynie składową z indeks położenia 1 odpowiada z = −10 mm, a 2 odpowiada z = −6 mm. Dwie klatki o indeksach (1, 2) i (2, 2) są w różnych grupach etykiet, lecz mają nominalnie to samo położenie w tym modelu. Różnica położeń między indeksem 1 i 2 wynosi 4 mm, nie 1 mm.

## Zadanie

W innym fikcyjnym obiekcie kolejność jest odwrotna: **położenie, etykieta klatki**. Atrybut położenia podaje składowe z: indeks 1 → 20 mm, indeks 2 → 28 mm. Potwierdzono, że etykieta „P” odpowiada drugiemu indeksowi etykiety, a „Q” pierwszemu.

1. Co oznaczają pary (2, 1) i (2, 2)?
2. Jaka jest różnica składowych z dla klatek o parach (1, 1) i (2, 1)?
3. Etykieta klatki jest opcjonalna. Jeśli inne klatki, bez wartości tej etykiety, otrzymają wspólny odrębny indeks etykiety, czy znasz treść ich etykiety?

## Odpowiedź i uzasadnienie

1. **(2, 1): 28 mm i Q. (2, 2): 28 mm i P.** Znaczenie wynika z kolejności wymiarów, nie ze stałego założenia o tym, gdzie leży pole etykiety.
2. **8 mm** w składowej z, bo wyniki atrybutu to 20 i 28 mm. Nie utożsamiaj tej różnicy z odstępem prostopadłym dowolnych skośnych przekrojów.
3. **Nie.** Odrębny indeks grupuje klatki bez odczytanej etykiety. Sam nie zawiera jej tekstu.

Ćwiczenie na wymyślonych wyciągach metadanych, nie ocena obrazów ani kompletny przykład zgodności DICOM. Źródło: [DICOM PS3.3 C.7.6.17.1: Multi-frame Dimension](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.17.html#sect_C.7.6.17.1).

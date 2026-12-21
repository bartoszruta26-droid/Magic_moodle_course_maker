# 5.6. DICOM: pierwsze wejście tablicy VOI to nie liczba bitów

**Cel:** Z deskryptora i zawartości tablicy VOI odczytasz wynik dla podanej próbki, także poza zakresem tablicy.

## Teoria

Tablica VOI (ang. *Value of Interest Look-Up Table*) przypisuje wartości wejściowe do wartości używanych w dalszym torze prezentacji obrazu. Jej deskryptor `(0028,3002)` podaje kolejno: liczbę pozycji, pierwszą wartość wejściową odwzorowaną w tablicy oraz liczbę bitów na pozycję wyjściową. Pierwsze pole równe 0 oznacza 65 536 pozycji, a nie pustą tablicę. Pierwsze wejście może być ujemne; szerokość zapisu wyjścia nie zmienia tego, od którego wejścia zaczyna się tablica.

Pozycje odpowiadają kolejnym liczbom całkowitym od pierwszego wejścia. Wejście poniżej zakresu korzysta z pierwszej pozycji, a wejście powyżej z ostatniej. Nie odwracamy tego przypisania, by odczytać wartość pomiarową: kilka różnych wejść może dać ten sam wynik. W tym ćwiczeniu wejścia są już podane na etapie VOI, po ewentualnym przeskalowaniu obrazu; wyniki nie są odczytami HU ani opisem klinicznym.

## Rozwiązany przykład

Fikcyjny deskryptor to `(4, −2, 8)`, a dane tablicy to `12, 45, 98, 210`. Cztery pozycje odpowiadają wejściom −2, −1, 0 i 1. Dla wejścia −3 wynik to **12** (pierwsza pozycja), dla 0 to **98** (trzecia pozycja), a dla 2 to **210** (ostatnia). Osiem bitów pozwala zapisać od 0 do 255; nie znaczy to, że tablica musi używać wartości 0 lub 255.

## Zadanie samodzielne

Deskryptor ma postać `(3, 5, 16)`, a tablica zawiera `1000, 2400, 9000`. Podaj wynik dla wejść 4, 6, 7 i 8. Czy widząc wynik 9000 możesz stwierdzić, że wejściem było 7?

### Odpowiedź i uzasadnienie

Kolejno **1000, 2400, 9000, 9000**. Wejścia 5, 6 i 7 odpowiadają trzem pozycjom. Wejście 4 jest niżej, więc dostaje pierwszą wartość; wejście 8 jest wyżej, więc dostaje ostatnią. Nie da się odróżnić wejścia 7 od 8 na podstawie samego wyniku VOI.

Źródło: [DICOM PS3.3, C.11.2.1.1 — LUT Descriptor](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.11.2.html#sect_C.11.2.1.1).

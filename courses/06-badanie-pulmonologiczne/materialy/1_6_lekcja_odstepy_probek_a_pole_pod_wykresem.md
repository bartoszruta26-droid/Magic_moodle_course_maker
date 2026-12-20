# 1.6. Odstępy między próbkami a objętość z wykresu przepływu

## Cel
Po lekcji potrafisz oszacować objętość z fikcyjnych próbek przepływu zapisanych w nierównych odstępach i wskazać, czego nie pokazuje rzadka siatka pomiarów.

## Teoria
Na wykresie przepływu w czasie pole pod krzywą odpowiada objętości. W tym ćwiczeniu przepływ jest nieujemny i podany w litrach na sekundę. Na krótkim odcinku łączymy sąsiednie próbki linią prostą. Pole otrzymanego trapezu to średnia z dwóch przepływów razy **rzeczywisty czas** między nimi. Litry na sekundę pomnożone przez sekundy dają litry. Nie wolno podstawiać wszędzie tego samego odstępu, gdy znaczniki czasu są nierówne.

## Przykład rozwiązany
Fikcyjne próbki: w chwili 0 s jest 0 L/s, przy 1 s jest 2 L/s, a przy 3 s znowu 0 L/s. Średni przepływ dla każdego z dwóch odcinków modelu wynosi 1 L/s. Pierwszy odcinek trwa 1 s, więc daje 1 L; drugi trwa 2 s i daje 2 L. Łącznie szacujemy **3 L**. Wstawienie 1 s także do drugiego odcinka dałoby 2 L, bo obliczenie skróciłoby zapisany przebieg.

## Ćwiczenie samodzielne
Drugi symulator raportuje 1 L/s przy 0 s, 3 L/s przy 0,5 s i 1 L/s przy 2 s. Oblicz objętość metodą trapezów. Podaj, jaki wynik otrzymasz, jeśli obu odcinkom błędnie przypiszesz 0,5 s. Czy zapis wyklucza krótki szczyt przepływu między dwiema próbkami?

## Odpowiedź i uzasadnienie
Średnia końców każdego odcinka wynosi 2 L/s. Odcinki trwają 0,5 s i 1,5 s, więc dają odpowiednio 1 L i 3 L: suma **4 L**. Przy dwóch odstępach po 0,5 s wychodzi **2 L**. Zapis nie wyklucza niezarejestrowanego szczytu. Łączenie próbek prostą jest przybliżeniem, nie dowodem, że rzeczywisty przepływ przebiegał po tej linii.

Źródło metody: [NIST DLMF, §3.5(i), reguła trapezów](https://dlmf.nist.gov/3.5#i). Dane są syntetyczne. Ćwiczenie nie określa klinicznych kryteriów jakości pomiaru.

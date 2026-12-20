# 1.6. Pamięć filtru w próbkach to nie pamięć w sekundach

**Cel:** wyjaśnić, dlaczego identyczna reguła wygładzania może dawać inny ślad skoku po takim samym czasie zegarowym.

## Teoria

W średniej wykładniczej z poprzedniej lekcji każda **nowa próbka** uruchamia aktualizację. Jeżeli α = 0,5 i nowe wartości wróciły do poziomu wyjściowego, pozostały ślad skoku maleje o połowę **na aktualizację**. Dopóki nie znamy odstępów między próbkami, nie wiemy, ile sekund trwa takie zmniejszenie. W tym modelu bez przychodzącej próbki nie ma nowej aktualizacji. To nie znaczy, że w międzyczasie rzeczywisty sygnał pozostawał stały.

## Przykład rozwiązany

W chwili 0 wygładzony ślad ponad poziomem wyjściowym wynosi 8 jednostek; wszystkie następne próbki surowe leżą na poziomie wyjściowym. W rejestrze A aktualizujemy co sekundę. W rejestrze B co dwie sekundy. Po 4 sekundach A wykonał cztery aktualizacje, więc ślad wynosi **8 → 4 → 2 → 1 → 0,5**. B wykonał dwie i ma **8 → 4 → 2**. Identyczny współczynnik liczy próbki, nie sekundy.

## Zadanie samodzielne

Początkowy ślad to 12 jednostek, a α pozostaje 0,5. Dwa rejestry dostają wyłącznie próbki z poziomu wyjściowego: A w sekundach **1, 2 i 6**, B w sekundach **3 i 6**. Oblicz w obu rejestrach wartości śladu tuż po sekundzie 2 oraz tuż po sekundzie 6. Czy różnica po sześciu sekundach dowodzi innego przebiegu surowego sygnału?

### Odpowiedź i uzasadnienie

- **Po 2 s:** A ma **3** po dwóch aktualizacjach, B ma nadal **12** z chwili 0, bo nie nadeszła jeszcze próbka.
- **Po 6 s:** A ma **1,5** po trzech aktualizacjach, B ma **3** po dwóch.
- **Nie.** Różnicę w modelu wyjaśnia liczba aktualizacji. W B wartość 12 po 2 s była ostatnią wyświetloną wartością filtru, nie nowym pomiarem. Porównując wykresy, sprawdź czas i częstość próbkowania oraz czy wartość po przerwie jest nowa, czy tylko podtrzymana na ekranie.

To fikcyjna symulacja, nie zalecenie do ustawiania filtru medycznego.

**Źródła:** [NIST/SEMATECH, aktualizacja EWMA](https://itl.nist.gov/div898/handbook/mpc/section2/mpc2211.htm); [Cipra, wykładnicze wygładzanie nieregularnych danych](https://ampapers.math.cas.cz/full/51/6/am51_6_4.pdf).

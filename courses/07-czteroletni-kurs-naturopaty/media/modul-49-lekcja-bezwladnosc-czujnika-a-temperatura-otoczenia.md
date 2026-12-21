# Moduł 49. Wskazanie czujnika a chwilowa temperatura otoczenia

**Cel:** Przewidzisz różnicę między wskazaniami dwóch czujników o różnej bezwładności, choć oba są w tym samym otoczeniu.

## Teoria

Czujnik ma własną temperaturę. Po nagłej zmianie otoczenia jego wskazanie może dochodzić do nowej wartości z opóźnieniem. W prostym modelu różnica względem stałej temperatury otoczenia maleje o połowę po każdym czasie połowicznym. Szybszy czujnik zmniejsza różnicę w krótszym czasie. Po nagłym ochłodzeniu oba odczyty mogą przez chwilę być powyżej temperatury otoczenia, a wolniejszy może pokazywać więcej, choć w czasie ogrzewania pokazywał mniej. To efekt przejściowy, niekoniecznie stały błąd kalibracji.

## Rozwiązany przykład

Dwa fikcyjne czujniki zaczynają przy 20°C. Otoczenie zmienia się skokowo do 32°C. Czujnik szybki zmniejsza pozostającą różnicę o połowę w 1 s, wolny w 2 s. Po 2 s szybki pozostaje 12/4 = 3°C poniżej otoczenia, więc wskazuje **29°C**. Wolny pozostaje 12/2 = 6°C poniżej, więc wskazuje **26°C**. Oba są w otoczeniu o temperaturze 32°C.

## Zadanie samodzielne

Zmień początek na 18°C. Otoczenie ma 34°C dokładnie przez 2 s, po czym natychmiast wraca do 18°C. Użyj tych samych czasów połowicznych. Podaj oba wskazania tuż przed powrotem do 18°C i po kolejnych 4 sekundach. Który czujnik pokazuje więcej w każdej z tych chwil?

### Odpowiedź i uzasadnienie

Po 2 s szybki wskazuje **30°C** (34 − 16/4), a wolny **26°C** (34 − 16/2). Po 4 dalszych sekundach nadwyżka 12°C szybkiego zmalała cztery razy po połowie, więc odczyt to **18,75°C**. Nadwyżka 8°C wolnego zmalała dwa razy po połowie, więc odczyt to **20°C**. Przed ochłodzeniem większy odczyt daje szybki czujnik, później wolny. To nie oznacza, że oba były w różnych temperaturach otoczenia.

Model dydaktyczny nie służy do pomiarów temperatury ciała, doboru zabiegów ani oceny bezpieczeństwa.

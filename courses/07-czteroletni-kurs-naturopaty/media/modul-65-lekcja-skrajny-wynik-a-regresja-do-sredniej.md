# Moduł 65 · Skrajny pierwszy wynik a regresja do średniej

Rok III, semestr VI · [Plan kursu: moduł 65](../course.md#rok-iii--semestr-vi)  
Czas: 15–20 min · Materiały: kartka i ołówek, opcjonalnie dwie karty z liczbami.

**Cel:** na podstawie dwóch pomiarów obliczysz średnią zmianę w grupie wybranej za skrajny pierwszy wynik i wyjaśnisz, dlaczego sama zmiana nie dowodzi działania programu.

## Teoria

Powtórne wyniki mogą się różnić, nawet gdy mierzona cecha się nie zmieniła. Pomiar zależy także od chwilowych warunków lub niedokładności. Jeśli wybieramy tylko bardzo wysokie pierwsze wyniki, wśród nich znajdą się wyniki podbite przez chwilowe czynniki. W następnym pomiarze te czynniki nie muszą znów działać w tym samym kierunku. Średnia tej grupy może więc spaść bez żadnej interwencji. Dla grupy wybranej za bardzo niskie wyniki możliwy jest odwrotny kierunek. To **regresja do średniej**: tendencja grupowa, a nie obietnica zmiany u każdej osoby.

## Rozwiązany przykład: dwie karty, stała wartość

Fikcyjna gra daje zawsze 10 punktów, lecz odczyt dodaje liczbę z jednej z dwóch jednakowo prawdopodobnych kart: −3 lub +3. Po każdym odczycie karta wraca do talii, a przed następnym losowaniem mieszamy talię. Nie ma treningu ani zmiany zasad.

1. Do powtórki bierzemy tylko wyniki równe 13. Wiemy więc, że przy pierwszym odczycie wylosowano +3.
2. Drugi odczyt ma nadal dwa równie prawdopodobne wyniki: 7 i 13. Jego średnia oczekiwana to (7 + 13) / 2 = 10.
3. Średnia oczekiwana zmiana w wybranej grupie wynosi 10 − 13 = −3 punkty, choć stała wartość nadal wynosi 10. U pojedynczej osoby drugi odczyt może znów wynieść 13.

## Zadanie samodzielne: wybór po niskim wyniku

Poniżej cztery fikcyjne pary wyników w zadaniu na sortowanie kart. Nikt nie brał udziału w dodatkowym treningu. Wybierz osoby z pierwszym wynikiem najwyżej 4. Wybór oprzyj wyłącznie na pierwszym odczycie.

| Osoba | Pierwszy odczyt | Drugi odczyt |
| --- | ---: | ---: |
| A | 2 | 7 |
| B | 3 | 8 |
| C | 4 | 3 |
| D | 9 | 11 |

1. Oblicz średnią grupy dla każdego odczytu i zmianę: drugi minus pierwszy.
2. Wskaż osobę z wynikiem zmieniającym się w kierunku przeciwnym niż średnia grupy.
3. Organizator chce sprawdzić, czy dodatkowy trening pomaga. Jak zorganizujesz porównanie, żeby zwykła zmienność powtórnych pomiarów nie została pomylona z efektem treningu?

## Odpowiedź i uzasadnienie

1. Wybieramy A, B i C. Średnia pierwsza to (2 + 3 + 4) / 3 = 3, druga (7 + 8 + 3) / 3 = 6, a zmiana wynosi **+3 punkty**. D nie spełnia warunku wejścia, więc nie dodajemy jej mimo wzrostu.
2. **C** spadła o 1 punkt. Ruch średniej nie wyznacza ruchu pojedynczej osoby.
3. W demonstracji można wybrać wszystkich według tego samego kryterium, a potem losowo rozdzielić ich na grupę z treningiem i porównawczą bez niego. Obie grupy wykonują powtórkę w tym samym odstępie czasu i w tych samych warunkach. Porównujemy zmiany między grupami, a nie tylko wynik przed i po w grupie z treningiem. Sama tabela pokazuje wzrost po selekcji zgodny z regresją do średniej, ale nie pozwala ustalić, jaka część obserwowanej zmiany z niej wynikała.

Źródło metodologiczne: [Barnett, van der Pols i Dobson, *Regression to the mean: what it is and how to deal with it*](https://academic.oup.com/ije/article-abstract/34/1/215/638499) oraz [korekta autorów dotycząca wzoru w artykule](https://academic.oup.com/ije/article-abstract/44/5/1748/2594579). Lekcja nie korzysta z tego wzoru; wartości w grze wynikają bezpośrednio z dwóch równoprawdopodobnych losowań kart.

Materiał dydaktyczny na fikcyjnych danych, nie narzędzie diagnostyczne.

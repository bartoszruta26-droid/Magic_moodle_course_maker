# 4.12. Co zmienia skrajny odczyt: średnia, mediana i średnia obcięta

**Cel:** po ćwiczeniu obliczysz trzy miary środka i opiszesz, czego zgodność dwóch z nich nie mówi o jakości pomiaru. Wszystkie liczby pochodzą z fikcyjnego stanowiska ćwiczeniowego i są podane w jednostkach umownych.

## Teoria

Średnia arytmetyczna używa wszystkich wartości: dodaj je, a sumę podziel przez ich liczbę. Aby znaleźć medianę pięciu odczytów, uporządkuj je i wybierz trzeci. Średnia obcięta używa tylko wartości pozostałych po symetrycznym odjęciu obserwacji z krańców uporządkowanego szeregu. Tutaj reguła jest ustalona przed porównaniem: pomijamy **po jednej** wartości z każdego krańca i liczymy średnią z pozostałych trzech. To sposób podsumowania danych, nie decyzja o unieważnieniu pomiaru. Zachowujemy wszystkie odczyty w zapisie.

## Przykład rozwiązany

Porównaj serie A: 9, 10, 10, 11, 12 i B: 9, 10, 10, 11, 40.

| Miara | Seria A | Seria B |
| --- | ---: | ---: |
| Średnia | 52/5 = 10,4 | 80/5 = 16 |
| Mediana | 10 | 10 |
| Średnia obcięta | 31/3 ≈ 10,33 | 31/3 ≈ 10,33 |

Zmiana ostatniego odczytu o 28 podnosi zwykłą średnią o 28/5 = 5,6. Pozostałe dwie miary nie zmieniają się, bo ich obliczenia nie zależą tu od największej wartości. Nadal nie wiadomo, czy 40 to prawidłowy odczyt, efekt zmienionych warunków czy pomyłka w zapisie.

## Zadanie samodzielne

Z dwóch prób zapisano: C: 19, 20, 20, 21, 5; D: 19, 20, 20, 21, 35. Dla każdej oblicz trzy miary. Wskaż, czy średnia obcięta musi pozostać taka sama tylko dlatego, że zmieniła się jedna wartość skrajna. W jednym zdaniu zapisz, co warto zweryfikować przed interpretacją.

## Odpowiedź i uzasadnienie

Po uporządkowaniu C otrzymujesz 5, 19, 20, 20, 21, a D: 19, 20, 20, 21, 35. Średnie wynoszą odpowiednio 85/5 = 17 i 115/5 = 23. Obie mediany to 20, lecz średnie obcięte to 59/3 ≈ 19,67 oraz 61/3 ≈ 20,33. Odczyt zmienił się z najniższego na najwyższy, więc zmieniło się też, które z pozostałych wartości reguła pomija. Przed interpretacją sprawdź oryginalny zapis, jednostkę i warunki każdego pomiaru; żadna z trzech miar sama nie dowodzi błędu ani nie stanowi podstawy rozpoznania.

Źródło metod: [NIST/SEMATECH, Measures of Location](https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm).

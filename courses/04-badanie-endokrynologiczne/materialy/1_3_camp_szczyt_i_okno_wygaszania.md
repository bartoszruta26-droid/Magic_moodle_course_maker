# 1.3. Ten sam szczyt cAMP, inny czas wygaszania

**Cel:** Na podstawie szeregu odczytów określisz przedział, w którym miejscowy sygnał cAMP przekroczył umowny próg w dół.

## Teoria

cAMP jest wtórnym przekaźnikiem: przenosi sygnał wewnątrz komórki. Jego poziom zależy m.in. od wytwarzania i rozkładu przez fosfodiesterazy. W dwóch obszarach komórki sygnał może osiągnąć tę samą najwyższą wartość, lecz opadać w różnym tempie. Wysokość szczytu nie mówi jeszcze, jak długo sygnał się utrzymywał.

W tym modelu po szczycie sygnał maleje ściśle i w sposób ciągły. Próg zaliczamy do trwania sygnału: „na progu lub wyżej” znaczy **≥ próg**. Jeśli jeden odczyt jest powyżej, a następny poniżej progu, szukana granica leży między nimi. Sam pomiar nie wskazuje dokładnego czasu. Założenie o przebiegu nie jest regułą dla rzeczywistych danych.

## Rozwiązany przykład

Minuta 0 oznacza szczyt sygnału w dwóch fikcyjnych obszarach. Umowny próg wynosi 6 jednostek.

| Czas od szczytu (min) | Obszar A | Obszar B |
| --- | ---: | ---: |
| 0 | 10 | 10 |
| 1 | 8 | 9 |
| 2 | 5 | 8 |
| 3 | 4 | 7 |
| 4 | 3 | 5 |

A przechodzi przez próg między 1. a 2. minutą, a B między 3. a 4. minutą. Widzimy, że B utrzymał sygnał dłużej, chociaż oba szczyty wyniosły 10. Czas pierwszego odczytu poniżej progu nie jest czasem osiągnięcia progu.

## Zadanie do samodzielnego wykonania

Umowny próg wynosi teraz 7. Brak zapisu nie oznacza zera. Wskaż przedział osiągnięcia progu w fazie spadku w obu obszarach. Czy można rozstrzygnąć, gdzie sygnał utrzymał się dłużej?

| Czas od szczytu (min) | Obszar C | Obszar D |
| --- | ---: | ---: |
| 0 | 12 | 12 |
| 1 | 9 | 10 |
| 2 | 7 | — |
| 3 | 5 | 6 |
| 4 | 3 | 4 |

### Odpowiedź i uzasadnienie

- **C:** obserwacja z 2. minuty wynosi dokładnie 7. Wiemy więc, że granica wypadła dokładnie w tej minucie, a zaraz po niej sygnał był już niższy.
- **D:** ostatni zapis powyżej progu pochodzi z 1. minuty, pierwszy poniżej z 3. minuty. Granica jest po 1. i przed 3. minutą.
- **Nie można rozstrzygnąć kolejności.** W D granica mogła wypaść przed 2. minutą, dokładnie w niej lub po niej. Dodatkowy odczyt w D w 2. minucie rozstrzygnąłby kolejność w tym modelu: wynik poniżej 7 oznacza wcześniejszą granicę, równy 7 remis, a powyżej 7 późniejszą granicę.

**Źródło fizjologiczne:** [Rich i wsp., PNAS, 2001, DOI 10.1073/pnas.221381398](https://pubmed.ncbi.nlm.nih.gov/11606735/). Badanie wykazało odmienne przebiegi czasowe sygnału cAMP w różnych obszarach badanych komórek. Tabele, czasy i progi są fikcyjne; nie są wartościami referencyjnymi ani wskazówkami diagnostycznymi.

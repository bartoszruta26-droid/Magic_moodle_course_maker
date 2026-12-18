# 1.3. Wzmocnienie sygnału nie oznacza produkcji dodatkowego hormonu

**Cel:** policzysz wynik prostej kaskady i odróżnisz sygnał docierający z zewnątrz od liczby aktywowanych elementów wewnątrz komórki.

## Teoria

Hormon może uruchomić receptor, a receptor przekazać informację dalej. W niektórych szlakach jedna aktywna cząsteczka pobudza wiele innych. Kolejny etap może powtórzyć takie rozgałęzienie. To **wzmocnienie sygnału**, nie zwiększenie liczby cząsteczek hormonu na zewnątrz. Przykładem są szlaki, w których enzym wytwarza wiele cząsteczek przekaźnika wewnętrznego, takiego jak cAMP. Inne mechanizmy ten sygnał ograniczają i wygaszają.

W modelu rysujemy strzałki i liczymy tylko nowe, odrębne żetony. Nie ma podwójnego liczenia ani limitu dostępnych żetonów, chyba że podano go w zadaniu. Rzeczywista odpowiedź komórki nie musi być liniowa i nie wylicza się jej z tej tabeli.

## Rozwiązany przykład

Jeden żeton wejścia uruchamia w modelu trzy przekaźniki. Każdy z nich uruchamia cztery odrębne żetony odpowiedzi. Wynik to **1 × 3 × 4 = 12** żetonów odpowiedzi. Nadal był jeden żeton wejścia, nie dwanaście. Gdy na końcu jest tylko osiem dostępnych żetonów, model aktywuje najwyżej osiem, choć strzałki łącznie wskazują dwanaście możliwych aktywacji.

## Ćwiczenie

Narysuj trzy kolumny: wejście, przekaźniki i odpowiedź. W każdej próbie zaczynamy od dwóch żetonów wejścia.

| Próba | Przekaźniki na jedno wejście | Odpowiedzi na przekaźnik | Dostępne żetony odpowiedzi |
| --- | ---: | ---: | ---: |
| A | 2 | 3 | co najmniej 12 |
| B | 3 | 2 | co najmniej 12 |
| C | 3 | 2 | 9 |

1. Oblicz liczbę przekaźników i faktycznie uruchomionych żetonów odpowiedzi w każdej próbie.
2. Czy sam równy wynik końcowy A i B mówi, że oba etapy działały identycznie?
3. Czy niższy wynik C dowodzi, że dopłynęło mniej hormonu? Wskaż ograniczenie podane w tabeli.

## Odpowiedź i uzasadnienie

1. A: 2 × 2 = **4 przekaźniki**, potem 4 × 3 = **12 odpowiedzi**. B: 2 × 3 = **6 przekaźników**, potem 6 × 2 = **12 odpowiedzi**. C: **6 przekaźników**, 12 możliwych aktywacji, ale tylko **9 dostępnych żetonów odpowiedzi**.
2. Nie. Cztery przekaźniki o większym rozgałęzieniu dają tyle samo odpowiedzi co sześć o mniejszym. Sam wynik końcowy nie wskazuje etapu.
3. Nie. Zaczęto od tych samych dwóch żetonów wejścia. Ograniczeniem w C jest liczba dostępnych żetonów odpowiedzi, a nie liczba cząsteczek sygnału w modelu.

**Źródło mechanizmu:** [OpenStax, How Hormones Work, część o przekazywaniu i wzmacnianiu sygnału](https://openstax.org/books/biology/pages/37-2-how-hormones-work). Wyłącznie model dydaktyczny.

[Program: 1.3. Mechanizmy regulacji hormonalnej](../course.md#13-mechanizmy-regulacji-hormonalnej).

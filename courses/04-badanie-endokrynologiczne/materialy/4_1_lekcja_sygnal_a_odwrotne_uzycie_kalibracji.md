# 4.1. Krzywa kalibracji w dwie strony: stężenie wzorca i sygnał próbki

**Cel:** oblicz oszacowanie stężenia z sygnału i rozpoznaj, kiedy rachunek wychodzi poza sprawdzony zakres modelu.

## Teoria

Dopasowując linię kalibracji `y = a + bx`, znamy wartości wzorców `x` i mierzymy odpowiadający im sygnał `y`. Przy nieznanej próbce to sygnał jest dany, a szukamy stężenia. Dla tej prostej i niezerowego nachylenia stosujemy rachunek odwrotny: `x̂ = (y − a)/b`. Nie wystarczy podzielić sygnału przez nachylenie, jeżeli wyraz wolny `a` jest różny od zera.

Można matematycznie przedłużyć linię poza obszar sprawdzony wzorcami, ale taka ekstrapolacja nie jest automatycznie wiarygodnym wynikiem pomiaru. Oszacowanie punktowe nie podaje też niepewności.

## Rozwiązany przykład

W fikcyjnym modelu `y = 4 + 2x`, sprawdzonym dla stężeń od 2 do 10 jednostek/L, sygnał 16 daje `x̂ = (16 − 4)/2 = 6` jednostek/L. To w obrębie sprawdzonego zakresu. Dzielenie samego sygnału przez 2 dałoby 8, czyli inny wynik, bo uwzględniłoby sygnał odpowiadający wyrazowi wolnemu jak część stężenia.

## Zadanie

Drugi fikcyjny model ma równanie `y = 3 + 0,5x` i sprawdzony zakres od 4 do 12 jednostek/L. Oblicz oszacowania dla odczytów **7**, **9** i **10**. Który wynik znajduje się dokładnie na granicy, a którego nie wolno oznaczyć jako wynik w sprawdzonym zakresie?

## Odpowiedź i uzasadnienie

- **7 → 8 jednostek/L:** wewnątrz zakresu.
- **9 → 12 jednostek/L:** dokładnie na jego górnej granicy.
- **10 → 14 jednostek/L:** rachunek jest poprawny, ale wymaga ekstrapolacji. W ćwiczeniu oznacz go jako poza sprawdzonym zakresem zamiast przedstawiać 14 jako potwierdzony wynik.

Źródło: [NIST, stosowanie odwrotności krzywej kalibracji](https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc366.htm). Wszystkie liczby są fikcyjne. Lekcja nie zastępuje walidacji oznaczenia ani interpretacji klinicznej.

# Moduł 34. Kowariancja może zmienić niepewność średniej

**Cel:** Z tych samych dwóch wyników i ich niepewności obliczysz niepewność średniej przy zerowej, dodatniej lub ujemnej kowariancji.

## Teoria

Niepewności dwóch wyników nie mówią jeszcze, czy ich odchylenia mają skłonność do wspólnego ruchu. Dodatnia kowariancja oznacza, że odchylenia częściej mają zgodny kierunek, np. przez wspólną korektę. Ujemna może wystąpić, gdy ta sama zmienna korekta działa w przeciwnych kierunkach. Nie wolno przypisać znaku na podstawie dwóch pojedynczych odczytów; potrzebny jest model pomiaru lub dane pozwalające ocenić zależność.

Dla średniej dwóch wyników o równych wagach mamy:

**u²(średniej) = [u₁² + u₂² + 2 cov(1,2)] / 4.**

Kowariancja ma jednostkę wyniku do kwadratu, tak samo jak wariancja. Przy dodatniej kowariancji jej pominięcie zaniża niepewność tej średniej; przy ujemnej ją zawyża. W obu przypadkach średnia liczbowa pozostaje ta sama.

## Rozwiązany przykład

Dwa fikcyjne odczyty wzorca mają wartości 50 i 54 jednostki, a ich niepewności standardowe wynoszą 3 i 4. Średnia to 52.

- Bez kowariancji: u = √[(9 + 16)/4] = **2,50 jednostki**.
- Jeżeli model wspólnej korekty daje kowariancję +6 jednostek²: u = √[(9 + 16 + 12)/4] ≈ **3,04 jednostki**.

Wspólna korekta nie zmieniła tu podanych wartości wejściowych. Zmieniło się to, jak oceniamy niepewność ich średniej.

## Zadanie do samodzielnego wykonania

Dwa wyniki to 28 i 32 jednostki, z niepewnościami standardowymi 2 i 5. W fikcyjnym modelu ta sama korekta działa przeciwnie w obu wynikach; oszacowana kowariancja wynosi −4 jednostki². Podaj średnią i jej niepewność. Porównaj z obliczeniem, w którym założono zerową kowariancję. Czy wartości 28 i 32 same dowodzą, że kowariancja jest ujemna?

### Odpowiedź i uzasadnienie

Średnia wynosi **30**. Z podaną kowariancją u = √[(4 + 25 − 8)/4] ≈ **2,29 jednostki**. Przy założeniu zerowej kowariancji u = √[(4 + 25)/4] ≈ **2,69 jednostki**. Pominięcie uzasadnionej ujemnej kowariancji zwiększyłoby w tej analizie oszacowaną niepewność. Liczby 28 i 32 same nie wyznaczają jej znaku. Informację o zależności dostarcza model lub osobne dane, nie różnica dwóch liczb.

**Źródło metody:** [JCGM 100:2008 (GUM), §5.2.2 i §5.2.4](https://www.iso.org/sites/JCGM/GUM/JCGM100/C045315e-html/C045315e_FILES/MAIN_C045315e/05_e.html). Przykłady dotyczą umownych wzorców szkoleniowych, nie wyników zdrowotnych.

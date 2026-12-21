# 4.12. ABBA może znieść dryf liniowy, ale nie krzywiznę

**Cel:** sprawdzić, dlaczego równe odstępy czasu nie wystarczą, jeśli odchylenie aparatu zmienia się nieliniowo.

## Teoria

Gdy odczyt zawiera wspólne odchylenie d(t) = a + bt, średnie dla dwóch próbek A i B są obciążone tak samo, jeśli ich średnie czasy pomiaru są równe. Tak dzieje się w układzie ABBA przy równych odstępach. Gdy w modelu odchylenie zawiera składnik ct², trzeba porównać również średnią z kwadratów czasów, a nie kwadrat średniego czasu. Te dwie rzeczy nie są równe.

## Rozwiązany przykład

W fikcyjnym modelu prawdziwa różnica B − A to 4, a odchylenie d(t) = 0,5t² (t w minutach). ABBA w minutach 0, 1, 2, 3 daje średnie czasy po 1,5 min. Średnia t² dla A to (0 + 9)/2 = 4,5, a dla B (1 + 4)/2 = 2,5. B − A z odczytów wynosi zatem 4 + 0,5 × (2,5 − 4,5) = 3. Zgodność średnich czasów nie usunęła obciążenia.

## Zadanie samodzielne

Prawdziwa różnica B − A wynosi teraz 6, a odchylenie d(t) = 0,25t². Oblicz B − A z pierwszego bloku ABBA w minutach 0–3 i z drugiego bloku BAAB w minutach 4–7. Policz średnią z tych dwóch różnic. Czy taki wynik potwierdza, że metoda usunie dowolny dryf?

## Odpowiedź i uzasadnienie

Pierwszy blok ma różnicę średnich t² równą −2, więc daje 6 − 0,5 = 5,5. Drugi blok ma dla B czasy 4 i 7, a dla A 5 i 6. Różnica średnich t² to (16 + 49)/2 − (25 + 36)/2 = +2, więc ten blok daje 6,5. Średnia wynosi 6. Zniosły się przeciwne błędy tego konkretnego modelu o niezmiennym współczynniku kwadratowym. Nie wynika z tego, że w rzeczywistym przyrządzie znikną inne zmiany, skoki lub efekt kolejności próbek.

Źródło dla warunków znoszenia dryfu liniowego: [NIST, Bias Caused by Instrument Drift](https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc3312.htm). Obliczenia dla dryfu kwadratowego są fikcyjnym rozszerzeniem dydaktycznym.

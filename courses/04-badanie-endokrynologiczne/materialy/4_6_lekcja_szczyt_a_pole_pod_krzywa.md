# 4.6. Szczyt odczytów a pole pod krzywą

**Cel:** z fikcyjnych odczytów obliczysz pole pod łamaną stężenie–czas i wyjaśnisz, dlaczego identyczny najwyższy odczyt nie wystarcza do ustalenia tego pola.

## Teoria

Najwyższy zarejestrowany odczyt jest liczbą z jednej chwili. Pole pod krzywą w określonym oknie zależy także od czasu między odczytami. W naszym modelu łączymy sąsiednie punkty prostymi. Pole każdego trapezu to **(pierwsze stężenie + drugie stężenie) / 2 × odstęp czasu**. Dodajemy pola z kolejnych odcinków. Wynik ma jednostkę stężenie × czas, a nie samą jednostkę stężenia. To pole **modelowej łamanej**, nie pomiar rzeczywistego przebiegu między punktami.

## Rozwiązany przykład

W godzinach 0 i 2 fikcyjny czujnik wskazał **4 i 6 jednostek stężenia**. Pole trapezu wynosi **(4 + 6)/2 × 2 = 10 jednostek stężenia·h**. Najwyższy odczyt to **6 jednostek stężenia**. Liczby mają różne znaczenie i różne jednostki.

## Ćwiczenie samodzielne

Zaznacz na kartce dwie łamane o wspólnym oknie **0–4 h**. Odczyty dla obu kart mają tę samą kolejność: **2, 8, 4** jednostki.

| Karta | Czasy odczytów |
| --- | --- |
| A | 0 h, 1 h, 4 h |
| B | 0 h, 3 h, 4 h |
| C | Czasy odczytów nieznane, wiadomo tylko, że okno trwało 4 h |

1. Dla A i B oblicz pola dwóch trapezów i całkowite pola modelowych łamanych. Podaj najwyższy odczyt.
2. Który odcinek jest dłuższy w A, a który w B? Wyjaśnij różnicę sum z użyciem średnich wysokości obu trapezów.
3. Czy z karty C można ustalić pole? Czy najwyższy odczyt jest dowodem, że pomiędzy próbkami nie było wartości wyższej?

## Odpowiedź i uzasadnienie

1. **A:** 5×1 + 6×3 = **23 jednostki stężenia·h**. **B:** 5×3 + 6×1 = **21 jednostek stężenia·h**. Najwyższy odczyt w obu kartach to **8 jednostek stężenia**.
2. W A dłuższy jest drugi odcinek o średniej wysokości **6**; w B dłuższy jest pierwszy odcinek o średniej wysokości **5**. To zmienia sumę mimo identycznych odczytów.
3. **Nie.** Karta C nie określa odstępów; A i B pokazują dwa wyniki zgodne z tym samym oknem. Najwyższy odczyt dotyczy tylko zarejestrowanych chwil. Brak pomiaru między punktami nie wyklucza faktycznego szczytu.

To ćwiczenie rachunkowe bez klinicznych progów, interpretacji testu hormonalnego lub zaleceń.

- [Program kursu: moduł 4.6](../course.md)
- [OpenStax, Calculus Volume 2, §3.6: aproksymacja trapezami](https://openstax.org/books/calculus-volume-2/pages/3-6-numerical-integration)

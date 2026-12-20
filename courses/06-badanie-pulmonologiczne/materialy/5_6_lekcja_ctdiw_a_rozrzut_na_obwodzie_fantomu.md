# 5.6. Ten sam CTDIw nie oznacza tych samych odczytów dookoła fantomu

**Cel:** obliczyć ważony wskaźnik CTDIw z fikcyjnego zestawu odczytów oraz wskazać, jakiej informacji ten wskaźnik nie zachowuje.

## Teoria

CTDIw łączy pomiar CTDI₁₀₀ w środku standardowego fantomu i wartość reprezentującą obwód. W tym ćwiczeniu protokół modelowy definiuje wartość obwodową jako średnią z czterech równoważnie traktowanych pozycji. Najpierw liczymy tę średnią, a następnie **CTDIw = ⅓ × środek + ⅔ × średnia obwodowa**. Nie nadajemy każdemu z pięciu odczytów tej samej wagi. Jedna liczba CTDIw nie odtwarza układu ani rozrzutu punktów pomiaru.

## Przykład rozwiązany

W fikcyjnym fantomie środek to 12 mGy, a odczyty obwodowe to 12, 12, 12 i 24 mGy. Średnia obwodowa wynosi 15 mGy. CTDIw wynosi **(12 + 2 × 15)/3 = 14 mGy**. Zwykła średnia pięciu odczytów dałaby **14,4 mGy**, ale nie jest tym wskaźnikiem.

## Zadanie samodzielne

Dwa fikcyjne zestawy dotyczą tego samego rodzaju fantomu i tej samej definicji średniej obwodowej.

| Zestaw | Środek | Cztery pozycje obwodowe |
|---|---:|---|
| A | 9 mGy | 6, 12, 18 i 24 mGy |
| B | 9 mGy | 15, 15, 15 i 15 mGy |

1. Oblicz średnią obwodową i CTDIw w A i B.
2. Oblicz rozstęp odczytów **na obwodzie** dla obu zestawów. Czy samo CTDIw wystarczy, by odróżnić te dwa rozkłady?
3. W kopii tabeli A ostatnie pole jest puste. Czy z pozostałych liczb można odtworzyć pełną średnią według założonej reguły?

### Odpowiedź i uzasadnienie

1. Obie średnie obwodowe wynoszą **15 mGy**, a oba CTDIw **13 mGy**.
2. Rozstęp A to **18 mGy**, a B **0 mGy**. CTDIw nie wystarcza: te same średnie i odczyt centralny dały ten sam wskaźnik, choć punkty obwodu różnią się między zestawami.
3. **Nie.** Nie podstawiamy zera za brakujący odczyt ani nie opisujemy średniej trzech liczb jako średniej czterech. Można wskazać brak i wrócić do źródłowego zapisu.

To ćwiczenie o agregacji wskaźnika fantomowego. Nie służy obliczaniu dawki konkretnej osoby ani dobieraniu parametrów badania.

**Źródło:** [AAPM TG 246, §2.1: wskaźniki CTDI i ich ograniczenia](https://www.aapm.org/pubs/reports/RPT_246.pdf).

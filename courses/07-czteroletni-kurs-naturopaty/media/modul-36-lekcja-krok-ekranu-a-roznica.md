# Moduł 36. Krok wyświetlacza a różnica pomiarów

**Cel:** W modelu zaokrąglania rozpoznasz, kiedy identyczne wskazania mogą ukrywać różnicę i kiedy zmiana o jedną cyfrę nie dowodzi równie dużej zmiany mierzonej wielkości.

## Teoria

Cyfrowy ekran pokazuje wybrane wartości, oddzielone krokiem wskazania. W naszym modelu ekran zaokrągla do najbliższego **0,1 jednostki**. Na przykład liczby 5,22 i 5,24 zostaną pokazane jako 5,2. Tu obie rzeczywiście się różnią, choć cyfry się nie zmieniły. W pobliżu granicy zaokrąglenia niewielka zmiana może natomiast przesunąć wskazanie o cały krok.

Krok ekranu nie jest tym samym co dokładność ani niepewność pomiaru. Więcej cyfr nie eliminuje szumu lub błędu aparatu. W ćwiczeniu znamy liczby podane na wejście sztucznego ekranu, nie rzeczywiste wartości fizyczne.

## Rozwiązany przykład

Do ekranu trafiają kolejno liczby 6,14 i 6,16. Wskazania to **6,1** i **6,2**. Na ekranie różnica wynosi 0,1; na wejściu **0,02 jednostki**. Wystarczyło przekroczenie granicy między dwoma wskazaniami.

## Ćwiczenie samodzielne

Zapisz pary wskazań oraz różnice wejściowe w fikcyjnych przypadkach A i B. W C masz tylko wskazania.

| Karta | Dane do odczytu |
|---|---|
| A | Wejście 8,01 → 8,04 |
| B | Wejście 8,04 → 8,06 |
| C | Na ekranie 8,0 → 8,1, wejście nieznane |

1. Czy identyczne wskazania w A oznaczają brak zmiany na wejściu?
2. Czy zmiana wskazania w B jest większa niż różnica na wejściu?
3. Czy w C da się zapisać „wejście wzrosło dokładnie o 0,1”? Podaj poprawny zapis obserwacji.

## Klucz z uzasadnieniem

- **A:** ekran pokazuje 8,0 → 8,0, ale wejście zmieniło się o **0,03**. Obie liczby są w tym samym przedziale zaokrąglenia.
- **B:** ekran pokazuje 8,0 → 8,1, choć wejście zmieniło się tylko o **0,02**. Przekroczono granicę wyświetlania.
- **C:** „Wskazanie wzrosło o 0,1 jednostki; dokładna zmiana na wejściu nie jest znana”. B jest jednym z możliwych przykładów. W rzeczywistym przyrządzie osobno sprawdza się specyfikację i warunki pomiaru.

**Powrót:** [Spis treści kursu, moduł 36](../course.md#rok-ii--semestr-iii).

**Źródło teorii:** [JCGM, Międzynarodowy słownik metrologii, hasła „resolution” i „resolution of a displaying device”](https://www.iso.org/sites/JCGM/VIM/JCGM_200e_FILES/MAIN_JCGM_200e/04_e.html).

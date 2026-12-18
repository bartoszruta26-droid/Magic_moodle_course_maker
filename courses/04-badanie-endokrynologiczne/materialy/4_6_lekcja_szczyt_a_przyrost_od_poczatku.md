# 4.6 · Najwyższy zarejestrowany wynik a przyrost od początku

[Rozdział 4.6](../4_6_diagnostyka_osi_podwzgorze_przysadka_nadnercza.md) · 15 minut · Fikcyjne wykresy, bez wykonywania prób.

**Cel:** osobno obliczyć najwyższy dostępny wynik po sygnale i różnicę względem wartości początkowej, a także zachować informację o brakującej próbce.

## Teoria

W zapisie dynamicznym **maksimum z zarejestrowanych odczytów po sygnale** jest wartością bezwzględną. **Przyrost od początku** to maksimum minus odczyt początkowy. Dwie serie mogą mieć to samo maksimum i różne przyrosty albo odwrotnie. Maksimum z tabeli nie dowodzi też, że obserwowano prawdziwy szczyt: między punktami mogły wystąpić inne wartości. W badaniach osi nadnerczowej znaczenie wyniku zależy m.in. od rodzaju próby, etapu i metody oznaczenia. W tym ćwiczeniu nie stosujemy progów klinicznych.

## Rozwiązany przykład

Model A: początek **4**, później **7 i 10**. Model B: początek **7**, później **8 i 10**. Najwyższy późniejszy odczyt w obu to **10**, ale przyrost w A wynosi **6**, a w B **3**. Zdanie „osiągnęły to samo maksimum” nie znaczy „zmieniły się o tyle samo”.

## Ćwiczenie samodzielne

Liczby są umowne i porównywalne w obrębie fikcyjnego modelu. Nie przedstawiają norm ani czasu pobrania.

| Model | Początek | Późniejszy punkt X | Późniejszy punkt Y |
| --- | ---: | ---: | ---: |
| C | 5 | 12 | 9 |
| D | 9 | 11 | 14 |
| E | brak | 8 | 13 |

1. Dla C i D wypisz największe dostępne odczyty po sygnale oraz przyrosty. Czy pierwsze miejsce w obu porównaniach zajmuje ten sam model?
2. Dla E zapisz to, co można policzyć, i wskaż brakującą informację.
3. Na raporcie C ktoś napisał: „Prawdziwy szczyt nastąpił dokładnie w punkcie X”. Popraw to zdanie tak, aby odpowiadało danym.

## Klucz

1. **C: maksimum 12, przyrost 7. D: maksimum 14, przyrost 5.** D ma wyższe maksimum, C większy przyrost.
2. **E: najwyższy dostępny późniejszy odczyt wynosi 13.** Brak odczytu początkowego uniemożliwia obliczenie przyrostu. Nie wpisujemy w jego miejsce zera.
3. „Najwyższy z zarejestrowanych późniejszych odczytów wypadł w punkcie X”. Nie ma danych pozwalających ustalić prawdziwy szczyt między rejestrowanymi punktami.

Źródło: [Endocrine Society, wytyczne dotyczące pierwotnej niewydolności nadnerczy](https://www.endocrine.org/clinical-practice-guidelines/primary-adrenal-insufficiency), rola szczytowego odczytu zależnego od metody. Ćwiczenie nie podaje procedury, progów ani zaleceń i nie służy do oceny rzeczywistych wyników.

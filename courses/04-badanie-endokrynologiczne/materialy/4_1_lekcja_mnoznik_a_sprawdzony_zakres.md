# 4.1. Poprawny mnożnik nie zastępuje sprawdzenia zakresu

**Cel:** w fikcyjnym zestawieniu odróżnisz obliczenie wyniku po rozcieńczeniu od potwierdzenia, że wolno użyć obliczonej wartości.

## Teoria

Jeżeli zapis wymaga przeliczenia wyniku rozcieńczonej próbki, odczyt mnoży się przez udokumentowany współczynnik rozcieńczenia. To tylko działanie arytmetyczne. Osobno trzeba wiedzieć, czy odczyt mieścił się w zakresie oznaczania oraz czy metoda została sprawdzona dla użytej procedury i współczynnika. Wytyczne ICH M10 opisują ocenę wpływu rozcieńczenia na dokładność i precyzję metod bioanalitycznych. W tym ćwiczeniu nie wykonujemy rozcieńczeń: odczytujemy gotową fikcyjną tabelę. Umowne zakresy nie dotyczą żadnego rzeczywistego testu.

## Przykład rozwiązany

Załóżmy, że szkolna metoda ma zakres od **10 do 100 jednostek**, włącznie, i sprawdzono w niej tylko współczynniki **2** i **5**. Wpis „24 jednostki po rozcieńczeniu, współczynnik 5” daje arytmetycznie **120 jednostek** przed rozcieńczeniem. W tym modelu odczyt 24 jest w zakresie, a współczynnik 5 sprawdzono. To, że *przeliczona* liczba 120 przekracza zakres odczytu, samo nie wyklucza wyniku uzyskanego po zweryfikowanym rozcieńczeniu.

## Ćwiczenie samodzielne

Zachowaj ten sam fikcyjny zakres i tę samą listę sprawdzonych współczynników. Dla każdego wpisu oblicz iloczyn i wyjaśnij, czy spełnia oba warunki.

| Wpis | Odczyt po rozcieńczeniu | Udokumentowany współczynnik |
| --- | ---: | ---: |
| A | 60 | 2 |
| B | 12 | 10 |
| C | 8 | 5 |
| D | 10 | 5 |

## Odpowiedź i uzasadnienie

- **A:** `60 × 2 = 120`. Odczyt i współczynnik są objęte założeniami modelu.
- **B:** `12 × 10 = 120` to wyłącznie iloczyn. Odczyt mieści się w zakresie, ale współczynnika 10 nie sprawdzono. Zgodność liczby z A nie dostarcza brakującego potwierdzenia.
- **C:** `8 × 5 = 40` to wyłącznie iloczyn. Współczynnik sprawdzono, ale odczyt jest poniżej zakresu. To, że iloczyn 40 mieści się między 10 a 100, nie zmienia jakości odczytu 8.
- **D:** `10 × 5 = 50`. W tym ćwiczeniu 10 należy do zakresu, ponieważ jego granice określono jako włączne. Współczynnik 5 sprawdzono.

Jeżeli w rzeczywistym raporcie warunku nie da się ustalić, nie podstawiaj umownego zakresu. Zaznacz, której informacji brakuje, i sprawdź dokumentację metody.

- [Program kursu: moduł 4.1](../course.md)
- [ICH M10: Dilution Integrity, publikacja FDA](https://www.fda.gov/media/162903/download#page=14)

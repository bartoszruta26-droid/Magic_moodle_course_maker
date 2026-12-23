# 4.1. Średnia odczytów a średnia dla jednostek z powtórzeniami (8 pkt)

**Cel:** dobrać mianownik i sposób liczenia do pytania o odczyty albo o jednostki, gdy liczba powtórzeń się różni.

## Teoria i przykład rozwiązany

Gdy jedna jednostka ma więcej odczytów, obliczenie średniej z wszystkich wierszy nadaje jej większą wagę. Jeżeli pytanie dotyczy jednostek traktowanych równo, najpierw oblicz średnią w każdej jednostce, a następnie uśrednij te średnie. Kopia wiersza w eksporcie to jeszcze inny przypadek: nie jest nowym odczytem, jeżeli rejestr potwierdza ten sam identyfikator pomiaru.

Przykład: fikcyjna próbka X ma odczyty 2 i 4, próbka Y ma jeden odczyt 9. Średnia odczytów to (2 + 4 + 9)/3 = 5. Średnia dwóch próbek liczonych równo to (3 + 9)/2 = 6.

## Zadanie

W fikcyjnym rejestrze laboratoryjnego ćwiczenia zapisano cztery odczyty w tej samej skali:

| Próbka | Identyfikator odczytu | Wartość |
|---|---|---:|
| A | A1 | 2 |
| A | A2 | 4 |
| A | A3 | 6 |
| B | B1 | 10 |

1. Oblicz średnią wszystkich czterech odczytów. Wskaż mianownik.
2. Oblicz średnią dla obu próbek liczonych równo. Pokaż średnie, z których korzystasz.
3. Eksport przypadkowo zawiera drugi wiersz B1 z wartością 10. Ile wyniesie naiwna średnia pięciu wierszy? Jaki wynik należy podać dla czterech rzeczywistych odczytów?
4. Jeśli piąty rekord ma zamiast tego odrębny, potwierdzony identyfikator B2, a również wartość 10, jak zmienią się obie średnie? Wyjaśnij, dlaczego identyczna liczba nie wystarcza do rozpoznania duplikatu.

Źródło: [NIST Dataplot, Weighted Mean](https://itl.nist.gov/div898/software/dataplot/refman2/ch2/weigmean.pdf). Liczby są wyłącznie dydaktyczne, bez jednostki klinicznej ani progu.

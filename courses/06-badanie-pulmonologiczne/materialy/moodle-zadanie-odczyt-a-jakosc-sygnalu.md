# Zadanie Moodle: wyświetlona liczba a jakość sygnału

**Powiązanie:** moduł 3.2, ocena parametrów i utlenowania. **Cel:** udokumentujesz wynik z fikcyjnego symulatora pulsoksymetru i oddzielisz zmianę na wyświetlaczu od potwierdzonej zmiany mierzonej wielkości.

## Teoria i przykład

Pulsoksymetr szacuje wysycenie tlenem na podstawie sygnału optycznego. Na wiarygodność pomiaru mogą wpływać m.in. ruch, słabe ukrwienie i inne warunki pomiaru. Liczba wyświetlona przy niestabilnym sygnale może być rzeczywistą zmianą wskazania urządzenia, ale nie musi dowodzić zmiany mierzonej wielkości. Na karcie szkoleniowej odnotuj wartość i stan sygnału, zamiast usuwać niewygodny wpis lub nazywać go potwierdzonym wynikiem.

**Przykład:** symulator pokazał 96%, a po ruchu karty wskazał 92% przy komunikacie „sygnał niestabilny”. Wyświetlana różnica to −4 punkty procentowe. Bez dodatkowych danych nie przypisujemy jej zmianie utlenowania.

## Polecenie

| Zapis | Wskazanie w symulatorze | Stan sygnału w scenariuszu |
|---|---:|---|
| A | 97% | stabilny |
| B | 93% | niestabilny podczas ruchu |
| C | 97% | stabilny |

1. Oblicz zmianę wskazania z A do B, a potem z B do C. Podaj jednostkę różnicy.
2. Napisz dwa zdania do karty ćwiczenia, które zachowują wszystkie trzy odczyty i informację o ich jakości.
3. Czy można potwierdzić, że symulowana wielkość najpierw spadła, a potem wróciła do wartości wyjściowej? Uzasadnij.
4. Czy B można zastąpić średnią z A i C i nazwać ją pomiarem? Uzasadnij.

## Klucz

1. **−4 punkty procentowe** z A do B, **+4 punkty procentowe** z B do C.
2. „A i C: 97%, sygnał stabilny. B: wskazanie 93% podczas ruchu, sygnał niestabilny”.
3. Nie. Odczyt B jest obarczony wskazaną w ćwiczeniu niepewnością jakości sygnału. A i C nie informują o wartości między tymi chwilami.
4. Nie. Średnia byłaby wartością obliczoną, nie odczytem w chwili B. Można ją opisać osobno, nie używać jako zastępstwa zapisanego wskazania.

## Kryteria: 8 punktów

- Dwie poprawne różnice w punktach procentowych: po 1 pkt.
- Zachowanie wszystkich wskazań oraz właściwych etykiet jakości: po 1 pkt.
- Brak nieuprawnionego wniosku o trajektorii i poprawne uzasadnienie: po 1 pkt.
- Odróżnienie średniej od pomiaru i zachowanie pierwotnego wpisu: po 1 pkt.

Wszystkie liczby są fikcyjne. Nie oznaczają progów klinicznych ani zaleceń postępowania.

- [Program kursu: moduł 3.2](../course.md)
- [FDA: Pulse Oximeter Basics, ograniczenia i warunki odczytu](https://www.fda.gov/consumers/consumer-updates/pulse-oximeter-basics)

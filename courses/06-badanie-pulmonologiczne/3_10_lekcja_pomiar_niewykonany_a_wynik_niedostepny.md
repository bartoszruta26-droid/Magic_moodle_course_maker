# 3.10. Nie wykonano pomiaru czy wynik nie jest dostępny?

**Cel:** rozróżnić brak czynności, nieznaną wartość i wynik faktycznie zapisany w dwóch formularzach szkoleniowych.

## Teoria

Pusta komórka nie mówi, dlaczego nie ma w niej liczby. Gdy wiadomo, że pomiaru nie wykonano, opisz brak czynności. Gdy pomiar wykonano, ale wartości nie ma w dostępnej notatce, opisz brak wartości i zachowaj informację o wykonaniu. Gdy wartość jest zapisana, przepisz ją z jednostką i źródłem. Dopisek „nie wykonano” jest twierdzeniem o zdarzeniu, nie zamiennikiem dla pustego pola.

[HL7 DataAbsentReason](https://terminology.hl7.org/en/CodeSystem-data-absent-reason.html) rozróżnia m.in. `not-performed` (czynność, od której zależałby wynik, nie została wykonana) i `unknown` (wartość jest przewidywana, ale nie jest znana). Poniższe przykłady uczą prowadzenia notatek, nie doboru kodów do wdrożenia ani oceny klinicznej.

## Rozwiązany przykład

W fikcyjnej karcie zapisano: „Pomiar wykonano podczas ćwiczenia, ale liczby nie przekazano w notatce”. W zestawieniu: **czynność wykonana; wynik nieznany z dostępnego zapisu**. Nie wpisuj „nie wykonano”, zera ani „wynik prawidłowy”. Żadne z tych stwierdzeń nie wynika z karty.

## Samodzielne zadanie

Uzupełnij kolumny „Czy wiadomo, że pomiar się odbył?” i „Co wpisać zamiast pustej komórki?” dla szkoleniowego pomiaru częstości oddechów:

- A: prowadzący odnotował, że w tej próbie pomiar pominięto.
- B: prowadzący potwierdził wykonanie pomiaru, ale arkusz pozostał pusty i nie ma innego źródła wyniku.
- C: w arkuszu demonstracyjnym zapisano 16 oddechów/min.
- D: jest tylko pusty arkusz, bez wzmianki o wykonaniu albo pominięciu pomiaru.

## Odpowiedź i uzasadnienie

| Karta | Czy pomiar się odbył? | Zapis |
|---|---|---|
| A | Nie. | Nie wykonano pomiaru w tej próbie. |
| B | Tak. | Pomiar wykonano; wartość niedostępna w dostępnych zapisach. |
| C | Tak, według arkusza. | W arkuszu demonstracyjnym zapisano 16 oddechów/min. |
| D | Nie wiadomo. | Brak informacji o wykonaniu i brak wartości. |

B i D nie zawierają liczby, ale tylko w B potwierdzono czynność. C zawiera wartość, lecz nie rozstrzyga, czy jest prawidłowa klinicznie. Jeśli potrzebny jest późniejszy odczyt, wróć do źródła; nie poprawiaj pustego pola domysłem.

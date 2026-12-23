# Moduł 63. Dwa znaczniki tej samej chwili mogą być sprzeczne

**Cel:** sprawdzić, czy zapis lokalny z przesunięciem i osobny zapis UTC rzeczywiście opisują tę samą chwilę.

## Teoria

UTC uzyskuje się odejmując przesunięcie od godziny lokalnej, z uwzględnieniem zmiany daty. Jeśli rejestr zapisuje oddzielnie czas lokalny z przesunięciem oraz UTC tej samej czynności, oba zapisy powinny wskazywać tę samą chwilę. Niezgodność nie jest tym samym co brak informacji. Nie wybieraj automatycznie wersji, która lepiej pasuje do okna analizy. Zachowaj oba zapisy oraz wynik sprawdzenia.

## Rozwiązany przykład

Fikcyjna karta podaje 14 czerwca, 00:10+02:00, czyli 13 czerwca, 22:10 UTC. Druga kolumna zawiera 14 czerwca, 22:10 UTC. Godzina jest zgodna, ale data różni się o dzień. Jeśli kolumny miały opisywać tę samą czynność, rekord wymaga sprawdzenia źródła, a nie usunięcia jednej daty w raporcie.

## Ćwiczenie samodzielne

Okno przeglądu trwa 13 czerwca od 22:00 UTC włącznie do 22:30 UTC wyłącznie. Rejestr podaje dwie reprezentacje chwili każdej czynności:

| Karta | Czas lokalny | Zapis UTC |
|---|---|---|
| A | 14 czerwca 00:10+02:00 | 13 czerwca 22:10 |
| B | 14 czerwca 00:15+02:00 | 13 czerwca 23:15 |
| C | 14 czerwca 00:35+02:00 | 13 czerwca 22:35 |

Przelicz wszystkie czasy lokalne, oceń zgodność zapisów i zaliczenie do okna. Ile kart jest potwierdzonych w oknie? Która może zmienić wynik po wyjaśnieniu sprzeczności? Nie zakładaj, że jeden z dwóch formatów jest zawsze poprawny.

## Odpowiedź i uzasadnienie

A: 13 czerwca 22:10 UTC, oba zapisy zgodne, karta należy do okna. B: z czasu lokalnego wynika 13 czerwca 22:15 UTC, ale niezależna kolumna podaje 23:15. Jedna wersja wchodzi do okna, druga nie; zaliczenie B pozostaje nieustalone. C: 13 czerwca 22:35 UTC, oba zapisy zgodne i poza oknem. Potwierdzono 1 kartę w oknie; B może zwiększyć tę liczbę do 2, jeśli po weryfikacji wiarygodne źródło potwierdzi 22:15. Możliwy jest także inny wynik, jeśli oba zapisy okażą się niepoprawne. W protokole zapisz konflikt i odsyłacz do wpisu, który powinien go rozstrzygnąć.

Źródło: [IETF RFC 3339, sekcja 4.2](https://datatracker.ietf.org/doc/html/rfc3339#section-4.2). Fikcyjne ćwiczenie jakości danych nie stanowi oceny klinicznej ani dowodu skuteczności praktyki.

# Moduł 5.1 — Dwa zaokrąglone rejestry i jeden możliwy czas

**Fikcyjna karta dokumentacji.** Dzienniki A i B mają opisywać ten sam wpis. Czasy źródłowe są w pełnych sekundach, a strefy obu dzienników przeliczono na UTC. A zaokrągla do najbliższej minuty, B do najbliższej wielokrotności 30 sekund. W obu przypadkach połowę zaokrągla się w górę. A pokazuje **08:11 UTC**.

## Zadanie

Wyznacz dopuszczalne sekundy z A i z każdego wariantu B. Gdzie zapisy są zgodne mimo różnych etykiet? Czy któryś wariant pozwala podać dokładną sekundę?

## Klucz

A dopuszcza **08:10:30–08:11:29**.

| Etykieta B (UTC) | Zakres źródłowy B | Część wspólna z A |
|---|---|---|
| 08:10:30 | 08:10:15–08:10:44 | 08:10:30–08:10:44 |
| 08:11:30 | 08:11:15–08:11:44 | 08:11:15–08:11:29 |
| 08:10:00 | 08:09:45–08:10:14 | Brak |

Pierwsze dwa wiersze zawężają czas do **15 sekund kalendarzowych w każdym wariancie**, ale nie wskazują konkretnej sekundy. W trzecim zapisy są sprzeczne przy założeniu tego samego wpisu. Nie wybieraj po prostu dokładniejszej etykiety, jeśli przedziały nie mają wspólnego punktu.

**Ocena odpowiedzi:** wskaż, dlaczego dokładny odczyt 08:11:30 nie pasowałby do A, choć etykieta B o tych samych cyfrach może być zgodna. To ćwiczenie o dokumentacji, nie o postępowaniu klinicznym.

Zobacz też: [Kiedy zapisy czasu są sprzeczne po przeliczeniu na UTC?](5_1_sprzeczne_czasy_po_przeliczeniu_utc.md).

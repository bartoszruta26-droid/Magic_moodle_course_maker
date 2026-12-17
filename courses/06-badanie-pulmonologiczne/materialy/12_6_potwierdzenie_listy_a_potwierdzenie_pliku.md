# 12.6. Potwierdzenie listy a potwierdzenie dodatkowego pliku

**Cel:** sprawdzić, jaki konkretnie przedmiot potwierdzono przy przekazaniu fikcyjnej dokumentacji. Przykład nie zawiera danych pacjentów ani zaleceń klinicznych.

Zespół przekazuje listę L2, do której dodano pozycję C. Osobnym kanałem przesłano plik C2. Potwierdzenie listy mówi, że odbiorca zna nowy wykaz; potwierdzenie pliku mówi, że po jego stronie jest konkretny plik. W tym ćwiczeniu nie przyjmujemy, że jedno automatycznie oznacza drugie.

| Wiadomość odbiorcy | Co można oznaczyć jako potwierdzone? |
| --- | --- |
| A. „Otrzymałam L2. Widzę, że dodano C.” | Odbiór listy L2 i zauważenie pozycji C; nie odbiór pliku C2. |
| B. „Otworzyłam C2. U mnie nadal wyświetla się wykaz L1.” | Odbiór i otwarcie C2; nie odbiór L2. |
| C. „Mam najnowszy plik.” | Zgłoszenie posiadania pliku; brak identyfikatora C2 i brak potwierdzenia L2. |
| D. „Mam wykaz L2 i otworzyłam plik C2 z dodanej pozycji.” | Odbiór obu oznaczonych obiektów; nie ocena treści C2. |

**Zadanie:** zapisz stan po A, a następnie po B, jeśli wiadomości od tego samego odbiorcy wpłynęły w odwrotnej kolejności niż zostały wysłane.

**Klucz:** zachowaj oddzielne wpisy o L2 i C2; nie uznawaj wzmianki o L1 z B za odwołanie potwierdzenia L2 bez ustalenia chronologii. Same potwierdzenia nie zastępują zapisania, kto ocenił treść i czy w ogóle ją oceniono.

Zobacz też: [aktualizacja listy a zakres potwierdzenia](12_6_aktualizacja_listy_a_potwierdzenie.md).

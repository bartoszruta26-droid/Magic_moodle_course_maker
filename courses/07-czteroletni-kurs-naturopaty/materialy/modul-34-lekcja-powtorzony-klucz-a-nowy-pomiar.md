# Moduł 34. Powtórzony klucz nie oznacza kolejnego pomiaru

**Cel:** poprawnie policzyć pary odczytów i oddzielić kopię rekordu od nierozstrzygniętego konfliktu tożsamości. Czas: 12 minut.

## Teoria
Dwa pliki z fikcyjnego stanowiska ćwiczeniowego łączymy według pary (próbka, numer powtórki). Każda kombinacja powinna wskazywać jeden odczyt z danego kanału. W bazie danych wielokolumnowy klucz główny może wymusić unikalność i niepustość pól klucza. W surowym eksporcie tekstowym nie wolno zakładać, że ta kontrola zadziałała. Identyczny klucz może oznaczać powielony zapis lub pomyłkę w oznaczeniu. Identyczne wartości nie dowodzą, że zapis jest kopią; potrzebny jest ślad pochodzenia.

## Rozwiązany przykład
W X jest (P,1)=3; w Y są dwa wiersze z (P,1)=4. Mechaniczne połączenie daje dwie pary (3,4). Gdy dziennik eksportu potwierdza, że drugi wiersz Y jest kopią pierwszego, pozostaje jedna para. Jeśli pochodzenia nie ustalono, nie licz dwóch niezależnych powtórzeń ani nie usuwaj po cichu jednego z wierszy. Oznacz konflikt klucza do wyjaśnienia.

## Ćwiczenie samodzielne
Rozłóż na stole karty dwóch plików. Wszystkie liczby są sztuczne, w jednakowych jednostkach umownych.

| Klucz | X | Y (wiersze w pliku) | Dowód |
|---|---:|---|---|
| A,1 | 2 | 4; 4 | drugi Y jest potwierdzoną kopią eksportu |
| A,2 | 5 | 7; 8 | brak podstaw do wyboru jednej wartości Y |
| B,1 | 9 | 11 | jednoznaczna para |

1. Ile wierszy powstałoby po mechanicznym połączeniu X i Y po obu polach klucza?
2. Po odrzuceniu potwierdzonej kopii w A,1, które pary można uznać za jednoznaczne, a którą trzeba wyjaśnić?
3. Oblicz średnią różnicę Y−X w zbiorze jednoznacznych par. Czy można ją opisać jako średnią wszystkich planowanych par?
4. Zaproponuj czynność naprawczą dla A,2 i opisz, jakie pole identyfikacyjne należałoby dodać, jeżeli oba wiersze naprawdę pochodzą z oddzielnych odczytów.

## Odpowiedź i uzasadnienie
- Mechaniczne połączenie: 2+2+1 = 5 wierszy. Nie daje pięciu niezależnych par.
- Jednoznaczne: (A,1) = (2,4) i (B,1) = (9,11). Dla A,2 brak rozstrzygnięcia.
- Różnice wynoszą 2 i 2; średnia (2+2)/2 = 2 j.u.. Jest to wynik 2 z 3 planowanych kluczy, nie wszystkich trzech.
- Zachowaj oba surowe wiersze A,2 i sprawdź źródłowy identyfikator odczytu/dziennik eksportu. Jeśli chodzi o dwa odrębne pomiary, można je rozdzielić przy użyciu potwierdzonego odrębnego identyfikatora oraz dopasować odpowiednie X; nie twórz identyfikatora na podstawie samego wyniku ani kolejności pliku. Jeśli to korekta, odnotuj właściwą wersję i ślad starszej. Do czasu wyjaśnienia nie podstawiaj średniej 7,5 za nieustalone Y.

Źródło: [PostgreSQL 17 — Constraints, klucze główne i unikalność](https://www.postgresql.org/docs/17/ddl-constraints.html), odczyt 23.12.2026. Zadanie nie zawiera danych pacjentów i nie jest regułą klinicznego porównywania wyników.

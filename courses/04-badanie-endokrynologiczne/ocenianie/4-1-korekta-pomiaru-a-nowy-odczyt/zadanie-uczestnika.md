# 4.1 — Korekta zapisu czy dodatkowy pomiar?

**Cel:** rozróżniać historię wersji zapisu od liczby rzeczywistych odczytów i poprawnie obliczać średnią z fikcyjnego zbioru. Czas: 15 minut. Maksymalnie 8 pkt.

## Teoria
Poprawiona wartość tego samego rezultatu nie jest automatycznie nowym pomiarem. W standardzie FHIR R4B status `corrected` określa poprawienie błędu w uprzednio zakończonej obserwacji. W analizie trzeba rozpoznać, czy dokument opisuje kolejną wersję tego samego zdarzenia, czy osobny odczyt. W ćwiczeniu liczymy średnią aktualnych, potwierdzonych wartości dla różnych odczytów; historia pierwotnych wartości pozostaje dostępna do audytu. Nie jest to reguła kliniczna łączenia wyników badań.

## Rozwiązany przykład
W symulacji A zarejestrowano R1 = 2 i R2 = 8. Średnia dwóch odczytów wynosi 5. Później potwierdzono poprawkę R1 = 4, bez ponownego pomiaru. Aktualna średnia to (4 + 8)/2 = 6. Gdyby zamiast korekty wykonano trzeci odczyt R3 = 4 i oba pierwsze pozostały prawidłowe, średnia wyniosłaby (2 + 8 + 4)/3 = 14/3 ≈ 4,67. Sama liczba 4 nie pozwala rozpoznać rodzaju zdarzenia.

## Zadanie
Fikcyjne odczyty techniczne, w jednakowych jednostkach umownych, nie są wynikami pacjenta.

| Czas udostępnienia | Identyfikator odczytu | Wersja | Wartość | Opis źródła |
|---|---|---|---:|---|
| 09:00 | P1 | 1 | 3 | odczyt zakończony |
| 09:15 | P2 | 1 | 9 | odczyt zakończony |
| 10:00 | P1 | 2 | 6 | potwierdzona korekta P1, bez nowego pomiaru |
| 10:15 | P3 | 1 | 12 | nowy, odrębny odczyt |

1. Oblicz liczbę odczytów i średnią według informacji dostępnych o 09:30.
2. Oblicz aktualną liczbę odczytów i średnią o 10:05 oraz 10:20. Wyjaśnij, dlaczego korekta nie powiększa mianownika.
3. Porównaj z błędną średnią ze wszystkich czterech wierszy o 10:20. Wyjaśnij, co jest policzone dwukrotnie.
4. W alternatywnym eksporcie ostatni wiersz nie ma identyfikatora ani opisu; nie ma pewności, czy wartość 12 to nowy odczyt, czy poprawka P2. Podaj oba możliwe wyniki aktualnej średniej przy tych konkretnych dwóch hipotezach. Czy da się wybrać jeden bez dodatkowego dowodu? Wskaż potrzebną informację.

Źródło: [HL7 FHIR R4B — ObservationStatus](https://hl7.org/fhir/R4B/codesystem-observation-status.html), odczyt 23.12.2026. Tabela jest uproszczonym modelem do ćwiczenia, nie gotowym zasobem FHIR ani zaleceniem diagnostycznym.

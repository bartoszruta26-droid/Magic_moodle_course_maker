# Moduł 12.6 — Ten sam identyfikator nie potwierdza zgodności zegarów

**Karta ćwiczeń: dokumentowanie doręczenia · przypadek fikcyjny**  
Cel: oddzielić tożsamość technicznego zdarzenia od porównywalności jego znaczników czasu.

Dwa rejestry opisują to samo techniczne doręczenie raportu o identyfikatorze D-17. Dziennik A, zgodny z zegarem odniesienia, zapisuje minutę **12:00**. Dziennik B zapisuje minutę **12:01**. Oba obcinają sekundy: zapis 12:01 oznacza od 12:01:00 włącznie do 12:02:00 wyłącznie na danym zegarze. W ćwiczeniu sprawdza się trzy możliwości: zegar B wskazywał poprawnie, wyprzedzał zegar A o 30 sekund albo wyprzedzał go o 60 sekund. Nie wiadomo, która możliwość jest prawdziwa. Nie ma informacji o odczytaniu raportu przez człowieka.

## Zadanie

1. Przelicz przedział z B na zegar A dla każdego wariantu. Wskaż przedział wspólny z A.
2. Czy można wykluczyć **12:00:20**? Czy można wykluczyć **12:01:00**? Uzasadnij każde rozstrzygnięcie.
3. Napisz jedno zdanie, które da się wpisać do notatki bez potwierdzania synchronizacji lub podawania chwili zapoznania się z raportem.

## Klucz

Nawias `[` oznacza początek włączony, a `)` koniec wyłączony. Zegar A daje **[12:00:00, 12:01:00)**.

| O ile B wyprzedza A | Przedział B na zegarze A | Część wspólna |
|---:|---|---|
| 0 s | [12:01:00, 12:02:00) | brak |
| 30 s | [12:00:30, 12:01:30) | [12:00:30, 12:01:00) |
| 60 s | [12:00:00, 12:01:00) | [12:00:00, 12:01:00) |

**12:00:20** jest możliwe przy +60 s, więc nie da się go wykluczyć. **12:01:00** wyklucza sam zegar A, bo tej sekundy nie obejmuje jego przedział. Pusta część wspólna dla 0 s oznacza, że w modelu ćwiczenia hipoteza synchronizacji nie pasuje do obu zapisów; nie oznacza osobnego doręczenia, skoro wspólna tożsamość zdarzenia jest dana.

Przykład notatki: „Identyfikator D-17 potwierdza, że oba wpisy dotyczą jednego doręczenia; na zegarze odniesienia znamy minutę 12:00, ale nie sekundę doręczenia ani czas odczytu raportu”.

**Kryterium odpowiedzi:** nie przecinaj przedziałów przed sprowadzeniem ich do tego samego zegara i nie łącz doręczenia technicznego z odczytem raportu.

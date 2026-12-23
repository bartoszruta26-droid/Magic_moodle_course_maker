# 2.11. Dokumentacja wywiadu: gdy nazwa strefy i przesunięcie UTC są sprzeczne

**Cel:** uczestnik potrafi wykryć sprzeczne znaczniki czasu, zachować pierwotny zapis i nie przypisywać niepewnej godziny do zdarzenia.

## Teoria

Przesunięcie, np. +01:00, określa różnicę między zapisaną godziną lokalną a UTC dla danej chwili. Nazwana strefa, np. Europe/London, zawiera reguły zmieniające się w czasie. Zapis IXDTF (RFC 9557) pozwala dołączyć nazwę strefy w nawiasie kwadratowym. Te dwie informacje mogą się nie zgadzać. W przypadku strefy oznaczonej wykrzyknikiem aplikacja musi zareagować na sprzeczność, np. odrzucić zapis lub rozstrzygnąć go po uzyskaniu dodatkowej informacji. Bez wykrzyknika standard pozostawia wybór reakcji aplikacji.

Litera Z określa chwilę UTC; dołączenie strefy do zapisu z Z nie deklaruje, że miejscowy zegar miał tę samą godzinę. W ćwiczeniu nie znamy wiarygodniejszego źródła, dlatego zapis sprzeczny odkładamy do weryfikacji. Nie poprawiamy go przez zgadywanie.

## Przykład

Przyjmij regułę potwierdzoną dla Londynu 8 lipca 2022 r.: przesunięcie +01:00.

A: `2022-07-08T09:00:00+01:00[Europe/London]` oznacza 08:00 UTC, zgodnie ze strefą.

B: `2022-07-08T09:00:00+00:00[!Europe/London]` oznacza według części liczbowej 09:00 UTC, ale podana godzina lokalna 09:00 według reguły strefy odpowiadałaby 08:00 UTC. Konflikt jest rzeczywisty, a nie różnicą stylistyczną. Zapis B nie rozstrzyga, która chwila odpowiada zdarzeniu.

C: `2022-07-08T08:00:00Z[Europe/London]` odpowiada 09:00 lokalnie i nie jest sprzeczny z A.

## Zadanie praktyczne

Porównaj znaczniki czterech fikcyjnych notatek z ćwiczenia wywiadu. Zakładamy tę samą datę 8 lipca 2022 i tę samą regułę strefy.

| Kod | Znacznik zapisany w arkuszu |
|---|---|
| P | 2022-07-08T10:20:00+01:00[Europe/London] |
| Q | 2022-07-08T09:35:00Z[Europe/London] |
| R | 2022-07-08T10:25:00+00:00[!Europe/London] |
| S | 2022-07-08T10:45:00+00:00 |

1. Ustal chwile UTC dla P, Q i S. Ile minut upłynęło między P i Q?
2. Oblicz dwie możliwe godziny UTC odpowiadające konkurującym informacjom w R. Jak daleko są od P?
3. Czy w S stwierdzono sprzeczność ze strefą? Jakiego faktu brakuje?
4. Napisz krótkie zdanie do dokumentacji, nie rozstrzygając bez dowodu rzeczywistego czasu R.

## Odpowiedź i uzasadnienie

1. P 09:20 UTC; Q 09:35 UTC; S 10:45 UTC. Q następuje 15 min po P.
2. Część liczbowa R wskazuje 10:25 UTC, czyli 65 min po P. Wskazana godzina lokalna według strefy odpowiada 09:25 UTC, czyli 5 min po P. Nie wolno wybrać jednej z tych wartości bez sprawdzenia źródła.
3. S nie zawiera nazwy strefy. Sama część liczbowa jest jednoznaczna, ale nie deklaruje reguł Londynu ani nie dowodzi miejsca zdarzenia.
4. Przykład: „R: sprzeczne przesunięcie i strefa; zachowano oryginalny znacznik, czas zdarzenia wymaga potwierdzenia w zapisie źródłowym”. Chronologię P i Q można zestawić niezależnie.

Wszystkie notatki są fikcyjne. Ćwiczenie dotyczy jakości czasu dokumentacji, nie rozpoznania choroby, zaleceń dotyczących badań ani leczenia.

Źródło: [RFC 9557, §§1.2, 2 i 3.4](https://www.rfc-editor.org/rfc/rfc9557.html) – różnica między przesunięciem a strefą, sprzeczność oraz zapis z Z. Przykład historyczny reguły londyńskiej podano w §3.4.

# 2.11 — Kolejność czynności a różne przesunięcia czasu

**Cel:** porównywać znaczniki czasu dokumentacji wywiadu, przeliczając je na wspólną skalę UTC, bez utożsamiania tej samej chwili z tą samą czynnością. Czas: 10 minut.

## Teoria
Znacznik czasu zawiera datę, godzinę i niekiedy jawne przesunięcie względem UTC. W zapisie RFC 3339 wartość UTC uzyskuje się, odejmując oznaczone przesunięcie od godziny lokalnej. Może to zmienić również datę. Godzina na zegarze nie rozstrzyga więc kolejności między zapisami z różnych stref. Dwa znaczniki tej samej chwili nie dowodzą, że zapisano dwa razy tę samą czynność.

To ćwiczenie uczy poprawnego porządkowania dokumentacji, nie interpretacji objawów ani wyznaczania czasu badania hormonalnego.

## Rozwiązany przykład
W fikcyjnej karcie zapisano rozmowę o 2026-12-10T09:10:00+02:00 i wprowadzenie notatki o 2026-12-10T08:20:00+01:00. W UTC jest to 07:10 oraz 07:20. Druga czynność nastąpiła 10 minut później, chociaż na zegarze lokalnym widniała mniejsza godzina. Zakładamy poprawność znaczników w tej symulacji.

## Zadanie samodzielne
| Zdarzenie | Zapis czasu (symulacja) |
|---|---|
| A — zakończenie odpowiedzi na pytanie | 2026-12-10T23:55:00+01:00 |
| B — zapis w notatniku | 2026-12-11T00:55:00+02:00 |
| C — przekazanie notatki | 2026-12-10T23:05:00Z |
| D — odrębna wzmianka | 2026-12-10 |

1. Przelicz A, B i C na UTC i podaj kolejność.
2. Ile czasu upłynęło między A a C? Czy A i B są dwoma zapisami tej samej czynności?
3. Czy można wyznaczyć jednoznaczną chwilę D oraz kolejność względem A? Uzasadnij.
4. Napisz poprawny raport chronologii w dwóch zdaniach, zachowując odrębne nazwy czynności.

## Odpowiedź i uzasadnienie
- A = 10.12, 22:55 UTC; B = 10.12, 22:55 UTC; C = 10.12, 23:05 UTC. B po przeliczeniu zmienia dzień w stosunku do lokalnego zapisu.
- A i B są równoczesne w granicach udokumentowanej rozdzielczości, C jest 10 minut później. Nazwy czynności są różne, dlatego nie należy ich scalać na podstawie czasu.
- D ma wyłącznie datę, bez godziny i kontekstu przesunięcia. Nie znamy jego dokładnego położenia wobec A.
- Przykładowy raport: „Zakończenie odpowiedzi i zapis notatki oznaczono jako 22:55 UTC, a przekazanie jako 23:05 UTC tego samego dnia. D ma nieokreśloną godzinę i przesunięcie; nie ustalono kolejności wobec A”.

Źródło: [RFC 3339, §4.2 — Local Offsets](https://www.rfc-editor.org/rfc/rfc3339.html#section-4.2), sprawdzono 23.12.2026. Znaczniki i zdarzenia są wymyślone, nie zawierają danych pacjenta.

# 5.5 — Zgodna liczba części, inny wykaz instancji

**Cel:** rozróżnić komplet liczbowy od zgodności tożsamości instancji przy odbiorze fikcyjnego podzielonego obrazu MR. Czas: 10 minut.

## Teoria
W DICOM identyfikator SOP Instance UID wskazuje konkretną instancję, a Concatenation UID grupuje instancje należące do jednego podziału wieloklatkowego obrazu. Liczba części, ich numery i pokrycie pozycji klatek są kontrolami innymi niż porównanie identyfikatorów z niezależnym wiarygodnym wykazem. Zgodne liczby mogą wystąpić przy innym zestawie instancji. To nie oznacza automatycznie, że obraz jest uszkodzony; różnica wymaga wyjaśnienia, np. czy powstał nowy podział, czy użyto innego wykazu.

## Rozwiązany przykład
W fikcyjnym wykazie dla podziału G oczekiwano A i B, po dwie klatki. Otrzymano A i X, po dwie klatki, części 1–2 z pozycjami 1–4, oba nagłówki wskazują łącznie 2 części. Liczbowo wszystko się zgadza, ale względem podanego wykazu brakuje B, a X nie oczekiwano. Nie zastępuj B przez X na podstawie takiej samej liczby klatek.

## Ćwiczenie samodzielne
Niezależna karta kontrolna wymienia instancje P, Q, R tej samej fikcyjnej grupy. Oczekiwane liczby klatek: P=2, Q=3, R=1.

| Otrzymany zestaw | Część 1 | Część 2 | Część 3 | Deklarowana liczba części |
|---|---|---|---|---:|
| A | P, 2 klatki | Q, 3 klatki | R, 1 klatka | 3 |
| B | P, 2 klatki | S, 3 klatki | R, 1 klatka | 3 |
| C | P, 2 klatki | Q, 3 klatki | R, 1 klatka | 3 |

W każdym zestawie przesunięcia części to 0, 2 i 5. Dla C niezależny wykaz utracono, a wymienione symbole pochodzą tylko z odebranych danych (nie można już potwierdzić, że wykaz dotyczy tej samej operacji).

1. Oblicz liczbę i logiczne pozycje odebranych klatek dla każdego zestawu.
2. Oceń zgodność liczbową i zgodność z niezależnym wykazem w A, B i C.
3. Napisz raport rozbieżności dla B. Czy potwierdzenie zgodności A dowodzi przydatności obrazu klinicznie?

## Odpowiedź i uzasadnienie
- Wszystkie mają 6 klatek na pozycjach 1–2, 3–5 i 6, trzy części i zgodne deklaracje liczby.
- A: zgodność ilościowa i zgodność tożsamości względem podanego, potwierdzonego wykazu.
- B: zgodność ilościowa, ale brak oczekiwanego Q, nieoczekiwane S. Raport: „Trzy instancje i sześć klatek; tożsamości niezgodne z wykazem; konieczne wyjaśnienie pochodzenia i właściwego podziału”.
- C: zgodność ilościowa według otrzymanych danych, zgodność z niezależnym wykazem nieustalona; nie twórz wykazu oczekiwanych elementów z samego odbioru.
- W żadnym przypadku te kontrole nie oceniają pikseli, jakości obrazowania ani rozpoznania.

Źródła: [DICOM PS3.3 C.7.6.16](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.html) oraz [C.12 SOP Common Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.12.html), odczyt 23.12.2026. Litery są umownymi zastępnikami UID, nie prawidłowymi wartościami DICOM. Nie używano obrazów medycznych.

# Lekcja 12.4. „Co najmniej jeden” a „obydwa” w tabeli wyników przesiewu

**Cel:** Policzysz wyniki dwóch umownych reguł przesiewu na połączonych kartach i wskażesz, co zmienia brak drugiego wyniku.

## Teoria

Jeżeli dla każdej osoby mamy dwa wyniki przesiewowe, możemy na papierze porównać dwie reguły. Pierwsza oznacza osobę, gdy **co najmniej jeden** wynik jest dodatni. Druga tylko wtedy, gdy **obydwa** są dodatnie. Przy kompletnych parach reguła „obydwa” nie może zakwalifikować więcej osób niż reguła „co najmniej jeden”. Nie sumujemy dwóch kolumn dodatnich bez sprawdzenia części wspólnej: osoba z dwoma dodatnimi wynikami jest jedną osobą. Dodatni wynik reguły nie jest rozpoznaniem, a sama tabela bez niezależnego punktu odniesienia nie daje czułości ani swoistości.

## Przykład rozwiązany

W fikcyjnych kartach K, L i M mamy odpowiednio pary (+,+), (+,−) i (−,−). „Co najmniej jeden” oznacza K i L, czyli 2 osoby z 3. „Obydwa” oznacza tylko K, czyli 1 osobę z 3. W kolumnie A są 2 dodatnie wyniki, w B jest 1 dodatni wynik. Dodanie 2 + 1 dałoby 3 wyniki, ale nie 3 osoby: K znalazła się w obu kolumnach.

## Ćwiczenie samodzielne

Zestaw zawiera 10 fikcyjnych kart z dwiema odpowiedziami każda.

| A | B | Liczba kart |
|---|---|---:|
| + | + | 3 |
| + | − | 2 |
| − | + | 1 |
| − | − | 4 |

1. Podaj liczbę osób z dodatnim A, dodatnim B i co najmniej jednym dodatnim wynikiem. Ile osób spełnia regułę „obydwa”?
2. Dochodzi jedenasta karta: A jest dodatnie, B nie ma. Co można ustalić według każdej reguły? Czy można wpisać ujemne B?
3. Czy z samej tabeli można wybrać lepszą regułę dla rzeczywistego badania? Podaj jeden brakujący rodzaj informacji.

## Odpowiedź i uzasadnienie

1. A: 3 + 2 = **5**. B: 3 + 1 = **4**. „Co najmniej jeden”: 3 + 2 + 1 = **6 z 10**; tak samo 5 + 4 − 3. „Obydwa”: **3 z 10**.
2. Przy „co najmniej jeden” już dodatnie A wystarcza do wyniku tej reguły, zatem łącznie wiadomo o 7 z 11. Przy „obydwa” wciąż są 3 potwierdzone karty, a nowa pozostaje nierozstrzygnięta. Brak wyniku B nie jest wynikiem ujemnym.
3. Nie. Na przykład brakuje niezależnego ustalenia stanu w każdej osobie, żeby ocenić pominięcia i fałszywe alarmy. Dobór rzeczywistej reguły wymaga także oceny celu i konsekwencji błędów. To zadanie uczy liczenia, nie zaleca wykonywania badań.

[Program kursu](../course.md) · [CDC Stacks: omówienie łączenia wyników przesiewowych](https://stacks.cdc.gov/view/cdc/73522/cdc_73522_DS1.pdf#page=2).

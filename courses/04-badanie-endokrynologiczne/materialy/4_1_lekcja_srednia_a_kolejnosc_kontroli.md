# 4.1. Lekcja: ta sama średnia, inna kolejność wyników kontroli

**Cel:** po lekcji rozpoznasz zmianę odczytów w czasie, której nie widać w średniej, i sformułujesz ostrożny wniosek o kontroli pomiaru.

## Teoria

Żeby przyjrzeć się działaniu toru pomiarowego, można wielokrotnie mierzyć stabilny materiał kontrolny. Każdy punkt porównujemy z punktem odniesienia i zapisujemy w kolejności pomiarów. Średnia mówi, gdzie leży środek całej serii, ale nie pokaże, czy odczyty rosły krok po kroku. Wykres lub tabela w kolejności czasu pomaga odróżnić uporządkowaną zmianę od odczytów wahających się bez widocznego kierunku. Wzorzec w krótkiej serii jest sygnałem do sprawdzenia, nie dowodem konkretnej przyczyny.

## Przykład rozwiązany

Fikcyjny materiał kontrolny ma wartość odniesienia 100 jednostek umownych. Pięć kolejnych pomiarów to **96, 98, 100, 102, 104**. Średnia wynosi 500 ÷ 5 = **100**, ale różnice wobec 100 to **−4, −2, 0, +2, +4**. Odczyty rosną na każdym z czterech kroków, łącznie o 8 jednostek. Poprawny zapis: „W tej serii odczyt kontrolny rośnie mimo średniej równej wartości odniesienia. Sama seria nie wskazuje przyczyny”.

## Ćwiczenie samodzielne

Zapisano te same liczby, w niezmienionych jednostkach, w dwóch fikcyjnych seriach:

| Seria | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| A | 103 | 102 | 100 | 98 | 97 |
| B | 100 | 97 | 103 | 98 | 102 |

1. Oblicz średnią każdej serii i różnicę między ostatnim a pierwszym odczytem.
2. W której serii zmiana idzie w jednym kierunku na każdym kroku?
3. Zapisz obserwację jednym zdaniem. Czy z tych danych da się ustalić przyczynę albo stwierdzić, że seria B jest wiarygodna?

## Odpowiedź i uzasadnienie

1. Obie sumy to 500, obie średnie to **100**. Zmiana od pierwszego do ostatniego odczytu: **A: −6**, **B: +2**.
2. Tylko A maleje na każdym kroku. B kolejno maleje, rośnie, maleje i rośnie. Porównanie samych punktów końcowych nie pokazuje tego przebiegu.
3. „Seria A wykazuje stały kierunek spadku w pięciu odczytach, którego nie widać w średniej”. Brakuje danych o przyczynie, spodziewanym rozrzucie i wcześniejszych kontrolach. Brak monotoniczności w B nie jest potwierdzeniem jakości.

To model dydaktyczny, nie kryterium przyjęcia lub odrzucenia oznaczenia. Przykład nie dotyczy wyników pacjentów.

- [Rozdział 4.1](../4_1_wprowadzenie_do_diagnostyki_laboratoryjnej.md)
- [NIST/SEMATECH: monitorowanie obciążenia i zmienności w czasie](https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc223.htm)

# Moduł 10. Czy prąd w RLC przestaje rosnąć, gdy ładunek przechodzi przez zero?

**Cel:** wyznaczyć napięcie kondensatora w chwili, w której prąd przestaje się chwilowo zmieniać, i porównać obwody LC i RLC.

## Teoria

W szeregowym obwodzie bez źródła wybieramy zwrot prądu tak, aby i = dq/dt. Bilans napięć ma postać L·di/dt + Ri + q/C = 0. Zatem przy di/dt = 0 napięcie kondensatora q/C musi zrównoważyć napięcie Ri, a niekoniecznie wynosić zero. W idealnym LC, gdzie R = 0, warunek upraszcza się do q = 0. Natomiast gdy w RLC ładunek wynosi zero, ale prąd płynie, di/dt = −Ri/L: prąd nadal się zmienia. Warunek di/dt = 0 dotyczy chwili; sam nie rozstrzyga, czy jest to maksimum, czy minimum.

## Przykład rozwiązany

Prąd chwilowo się nie zmienia i wynosi +3 mA, R = 2 Ω, C = 2 mF. Napięcie na kondensatorze wynosi −2 Ω × 3 mA = −6 mV, a ładunek −12 µC. Ujemny znak wynika z wybranego zwrotu. Gdyby zamiast tego q = 0 przy tym samym prądzie, pochodna prądu byłaby ujemna, a nie zerowa.

## Zadanie do samodzielnego wykonania

W drugim modelu R = 4 Ω, C = 1,5 mF, L = 2 mH. W chwili A prąd jest równy −2 mA i chwilowo się nie zmienia. W chwili B prąd również wynosi −2 mA, lecz q = 0. Oblicz napięcie i ładunek kondensatora w A oraz szybkość zmiany prądu w B. Czy w B zmienia się wartość bezwzględna prądu?

## Odpowiedź i uzasadnienie

- A: q/C = −4 Ω × (−2 mA) = +8 mV, więc q = +12 µC.
- B: di/dt = −4 Ω × (−2 mA) / 2 mH = +4 A/s. Prąd jest ujemny i rośnie w stronę zera, więc jego wartość bezwzględna chwilowo maleje.

To rachunek na papierze, nie instrukcja pracy z rzeczywistym układem. Źródło równania: [OpenStax, Obwody RLC, §14.6](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-2/pages/14-6-obwody-rlc).

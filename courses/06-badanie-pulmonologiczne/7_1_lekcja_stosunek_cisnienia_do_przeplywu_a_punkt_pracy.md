# 7.1. Ten sam iloraz ciśnienia i przepływu może opisywać różne zależności

**Cel:** porównasz ilorazy spadku ciśnienia i przepływu w jednakowych warunkach i wyjaśnisz, dlaczego jeden wynik nie pozwala przewidzieć całej krzywej.

## Teoria

W prostym liniowym modelu spadek ciśnienia jest proporcjonalny do przepływu, więc iloraz `R = ΔP/Q` jest stały dla dodatniego `Q`. W modelu z członem kwadratowym, `ΔP = a·Q + b·Q²`, iloraz wynosi `a + b·Q`. Zależy więc od punktu pracy, jeśli `b` jest różne od zera. W ćwiczeniu przepływ jest dodatni i ustalony, a wartości są w jednostkach umownych. Przy `Q = 0` nie obliczamy tego ilorazu przez dzielenie.

## Przykład rozwiązany

Dla modelu `ΔP = 2Q + Q²` przy `Q = 1` spadek wynosi 3, zatem `R = 3`. Przy `Q = 3` spadek wynosi 15, zatem `R = 5`. Model oraz jego parametry pozostały te same. Zmienił się punkt pracy, nie stan badanego układu.

## Zadanie samodzielne

- Stanowisko A: `ΔP = 4Q`.
- Stanowisko B: `ΔP = 2Q + Q²`.

1. Oblicz spadek ciśnienia i iloraz dla obu stanowisk przy `Q = 2`.
2. Powtórz przy `Q = 4`.
3. Czy przy `Q = 2` wolno zapisać „stanowiska zachowują się identycznie przy każdym przepływie”? Jak sformułujesz porównanie?

## Odpowiedź i uzasadnienie

Przy `Q = 2` w obu przypadkach `ΔP = 8`, a iloraz wynosi **4**. Przy `Q = 4` A daje spadek **16** i iloraz **4**, a B daje spadek **24** i iloraz **6**. Bezpieczny wniosek: „przy tym samym przepływie 2 stanowiska mają taki sam iloraz; przy przepływie 4 wyniki się rozchodzą”. Nie zmieniano modelu w trakcie próby. To fikcyjne ćwiczenie z interpretacji, nie metoda rozpoznania choroby ani porada dotycząca badań.

Źródło postaci modelu: [Cockcroft i wsp., Nasal Airway Inspiratory Resistance](https://pubmed.ncbi.nlm.nih.gov/378053/).

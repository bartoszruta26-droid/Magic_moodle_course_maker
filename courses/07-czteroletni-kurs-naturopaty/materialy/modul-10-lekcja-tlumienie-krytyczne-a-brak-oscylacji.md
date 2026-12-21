# Moduł 10. Kiedy tłumiony obwód RLC przestaje oscylować?

**Cel:** rozróżnić oscylacje tłumione, tłumienie krytyczne i przypadek bezoscylacyjny powyżej granicy w papierowym modelu RLC.

## Teoria

Rozpatrz idealizowany obwód szeregowy po jednokrotnym pobudzeniu, bez dalszego wymuszania. Pulsacja charakterystyczna bez strat to `ω₀ = 1/√(LC)`, a parametr tłumienia to `γ = R/(2L)`. Oba mają wymiar odwrotności sekundy, ale opisują inne rzeczy.

- Gdy `γ < ω₀`, występują tłumione oscylacje o pulsacji `ωd = √(ω₀² − γ²)`. Większe tłumienie zmniejsza tutaj pulsację, nawet jeśli L i C pozostają stałe.
- Gdy `γ = ω₀`, jest to tłumienie krytyczne: zanik pozostaje rozciągnięty w czasie, ale nie ma okresowych oscylacji.
- Gdy `γ > ω₀`, odpowiedź również nie oscyluje. Ujemna liczba pod pierwiastkiem nie jest ujemną częstotliwością. Wzór na `ωd` dotyczy przypadku oscylacyjnego.

To porównanie odpowiedzi swobodnej, nie test obwodu z ciągłym źródłem sinusoidalnym.

## Rozwiązany przykład

W modelu `L = 1 H` i `C = 0,01 F`, zatem `ω₀ = 10 rad/s`. Dla `R = 12 Ω` mamy `γ = 6 s⁻¹`: pulsacja tłumiona to `√(100−36) = 8 rad/s`. Dla `R = 20 Ω` parametr `γ = 10 s⁻¹`, czyli jest to granica krytyczna. Dalszy wzrost oporu do 24 Ω nie oznacza „oscylacji z ujemną pulsacją”; odpowiedź jest bezoscylacyjna.

## Zadanie

W drugim modelu `L = 2 H`, `C = 0,005 F`. Porównaj `R = 24 Ω`, `40 Ω` oraz `48 Ω`.

1. Oblicz `ω₀` i `γ` dla każdego oporu.
2. Wskaż przypadek oscylacyjny, przypadek krytyczny i przypadek powyżej granicy.
3. Dla przypadku oscylacyjnego policz `ωd`. Czy pomiar tej pulsacji jest tym samym co wyliczenie `ω₀` z L i C?

## Odpowiedź i uzasadnienie

1. **ω₀ = 10 rad/s** dla wszystkich wariantów. `γ = R/4`, więc odpowiednio **6, 10 i 12 s⁻¹**.
2. Przy 24 Ω występują oscylacje tłumione; 40 Ω daje granicę krytyczną; 48 Ω daje zanik bez oscylacji powyżej granicy.
3. **ωd = 8 rad/s** dla 24 Ω. To wartość po uwzględnieniu tłumienia, inna niż **10 rad/s** wynikające z samego L i C.

Źródło: [OpenStax, University Physics, 14.6 RLC Series Circuits](https://openstax.org/books/university-physics-volume-2/pages/14-6-rlc-series-circuits). Wielkości są fikcyjne. Ćwiczenie wykonujemy rachunkowo, bez budowy układu, podłączania aparatury lub zastosowania medycznego.

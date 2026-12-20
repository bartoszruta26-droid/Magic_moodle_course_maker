# Moduł 10. Ciśnienie statyczne a prędkość w poziomej rurze

**Cel:** obliczyć różnicę ciśnień statycznych w prostym modelu i wskazać, kiedy nie wolno przenieść tego wyniku na rzeczywisty układ.

## Teoria

Szybszy ruch cieczy nie oznacza, że jej ciśnienie statyczne musi być większe. W równaniu Bernoulliego dla ustalonego przepływu cieczy nieściśliwej wzdłuż tej samej linii przepływu, gdy pomijamy straty, suma trzech składników jest stała: ciśnienia statycznego, składnika zależnego od prędkości i składnika zależnego od wysokości. Przy jednakowej wysokości trzecia część się nie zmienia. Jeśli prędkość wzrasta, składnik zależny od prędkości rośnie kosztem ciśnienia statycznego.

W poziomej rurze w tym modelu: `p₁ − p₂ = ρ(v₂² − v₁²)/2`. Tutaj `p` to ciśnienie statyczne, `ρ` to gęstość cieczy, a `v` to prędkość. Wynik w paskalach uzyskasz z gęstości w kg/m³ i prędkości w m/s. Używamy jedynie papierowego schematu.

## Przykład rozwiązany

W fikcyjnym modelu woda ma gęstość 1000 kg/m³. W punkcie A płynie z prędkością 1 m/s, a w punkcie B z prędkością 2 m/s. Oba punkty są na tej samej wysokości. Różnica `pA − pB` wynosi `1000 × (4 − 1) / 2 = 1500 Pa`. W B ciśnienie statyczne jest więc o 1,5 kPa niższe. To różnica, nie ciśnienie bezwzględne w żadnym punkcie.

## Ćwiczenie samodzielne

1. Na drugim schemacie ciecz ma tę samą gęstość. Prędkości w C i D wynoszą 2 i 3 m/s, wysokości są równe. Ile wynosi `pC − pD` w tym modelu?
2. Porównaj z przykładem A–B. W obu przypadkach prędkość zwiększyła się o 1 m/s. Czy ubytek ciśnienia statycznego jest taki sam?
3. Odmień warunki: D jest wyżej niż C, ale nie podano różnicy wysokości. Czy ów sam rachunek wystarczy do podania różnicy ciśnień?

## Odpowiedź i uzasadnienie

1. `1000 × (9 − 4) / 2 = 2500 Pa`, czyli ciśnienie statyczne w D jest w modelu niższe o 2,5 kPa.
2. Nie. Równanie wykorzystuje różnicę **kwadratów** prędkości: odpowiednio 3 i 5 m²/s², stąd 1,5 i 2,5 kPa.
3. Nie. Gdy wysokości są różne, trzeba uwzględnić składnik grawitacyjny. W rzeczywistym układzie opory to dodatkowe ograniczenie, którego tutaj nie obliczamy. Nie stosujemy tego ćwiczenia jako wzoru na ciśnienie u człowieka.

[Program kursu](../course.md) · [OpenStax, College Physics 2e, §12.2: Bernoulli’s Equation](https://openstax.org/books/college-physics-2e/pages/12-2-bernoullis-equation).

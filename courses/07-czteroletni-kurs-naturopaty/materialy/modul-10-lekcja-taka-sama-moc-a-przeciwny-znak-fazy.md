# Moduł 10. Ta sama moc na brzegach pasma, przeciwny znak fazy

**Cel:** wyjaśnić, dlaczego na obu brzegach połowy mocy szeregowy obwód RLC może mieć taki sam prąd skuteczny, ale odmienną relację fazową napięcia i prądu.

## Teoria

W idealizowanym szeregowym RLC niech **X = Xₗ − X꜀** oznacza reaktancję wypadkową, a R > 0 opór. Impedancja ma moduł **|Z| = √(R² + X²)**. Moc czynna przy ustalonym napięciu skutecznym wynosi **P = U²R/(R² + X²)**. Zależy od kwadratu X, więc nie odróżnia X dodatniego od ujemnego. Kąt **φ = arctan(X/R)** oznacza tu fazę napięcia źródła **względem prądu**. Przy φ dodatnim napięcie wyprzedza prąd, przy ujemnym prąd wyprzedza napięcie. Na brzegach połowy mocy X = −R po stronie pojemnościowej i X = +R po stronie indukcyjnej.

## Rozwiązany przykład

Dla R = 6 Ω i napięcia skutecznego 12 V moc w rezonansie (X = 0) wynosi **24 W**. Przy X = −6 Ω albo +6 Ω moc jest taka sama: **12 W**. Kąty są jednak odpowiednio **−45° i +45°**. Sama obserwacja 12 W nie identyfikuje strony rezonansu.

## Zadanie samodzielne

W drugim fikcyjnym modelu R = 8 Ω, napięcie skuteczne = 16 V. Mamy trzy odczyty reaktancji wypadkowej: A = −8 Ω, B = 0 Ω, C = +8 Ω.

1. Oblicz moc czynną dla A, B i C.
2. Określ kąt fazy napięcia względem prądu w każdym przypadku. Kiedy wyprzedza prąd, a kiedy napięcie?
3. Czy z pomiaru samej mocy w A albo C można wskazać, który składnik reaktancji dominuje? Jakiej informacji brakuje?

### Odpowiedź i uzasadnienie

1. **A: 16 W; B: 32 W; C: 16 W.** W A i C mianownik jest taki sam, bo (−8)² = (+8)².
2. **A: −45°**, więc prąd wyprzedza napięcie; **B: 0°**, brak różnicy faz; **C: +45°**, napięcie wyprzedza prąd.
3. **Nie.** Dla tego samego napięcia i R moc zależy od X². Potrzeba np. znaku fazy lub informacji, po której stronie rezonansu zmierzono moc. Pomiary w rzeczywistych układach mogą odbiegać od modelu.

[Źródło: OpenStax, *University Physics*, szeregowe obwody RLC prądu przemiennego](https://openstax.org/books/university-physics-volume-2/pages/15-3-rlc-series-circuits-with-ac). Ćwiczenie jest rachunkowe, bez budowy układu i bez zastosowań medycznych.

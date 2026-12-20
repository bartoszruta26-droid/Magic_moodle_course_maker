# Moduł 49. Wzajemność współczynników widoku: ułamki mogą się różnić

**Cel:** Z pola obu powierzchni i jednego współczynnika widoku obliczysz współczynnik w przeciwnym kierunku i sprawdzisz wynik na bilansie energii.

## Teoria

Współczynnik widoku F₁₂ mówi, jaka część promieniowania opuszczającego powierzchnię 1 dociera bezpośrednio do powierzchni 2. F₂₁ jest liczony względem całej emisji powierzchni 2, więc na ogół nie ma tej samej wartości. Wymiana korzysta jednak z tej samej geometrii: **A₁F₁₂ = A₂F₂₁**, gdzie A oznacza pole. Iloczyn ma jednostkę m²; współczynnik widoku jest ułamkiem od 0 do 1.

Dla dwóch idealnie czarnych powierzchni moc netto od 1 do 2 to A₁F₁₂σ(T₁⁴ − T₂⁴), gdzie T podajemy w kelwinach, a σ ≈ 5,67 × 10⁻⁸ W/(m²·K⁴). Wynik dodatni oznacza przekaz energii netto od 1 do 2. To bilans tej pary, nie bilans całego otoczenia.

## Rozwiązany przykład

W modelu A₁ = 0,50 m², A₂ = 2,00 m² i F₁₂ = 0,80. Temperatury wynoszą 330 K i 300 K.

1. Wspólne pole wymiany wynosi 0,50 × 0,80 = 0,40 m².
2. F₂₁ = 0,40 / 2,00 = 0,20. Mała powierzchnia kieruje ku dużej 80% swojej emisji, ale duża ku małej tylko 20% swojej.
3. Moc netto pary wynosi około **85,26 W od 1 do 2**. Licząc od strony powierzchni 2, dostaniemy tyle samo co do wartości, ale ze znakiem minus, bo odwracamy różnicę temperatur do czwartej potęgi.

## Ćwiczenie samodzielne

Dwie idealnie czarne powierzchnie mają pola 0,60 m² i 1,50 m². Od mniejszej do większej dociera 50% jej emisji. Oblicz, jaki odsetek emisji od większej dociera do mniejszej, a następnie znajdź moc netto pary przy jednakowej temperaturze obu powierzchni 310 K. Czy brak wymiany netto oznacza, że powierzchnie nie promieniują?

## Odpowiedź i uzasadnienie

Pole wymiany wynosi 0,60 × 0,50 = 0,30 m². Od większej do mniejszej dociera **0,30 / 1,50 = 0,20**, czyli **20%** emisji większej. Moc netto wynosi **0 W**, bo różnica czwartych potęg temperatur jest zerowa. Obie powierzchnie emitują, a równe moce docierające do drugiej strony znoszą się w bilansie tej pary. Zrównanie obu współczynników do 0,50 dałoby różne pola wymiany: 0,30 m² i 0,75 m².

**Źródło:** [MIT Unified Engineering, §19.4: wymiana promieniowania między powierzchniami czarnymi](https://web.mit.edu/course/16/16.unified/www/SPRING/thermodynamics/notes/node137.html). Model do ćwiczeń rachunkowych; nie jest instrukcją zabiegu.

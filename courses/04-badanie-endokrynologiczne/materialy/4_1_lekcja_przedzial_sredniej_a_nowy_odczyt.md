# 4.1. Przedział dla średniej odpowiedzi a przedział dla nowego odczytu

## Cel
Po lekcji wybierzesz właściwy przedział dla średniej odpowiedzi metody albo dla pojedynczego przyszłego odczytu przy tym samym stężeniu kontrolnym.

## Teoria
Krzywa kalibracji może dobrze określać **średnią** odpowiedź przy zadanym stężeniu, mimo że pojedyncze odczyty są rozproszone. Przedział ufności średniej uwzględnia niepewność oszacowania krzywej. Przedział predykcji jednego nowego odczytu uwzględnia dodatkowo rozrzut pojedynczego pomiaru. W prostym modelu liniowym z niezależnym i stałym rozrzutem, przy ustalonym stężeniu, składowe dodaje się jako wariancje: **SEₚᵣₑ𝒹 = √(SEₘₑₐₙ² + s²)**. SEₘₑₐₙ oznacza błąd standardowy dopasowanej średniej, a s odchylenie resztowe. Przy tym samym mnożniku przedział predykcji jest szerszy, jeśli s jest większe od zera. Oba przedziały dotyczą sygnału przy znanym stężeniu, nie odwrotnego przeliczania sygnału na stężenie.

## Rozwiązany przykład
Przy fikcyjnym stężeniu kontrolnym model przewiduje sygnał 10,0 jednostek. Dla średniej SEₘₑₐₙ = 0,20, a s = 0,60. Używamy dydaktycznego mnożnika 2 dla obu przedziałów. Przedział średniej to **9,60–10,40**. Dla pojedynczego odczytu szerokość od środka wynosi 2√(0,20² + 0,60²) ≈ 1,26, więc przedział to około **8,74–11,26**. Nowy odczyt 10,8 leży poza przedziałem średniej, ale wewnątrz przedziału predykcji. Nie stanowi sam w sobie dowodu błędu metody.

## Ćwiczenie samodzielne
Drugi symulator przewiduje średni sygnał 20,0 jednostek. Podaje SEₘₑₐₙ = 0,15 i s = 0,40. Użyj mnożnika 2. Oblicz oba przedziały i wskaż, który jest właściwy do porównania z nowym odczytem 20,6.

## Odpowiedź i uzasadnienie
Przedział średniej to **19,70–20,30**. Dla nowego odczytu półszerokość wynosi 2√(0,15² + 0,40²) ≈ 0,85, więc przedział to około **19,15–20,85**. Sygnał 20,6 porównujemy z drugim przedziałem. To ilustracja zmienności, a nie reguła akceptacji wyniku: w rzeczywistym raporcie mnożnik i założenia zależą od modelu, poziomu ufności i danych.

Źródło: [NIST/SEMATECH, Prediction](https://www.itl.nist.gov/div898/handbook/pmd/section1/pmd132.htm). Dane są fikcyjne; karta nie ustanawia laboratoryjnego progu kontrolnego.

# Moduł 49. Nierówne strumienie po dwóch stronach ekranu: gdzie trafia energia?

**Cel:** z różnicy dwóch strumieni obliczysz przyrost energii i zmianę temperatury modelowej osłony. To zadanie o bilansie energii na fikcyjnych danych, bez zabiegów cieplnych lub zaleceń klinicznych.

## Teoria

Przyjmijmy płaski ekran, którego obie strony mają tę samą powierzchnię, a temperatura jest w każdej chwili w przybliżeniu jednakowa w całym materiale. Do ekranu wpada strumień ciepła q₁, a z ekranu odpływa q₂. Oba są podane w W/m² jako wartości dodatnie w opisanych kierunkach. Zakładamy brak strat bokiem i brak wewnętrznego źródła energii.

Jeżeli q₁ > q₂, różnica zwiększa energię ekranu; jeżeli q₁ < q₂, ekran oddaje część zgromadzonej energii. W przedziale czasu Δt przyrost na jednostkę powierzchni to (q₁ − q₂) × Δt, o ile strumienie są stałe lub użyjemy ich średnich z tego przedziału. Dzieląc ten wynik przez powierzchniową pojemność cieplną Cₐ w J/(m²·K), dostajemy zmianę temperatury w K. W prawdziwym stanie ustalonym, w tym modelu bez bocznego odpływu, oba strumienie są równe. Równość w jednej chwili nie dowodzi jednak ustalenia całego przebiegu.

## Rozwiązany przykład

W ciągu 60 s średni dopływ wynosi 25 W/m², odpływ 15 W/m², a Cₐ = 1200 J/(m²·K). Ekran zyskuje (25 − 15) × 60 = 600 J/m². Jego temperatura rośnie o 600/1200 = **0,50 K**. Różnica strumieni nie jest tu stratą na boku: model nie przewiduje takiej drogi wymiany.

## Zadanie

Ekran ma Cₐ = 800 J/(m²·K). Przez pierwsze 40 s średnie wynoszą q₁ = 24 i q₂ = 16 W/m². Przez kolejne 20 s średnie wynoszą q₁ = 15 i q₂ = 19 W/m². Oblicz zmianę energii i temperatury w każdym przedziale oraz łączną zmianę po minucie. Czy drugi przedział kasuje całe wcześniejsze ogrzanie?

## Odpowiedź i uzasadnienie

- Pierwsze 40 s: +320 J/m² i +0,40 K.
- Kolejne 20 s: −80 J/m² i −0,10 K.
- Po minucie: +240 J/m² i **+0,30 K**. Drugi przedział nie kasuje całego ogrzania, bo odebrana energia jest mniejsza niż energia poprzednio zgromadzona. Prosta średnia z dwóch strumieni netto bez uwzględnienia różnej długości przedziałów dałaby błędny wynik.

Źródło bilansu i założenia jednej temperatury: [MIT 2.005, §6.7.2, model skupionej pojemności cieplnej](https://web.mit.edu/snively/www/2_005%20Coursenotes-1.pdf#page=254).

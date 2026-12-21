# 4.1. Różnica pomiarów: najpierw sprowadź niepewności do tej samej postaci

**Cel:** obliczyć niepewność różnicy dwóch fikcyjnych odczytów, których raporty używają różnych współczynników rozszerzenia.

## Teoria

Niepewność rozszerzona `U` jest iloczynem niepewności standardowej `u` i współczynnika `k`. Jeżeli dwa raporty używają innych `k`, ich wartości `U` nie przedstawiają tej samej skali. Aby policzyć niepewność różnicy, najpierw odtwórz `u₁ = U₁/k₁` oraz `u₂ = U₂/k₂`. Dla nieskorelowanych błędów i zgodnych jednostek `u_r = √(u₁² + u₂²)`. Dopiero potem, jeśli ćwiczenie jawnie podaje nowy `k_r`, wyznacz `U_r = k_r × u_r`. Przy wspólnym źródle niepewności brak korelacji nie jest automatyczny; powyższy uproszczony wzór może nie pasować.

## Rozwiązany przykład

W fikcyjnym raporcie A wynik to 57, `U = 6` przy `k = 2`. W B wynik to 50, `U = 8` przy `k = 4`. Różnica wynosi 7 jednostek. Niepewności standardowe to 3 i 2, więc dla różnicy **u_r ≈ 3,61**. Przy jawnie przyjętym `k_r = 2` otrzymujemy **U_r ≈ 7,21**. Liczba 10 z `√(6² + 8²)` wynikałaby z połączenia dwóch rozszerzonych wartości o różnych współczynnikach.

## Zadanie

Karta C podaje 46 jednostek i `U = 4` przy `k = 2`; karta D podaje 40 jednostek i `U = 12` przy `k = 3`. Załóż brak korelacji i użyj `k_r = 2` dla wyniku różnicy.

1. Oblicz `u` dla obu kart oraz różnicę wyników.
2. Oblicz `u_r` i `U_r`, zapisując oba wyniki z oznaczeniami.
3. Co można zgłosić, jeśli metadane D nadal podają `U = 12`, ale nie podają `k`?

## Odpowiedź i uzasadnienie

1. **u_C = 2**, **u_D = 4** jednostki i różnica **6** jednostek.
2. **u_r = √20 ≈ 4,47** jednostki, a **U_r ≈ 8,94** przy `k_r = 2`. Kwadraty odnoszą się do składowych standardowych; współczynnik rozszerzenia stosujemy na końcu.
3. Samą różnicę **6** nadal można obliczyć. Z podanych danych nie odtworzysz standardowego `u_D` ani niepewności różnicy tą metodą; poproś o `k` albo `u_D`, zamiast przyjmować domyślną wartość.

Fikcyjne wielkości nie są progiem klinicznym. Z samego `k = 2` bez znajomości modelu nie wnioskuj o dokładnym prawdopodobieństwie pokrycia. Źródła: [NIST TN 1297, łączenie niepewności standardowych](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty) i [niepewność rozszerzona](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty).

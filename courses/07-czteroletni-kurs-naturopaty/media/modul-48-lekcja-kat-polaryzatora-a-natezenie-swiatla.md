# Moduł 48. Który kąt decyduje o natężeniu światła za filtrem?

**Cel:** obliczysz natężenie za dwoma idealnymi polaryzatorami, porównując na każdym kroku kierunek padającego światła z osią kolejnego filtra. To papierowy model fal, nie instrukcja naświetlania ani porada terapeutyczna.

## Teoria

Polaryzacja światła liniowego oznacza tu określony kierunek drgań pola elektrycznego. Idealny polaryzator przepuszcza składową zgodną ze swoją osią. Jeśli padające światło jest już spolaryzowane liniowo, prawo Malusa daje `I = I₀ × cos²(θ)`, gdzie `θ` jest kątem między kierunkiem polaryzacji padającego światła a osią filtra. Za filtrem polaryzacja jest zgodna z jego osią, więc dla następnego filtra trzeba obliczyć nowy kąt i zacząć od nowego natężenia.

## Rozwiązany przykład

Na kartce narysuj światło o polaryzacji 0° i natężeniu 120 jednostek. Jeden filtr ustawiony na 90° w idealnym modelu nic nie przepuszcza. Teraz na rysunku dodaj przed nim filtr 45°. Za pierwszym filtrem pozostaje `120 × 1/2 = 60`. Między osią pierwszego i drugiego filtra jest znów 45°, dlatego za drugim pozostaje `60 × 1/2 = 30`. Środkowy filtr nie dodaje światła: zmienia kierunek polaryzacji części, która przechodzi.

## Samodzielna praktyka

Początkowe natężenie nadal wynosi 120, polaryzacja 0°. Zamiast filtra 45° użyj w rysunku filtra 60°, a za nim zostaw filtr 90°. Oblicz natężenie za każdym filtrem i wskaż, dlaczego na drugim kroku nie podstawiasz kąta 90°. Możesz użyć wartości `cos²(60°) = 1/4` i `cos²(30°) = 3/4`.

### Odpowiedź i uzasadnienie

Pierwszy kąt to 60°, więc `120 × 1/4 = 30`. Światło między filtrami ma polaryzację 60°, a drugi filtr oś 90°. Drugi kąt to zatem 30°, a wynik `30 × 3/4 = 22,5`. Oś 90° opisuje ustawienie drugiego filtra względem początkowej osi odniesienia, nie jego kąt względem światła, które rzeczywiście na niego pada.

Źródło: [OpenStax, Fizyka dla szkół wyższych, tom 3, §1.7: Polaryzacja](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-3/pages/1-7-polaryzacja).

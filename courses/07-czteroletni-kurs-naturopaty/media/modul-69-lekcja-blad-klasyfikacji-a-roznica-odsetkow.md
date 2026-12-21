# Moduł 69. Błędy klasyfikacji mogą zmniejszyć widoczną różnicę między grupami

**Cel:** Policzysz, jak dwa rodzaje błędu klasyfikacji wpływają na odsetek dodatnich etykiet w dwóch fikcyjnych grupach.

## Teoria

Odsetek etykiet dodatnich składa się z trafnych oznaczeń wśród rekordów rzeczywiście mających cechę oraz z błędnych oznaczeń wśród rekordów bez niej. W prostym modelu, jeśli p to rzeczywisty udział cechy, czułość to udział poprawnie oznaczonych rekordów z cechą, a swoistość to udział poprawnie oznaczonych rekordów bez cechy, oczekiwany odsetek etykiet dodatnich to **czułość × p + (1 − swoistość) × (1 − p)**. Przy wspólnych parametrach klasyfikacji i ich sumie między 1 a 2 różnica odsetków się zmniejsza, ale kierunek różnicy nie zmienia się. Gdy parametry różnią się między grupami, ten prosty wniosek nie obowiązuje.

## Rozwiązany przykład

W dwóch fikcyjnych zestawach po 100 kart cecha występuje odpowiednio w 20 i 40. Kontroler wykrywa 80% kart z cechą i poprawnie pomija 90% kart bez cechy. Na kartach z pierwszego zestawu oczekujemy **16 trafnych i 8 błędnych etykiet dodatnich**, razem 24%. W drugim **32 i 6**, razem 38%. Różnica rzeczywista to 20 punktów procentowych, a różnica oczekiwanych etykiet to 14 punktów.

## Zadanie samodzielne

Dwa fikcyjne zestawy mają po 200 kart, z cechą w 20 i 100 kartach. Kontroler ma w obu czułość 70% i swoistość 80%. Policz oczekiwaną liczbę i odsetek etykiet dodatnich w obu zestawach. Porównaj różnice względem prawdziwych odsetków. Czy ta sama zależność musi zachodzić, jeśli jeden zestaw ocenia inny kontroler?

### Odpowiedź i uzasadnienie

Pierwszy zestaw: **14 + 36 = 50** dodatnich etykiet, czyli **25%**. Drugi: **70 + 20 = 90**, czyli **45%**. Prawdziwe odsetki 10% i 50% różnią się o 40 punktów, widoczne etykiety o 20 punktów. Jeśli drugi kontroler ma inne parametry, przestaje obowiązywać założenie o wspólnej czułości i swoistości. Same etykiety nie rozstrzygają wtedy nawet tego, która grupa częściej ma cechę.

Źródło zależności między częstością cechy i częstością dodatnich klasyfikacji: [Rogan i Gladen, Estimating prevalence from the results of a screening test](https://pubmed.ncbi.nlm.nih.gov/623091/). Przykłady to karty szkoleniowe, nie badania osób i nie porada dotycząca badań przesiewowych.

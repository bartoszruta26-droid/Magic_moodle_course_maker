# 7.1. Ten sam opór w jednym punkcie nie oznacza tej samej krzywej

**Cel:** rozróżnij iloraz spadku ciśnienia i przepływu od zmiany ciśnienia na jednostkę dodatkowego przepływu w fikcyjnym modelu.

## Teoria

Przy oporze liniowym wykres spadku ciśnienia względem przepływu jest prostą przez zero: podwojenie przepływu podwaja spadek ciśnienia. Jeżeli w modelu pojawia się też składnik kwadratowy, oba nie muszą rosnąć proporcjonalnie. Dla przepływu dodatniego zapisujemy `ΔP = a × Q + b × Q²`. Iloraz `ΔP/Q` opisuje jeden punkt względem zera. Iloraz przyrostów `(ΔP₂ − ΔP₁)/(Q₂ − Q₁)` opisuje średnie nachylenie między dwoma punktami. W modelu liniowym są równe; w nieliniowym mogą się różnić.

## Rozwiązany przykład

Wszystkie liczby są w jednostkach umownych. Model A daje `ΔP = 6Q`, model B daje `ΔP = 4Q + 2Q²`. Przy `Q = 1` oba dają `ΔP = 6`. Przy `Q = 2` spadek wynosi odpowiednio 12 i 16. Dla modelu B przy `Q = 2` iloraz względem zera wynosi 16/2 = 8, a nachylenie od `Q = 1` do `Q = 2` to (16 − 6)/(2 − 1) = 10. Te dwie liczby odpowiadają na różne pytania, choć mają te same jednostki.

## Samodzielna praktyka

Fikcyjna karta podaje przy `Q = 1` spadek 5, przy `Q = 2` spadek 14, a przy `Q = 3` spadek 27. Policz iloraz względem zera dla drugiego punktu i średnie nachylenie od drugiego do trzeciego punktu. Czy przeliczenie proporcjonalne z pierwszego punktu poprawnie przewiduje trzeci? Czy z tych trzech punktów da się rozpoznać przyczynę fizyczną albo chorobę?

### Odpowiedź i uzasadnienie

Iloraz dla drugiego punktu to 14/2 = 7; średnie nachylenie od drugiego do trzeciego to (27 − 14)/(3 − 2) = 13. Proporcja z pierwszego punktu dałaby 15 zamiast 27, więc nie pasuje do tych danych. Sam kształt krzywej nie rozstrzyga mechanizmu ani rozpoznania. Rozważamy jedynie wartości wygenerowane do ćwiczenia, nie wyniki osoby ani parametry urządzenia klinicznego.

Źródło postaci modelu: [badanie laboratoryjne zależności ciśnienie–przepływ i dopasowania równania Rohrera, Intensive Care Medicine Experimental](https://link.springer.com/article/10.1186/s40635-025-00846-5#Sec8). Fikcyjne współczynniki i wartości nie pochodzą z tego badania.

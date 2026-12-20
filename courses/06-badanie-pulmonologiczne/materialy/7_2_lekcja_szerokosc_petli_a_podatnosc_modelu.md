# 7.2. Szersza pętla ciśnienie–objętość nie musi oznaczać mniejszej podatności

**Cel:** w papierowym modelu odróżnić nachylenie związane ze sprężystością od odstępu między dwiema liniami wynikającego z przepływu.

## Teoria

W prostym liniowym modelu komory zapisujemy `P = E × V + R × Q`, gdzie `E` to sprężystość w sensie elastancji, `R` opór, a `Q` przepływ ze znakiem. Podatność w tym modelu jest odwrotnością `E`. `P` i `V` podajemy względem umownego poziomu, a dwie części cyklu mają stałe przepływy `+q` i `−q`, z tą samą dodatnią wartością `q`. Nachylenie obu linii na wykresie P względem V wynosi `E`, a **różnica ciśnień przy tej samej objętości** wynosi `2Rq`. Pole zamknięte między liniami to `2Rq × ΔV` i odpowiada energii rozproszonej w tym modelu w pełnym cyklu. Zmiana przepływu może więc zmienić pole bez zmiany podatności.

## Rozwiązany przykład

W fikcyjnej komorze `E = 4`, `R = 1`, zakres objętości to 0–2 jednostki. Przy `q = 1` i objętości 1 ciśnienia obu gałęzi wynoszą 5 i 3, a pole wynosi `2 × 1 × 1 × 2 = 4`. Przy `q = 2` ciśnienia przy tej samej objętości wynoszą 6 i 2, a pole to 8. Nachylenie obu linii nadal wynosi 4. Większe pole nie wynika tu z niższej podatności.

## Zadanie

Druga komora ma `E = 3`, `R = 2` i zakres objętości 0–3 jednostki. Porównaj `q = 0,5` i `q = 1,5`.

1. Oblicz w każdym wariancie różnicę ciśnień przy tej samej objętości i pole pętli.
2. Czy zmieniła się podatność?
3. Czy samo pole wystarcza do rozstrzygnięcia, że zwiększył się opór, jeśli nie znasz przepływu?

## Odpowiedź i uzasadnienie

1. Dla `q = 0,5` różnica to **2**, a pole **6**. Dla `q = 1,5` różnica to **6**, a pole **18**.
2. Nie. W obu wariantach `E = 3`, więc podatność pozostaje `1/3` w jednostkach modelu.
3. Nie. Pole zależy od iloczynu oporu, bezwzględnego przepływu i zakresu objętości, więc większe pole może wynikać z różnych zmian. Tutaj zmieniono tylko przepływ.

Model dydaktyczny nie obejmuje wszystkich zjawisk w rzeczywistych płucach: także właściwości tkanek mogą wpływać na pętlę. Nie używamy jej pola do rozpoznania ani do ustalania ustawień urządzenia. Źródło równania i interpretacji pętli: [Lung Parenchymal Mechanics in Health and Disease](https://doi.org/10.1152/physrev.00019.2007), *Physiological Reviews*.

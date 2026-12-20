# Moduł 10. Dwie rurki w szeregu: ten sam przepływ, różne spadki ciśnienia

**Cel:** obliczyć, jak rozkłada się spadek ciśnienia między dwoma odcinkami modelowego przewodu, i odróżnić ten podział od podziału przepływu.

## Teoria

W ustalonym przepływie przez dwie rurki połączone jedna za drugą, bez dodatkowego dopływu, odpływu ani magazynowania, przez oba odcinki płynie w jednostce czasu ta sama objętość płynu. W modelu, w którym spadek ciśnienia jest proporcjonalny do przepływu, dla każdego odcinka `Δp = Q × R`. Jeżeli odcinki mają różne opory, różne są ich spadki ciśnienia, choć przepływ jest wspólny. Spadki dodają się, więc całkowity opór modelu wynosi `R₁ + R₂`.

Bierzemy pod uwagę tylko opory odcinków. Pomijamy straty w złączu, pulsowanie i odkształcenia ścian. To model papierowy, nie obliczenie przepływu w organizmie.

## Przykład rozwiązany

Rurki mają opory **2** i **4 kPa·s/ml**. Spadek ciśnienia na całości wynosi **12 kPa**. Całkowity opór to 6 kPa·s/ml, więc przepływ wynosi **2 ml/s** w obu rurkach. Spadki wynoszą odpowiednio **4 kPa** i **8 kPa**. Z drugiej rurki nie wypływa dwa razy więcej płynu; przy tym samym przepływie ma ona dwa razy większy spadek ciśnienia.

## Zadanie do samodzielnego wykonania

Dwie rurki połączone szeregowo mają początkowo opory **3** i **5 kPa·s/ml**, a spadek ciśnienia na całości wynosi **24 kPa**.

1. Oblicz przepływ i spadek ciśnienia na każdej rurce.
2. Wymień w modelu drugą rurkę na odcinek o oporze **1 kPa·s/ml**. Nie zmieniaj całkowitego spadku ciśnienia. Oblicz ponownie przepływ i oba spadki.
3. Czy po wymianie spadek ciśnienia na pierwszej rurce wzrósł, mimo że jej opór pozostał ten sam? Uzasadnij.

## Odpowiedź i uzasadnienie

1. **3 ml/s** w każdej rurce, bo 24/(3+5) = 3. Spadki: **9 i 15 kPa**.
2. **6 ml/s** w każdej rurce, bo 24/(3+1) = 6. Spadki: **18 i 6 kPa**.
3. **Tak.** Przez pierwszą rurkę płynie teraz dwa razy większa objętość na sekundę. Przy niezmienionym oporze jej spadek wzrósł z 9 do 18 kPa. W obu wariantach suma spadków nadal wynosi 24 kPa.

**Źródło zależności `Q = Δp/R`:** [OpenStax, University Physics, 14.7: Viscosity and Turbulence](https://openstax.org/books/university-physics-volume-1/pages/14-7-viscosity-and-turbulence).

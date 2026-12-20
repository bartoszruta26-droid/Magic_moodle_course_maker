# 1.3. Przepływ krwi a przepływ osocza w bilansie sygnału

**Cel:** Dobierzesz przepływ do rodzaju stężenia i obliczysz, ile fikcyjnego znacznika ubywa między dopływem a odpływem.

## Teoria

Hematokryt to ułamek objętości krwi zajęty przez krwinki czerwone. W uproszczonym modelu pomijamy objętość pozostałych komórek, więc jeżeli hematokryt wynosi H, przepływ osocza to Q_krwi × (1 − H).

Stężenie podane na mililitr osocza mnożymy przez przepływ osocza, nie całej krwi. Gdy fikcyjny znacznik znajduje się wyłącznie w osoczu, możemy też przeliczyć jego stężenie na mililitr pełnej krwi, mnożąc je przez (1 − H), i dopiero wtedy użyć przepływu całej krwi. To dwa zapisy tego samego transportu, nie dwa składniki do zsumowania. Jeśli znacznik występuje także w krwinkach, ten prosty przelicznik stężenia już nie wystarcza.

## Rozwiązany przykład

W modelu przepływ krwi jest taki sam po obu stronach: 200 ml/min. Hematokryt też jest taki sam: 0,40. Na dopływie i odpływie stężenia znacznika w osoczu wynoszą odpowiednio 8 i 5 j./ml osocza.

1. Przepływ osocza: 200 × 0,60 = 120 ml/min.
2. Do modelu wpływa 120 × 8 = 960 j./min, a wypływa 120 × 5 = 600 j./min. Różnica to **360 j./min**.
3. Po przeliczeniu na pełną krew stężenia wynoszą 4,8 i 3 j./ml krwi. Różnica 200 × (4,8 − 3) daje to samo. Obliczenie 200 × (8 − 5) = 600 j./min miesza dwie różne podstawy objętości.

## Ćwiczenie samodzielne

Zostaw przepływ krwi 200 ml/min i stężenia w osoczu 8 oraz 5 j./ml. Zmień hematokryt po obu stronach na 0,25. Oblicz przepływ osocza i różnicę transportu dwiema metodami. Czy taka sama różnica stężeń w osoczu gwarantuje taki sam bilans jak w przykładzie?

## Odpowiedź i uzasadnienie

Przepływ osocza to 200 × 0,75 = 150 ml/min. Różnica transportu to **450 j./min**: 150 × (8 − 5). Po przeliczeniu na pełną krew stężenia wynoszą 6 i 3,75 j./ml, a 200 × (6 − 3,75) również daje 450 j./min. Różnica stężeń w osoczu nie zmieniła się, ale przepływa więcej osocza. Rachunek mówi, ile mniej wypłynęło, niż wpłynęło w modelu. Nie mówi, jaka część różnicy wynika z gromadzenia znacznika, a jaka z jego przemian.

**Źródła do teorii:** [Model objętości osocza i krwinek, American Journal of Physiology](https://doi.org/10.1152/ajpheart.1999.277.3.H1215); [bilans dopływu i odpływu, Journal of Clinical Investigation](https://www.jci.org/articles/view/104437). Liczby i znacznik są fikcyjne; to ćwiczenie rachunkowe, nie procedura kliniczna.

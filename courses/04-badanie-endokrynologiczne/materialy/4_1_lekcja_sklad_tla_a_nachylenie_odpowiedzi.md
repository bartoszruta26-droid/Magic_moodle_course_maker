# 4.1. Skład próbki a nachylenie odpowiedzi

**Cel:** odróżnić zmianę czułości odpowiedzi analitycznej od stałego przesunięcia sygnału i ustalić, czy wspólny sygnał oznacza wspólne stężenie.

## Teoria

Matryca to składniki próbki inne niż oznaczana substancja. Mogą wpływać na to, jak przyrząd odpowiada na tę samą ilość substancji. W prostym modelu liniowym `S = a·c + b` współczynnik `a` opisuje przyrost sygnału na jednostkę stężenia, a `b` jest sygnałem przy stężeniu zerowym. Odjęcie stałego tła koryguje `b`, ale nie wyrównuje różnych nachyleń. W realnej metodzie wpływ matrycy wymaga osobnego sprawdzenia; równania niżej to fikcyjna plansza, nie sposób przeliczania wyników pacjenta.

## Rozwiązany przykład

Na dwóch planszach tło jest zerowe. Dla A przyjęto `S = 3c`, dla B `S = 2c`. Przy stężeniu 4 A daje 12 jednostek sygnału, B daje 8. Odjęcie zera nie usuwa tej różnicy. Gdy na obu planszach pojawi się sygnał 12, odpowiada on stężeniu 4 na A i 6 na B.

## Zadanie samodzielne

Plansza C ma równanie `S = 4c + 1`, a D ma `S = 2c + 1`.

1. Oblicz sygnał przy stężeniu 3 w każdej planszy.
2. Jeśli oba sygnały wynoszą 9, oblicz dwa stężenia. Dlaczego po odjęciu wspólnego tła nadal trzeba rozróżniać plansze?
3. Czy z samego odczytu 9 można wybrać jeden wynik, jeśli nie wiadomo, której planszy użyto?

## Odpowiedź i uzasadnienie

1. C: **13**, D: **7** jednostek sygnału.
2. Po odjęciu 1 zostaje 8 jednostek sygnału. C: **2** jednostki stężenia, D: **4**. Odjęcie tła nie zmienia współczynników 4 i 2.
3. Nie. Ten sam odczyt ma dwa różne przeliczenia. Zapisujemy brak potrzebnej informacji zamiast przypisywać planszę na podstawie samego sygnału.

**Źródło:** [Eurachem, The Fitness for Purpose of Analytical Methods, wyd. 3, §5.2.3](https://www.eurachem.org/images/stories/Guides/pdf/MV_guide_3rd_ed_V1_EN.pdf#page=35).

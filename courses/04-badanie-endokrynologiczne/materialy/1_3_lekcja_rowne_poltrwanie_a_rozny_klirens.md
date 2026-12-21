# 1.3. Ten sam spadek stężenia, inna objętość i odpływ

**Cel:** wyjaśnić, dlaczego na podstawie samego półtrwania w uproszczonym modelu nie da się ustalić osobno objętości i klirensu.

## Teoria

Wyobraź sobie fikcyjny sygnał hormonalny jako ilość znacznika M równomiernie rozłożoną w jednym modelowym przedziale o stałej objętości V. Stężenie C = M/V. Nie dopływa nowy znacznik, a jego odpływ wynosi CL × C, gdzie CL to klirens wyrażony w litrach na minutę. Odpływ jest ilością na minutę, zaś ułamek aktualnej ilości usuwany w jednostce czasu opisuje stała k = CL/V. Półtrwanie wynosi ln(2)/k. Podwojenie obu wielkości, CL i V, nie zmienia k.

Wzór dotyczy tutaj modelu o stałej objętości i odpływie proporcjonalnym do stężenia. Nie oznacza, że rzeczywisty hormon zawsze zachowuje się w ten sposób. [Wyprowadzenie zależności CL, V i półtrwania w modelu kinetycznym, NCBI/PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4942076/#equ10).

## Rozwiązany przykład

| Model | V (l) | CL (l/min) | Początkowa ilość (j.u.) |
|---|---:|---:|---:|
| A | 2 | 0,5 | 12 |
| B | 4 | 1 | 24 |

W obu modelach początkowe stężenie to 6 j.u./l, a k wynosi 0,25/min. Po ok. 2,77 min stężenie w obu wyniesie 3 j.u./l. Jednak na początku odpływ w A to 0,5 × 6 = 3 j.u./min, a w B 1 × 6 = 6 j.u./min. W B odpływa dwa razy większa ilość, lecz też w tym modelu początkowo jest dwa razy więcej znacznika.

## Samodzielne zadanie

Model C ma V = 2 l i CL = 0,4 l/min. Model D ma V = 5 l i CL = 1 l/min. Oba zaczynają od stężenia 8 j.u./l.

1. Oblicz początkową ilość i początkowy odpływ w C i D.
2. Oblicz k i półtrwanie każdego modelu.
3. Czy na podstawie samych odczytów stężenia i czasu można rozstrzygnąć, który z tych dwóch modeli miał większy klirens? Wskaż jedną dodatkową informację, która pomogłaby w ramach modelu.

## Odpowiedź i uzasadnienie

1. C: 16 j.u. i 3,2 j.u./min. D: 40 j.u. i 8 j.u./min.
2. C: 0,4/2 = 0,2/min; D: 1/5 = 0,2/min. W obu półtrwanie ln(2)/0,2 ≈ 3,47 min.
3. Nie. Modele mają to samo stężenie początkowe i tę samą stałą zaniku, więc przewidują cały ten sam przebieg stężenia. Niezależna informacja o V pozwoliłaby wyliczyć CL = k × V. Sam pomiar półtrwania nie rozdziela obu wpływów.

Pracujemy na papierze, na fikcyjnych liczbach i bez danych pacjentów. Nie wyznaczamy dawki ani nie oceniamy pracy narządów z samego odczytu.

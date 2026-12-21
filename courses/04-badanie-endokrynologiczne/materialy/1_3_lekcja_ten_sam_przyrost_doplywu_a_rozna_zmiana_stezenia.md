# 1.3. Ten sam wzrost dopływu, różna zmiana stężenia

**Cel:** porównasz skutki takiej samej zmiany dopływu przy dwóch różnych punktach wyjścia w modelu usuwania z nasyceniem. Liczby są fikcyjne. Model służy wyłącznie do nauki bilansu, nie do interpretacji oznaczeń hormonalnych.

## Teoria

Do modelowego zbiornika o stałej objętości dopływa ilość S na jednostkę czasu. Przy stężeniu C usuwanie wynosi R(C) = M × C/(K + C), gdzie M to górna granica tempa usuwania, a K to stężenie, przy którym usuwanie osiąga połowę M. Stan ustalony wymaga S = R(C). Dla 0 ≤ S < M stężenie ustalone to C* = K × S/(M − S). Jeśli dopływ osiąga M, w tym modelu nie ma skończonego stanu ustalonego.

W pobliżu pułapu M dodatkowy wzrost stężenia daje coraz mniejszy przyrost usuwania. Aby zrównoważyć ten sam dodatkowy dopływ, potrzeba więc większej zmiany stężenia niż daleko od pułapu. To porównanie **stanów ustalonych**, nie odpowiedź na pytanie o czas przejścia między nimi.

## Rozwiązany przykład

Dla M = 10 i K = 2 rozważ dwa kroki dopływu.

| S przed → po | C* przed → po | Przyrost C* |
|---|---|---:|
| 2 → 3 | 0,50 → 6/7 ≈ 0,86 | ≈ 0,36 |
| 8 → 9 | 8 → 18 | 10 |

W obu wierszach dopływ rośnie o 1, ale po drugim kroku do pułapu pozostaje tylko 1 jednostka tempa usuwania. Sprawdzenie: dla C* = 18 mamy R = 10 × 18/(2 + 18) = 9.

## Zadanie

Dla M = 12 i K = 3 oblicz stężenia ustalone przed i po dla dopływu 3 → 4 oraz 9 → 10. Porównaj przyrosty. Czy z tych liczb można wywnioskować, po ilu minutach model osiągnie nowe stężenie?

## Odpowiedź i uzasadnienie

- 3 → 4: stężenie ustalone 1 → 1,5, przyrost 0,5.
- 9 → 10: stężenie ustalone 9 → 15, przyrost 6, czyli 12 razy większy pomimo identycznego kroku dopływu.
- Nie. Rachunek porównuje punkty, w których dopływ i usuwanie się równoważą. Nie mierzy czasu przejścia ani nie definiuje, jak blisko nowej równowagi trzeba się znaleźć, by uznać ją za osiągniętą.

Źródło formy równania nasycenia: [Howard, Biochemistry and Molecular Biology Education, 2023](https://doi.org/10.1002/bmb.21689). Bilans zbiornika i liczby są dydaktyczne, bez przypisania do konkretnego hormonu.

# 1.3. Ten sam poziom ustalony, różne tempo dochodzenia

[Wróć do programu](../course.md) · [Stały poziom a obrót](1_3_lekcja_staly_poziom_a_obrot.md)

**Cel:** W modelu obrotu sygnału obliczysz osobno poziom ustalony oraz tempo zbliżania się do niego.

## Teoria

Wyobraź sobie dobrze wymieszany pojemnik o stałej objętości. W jednej rundzie dopływa stała ilość s żetonów, a usuwany jest ułamek k zasobu **z początku** rundy. Nowy stan to **(1 − k) × poprzedni stan + s**. W stanie ustalonym usuwanie równoważy dopływ, więc **stan ustalony = s / k** dla k > 0. Zwiększenie s i k w tym samym stosunku zachowuje stan ustalony. Zmienia natomiast tempo: w każdej rundzie do wyrównania zostaje (1 − k) poprzedniej różnicy względem poziomu ustalonego.

## Rozwiązany przykład

Oba pojemniki zaczynają z wynikiem 0. W A dopływ wynosi 2, a usuwana część zasobu to 0,25. W B dopływ wynosi 4, a usuwana część to 0,50. Oba mają stan ustalony **8 żetonów**.

| Koniec rundy | A | B |
|---|---:|---:|
| 1 | 2 | 4 |
| 2 | 3,5 | 6 |
| 3 | 4,625 | 7 |

W B szybciej znika różnica do 8, choć oba pojemniki zmierzają do tej samej wartości. Model dopuszcza ułamki żetonów jako jednostki umowne.

## Ćwiczenie samodzielne

Zmień dane: pojemnik C otrzymuje 3 żetony na rundę, z ułamkiem usuwania 0,25, a D otrzymuje 6 żetonów, z ułamkiem 0,50. Oba zaczynają od zera. Oblicz stany ustalone i pierwsze dwa odczyty. Czy z identycznego odczytu po ustaleniu można zdecydować, w którym pojemniku obrót jest szybszy?

## Odpowiedź i uzasadnienie

Oba stany ustalone wynoszą **12**. Odczyty C to **3 i 5,25**, a D **6 i 9**. Z samej wartości 12 nie da się ustalić obrotu. W tym zadaniu znamy dopływy i ułamki: przy stanie 12 w każdej rundzie C uzupełnia 3 żetony, a D uzupełnia 6. Szybszy obrót rozpoznajemy z tych danych lub z przebiegu dojścia do poziomu, nie z samego końcowego poziomu.

**Źródło koncepcji bilansu i poziomu ustalonego:** [UC Berkeley, Introduction to Bioengineering: The One-Compartment Model](https://ucb-bioe.github.io/textbook/chapters/04_pharmacokinetics/02_compartment_models_1.html). Żetony w rundach to odrębny, dyskretny model dydaktyczny, nie parametry leku ani rzeczywistego hormonu.

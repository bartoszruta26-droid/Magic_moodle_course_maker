# 1.3. Ta sama para ułamków usuwania, inny wynik końcowy

**Cel:** obliczyć, kiedy zamiana kolejności dwóch etapów zmienia końcową ilość substancji w papierowym modelu pojedynczej komory.

## Teoria

Niech `r` oznacza **ułamek ilości pozostający** po usunięciu w danej rundzie. W rundzie obliczamy najpierw `r × X`, gdzie `X` to stan początkowy, a następnie dodajemy umowny dopływ `s`. Jeśli nie ma dopływu, różne ułamki pozostające w dwóch rundach po prostu się mnożą: ich kolejność nie zmienia końcowej ilości, choć może zmienić odczyt po pierwszej rundzie.

Jeśli między etapami coś dopływa, końcowa ilość to `r₂ × r₁ × X + r₂ × s₁ + s₂`. Pierwszy dopływ przechodzi przez drugi etap usuwania, a drugi dopływ następuje dopiero po nim. Dlatego nie wolno wnioskować o wyniku wyłącznie z iloczynu dwóch ułamków.

## Rozwiązany przykład

Na początku jest 10 jednostek. Po każdym etapie dodajemy po 4. W wariancie A ułamki pozostające to 0,5 i 0,8. W B zamieniamy kolejność.

- A: po pierwszej rundzie `10 × 0,5 + 4 = 9`, po drugiej `9 × 0,8 + 4 = 11,2`.
- B: po pierwszej rundzie `10 × 0,8 + 4 = 12`, po drugiej `12 × 0,5 + 4 = 10`.

Pierwotna pula kończy się na 4 jednostkach w obu wariantach. Różnicę daje wyłącznie to, że z pierwszego dopływu w A pozostaje 3,2, a w B 2. Drugi dopływ wynosi 4 w obu wariantach.

## Zadanie

Stan początkowy to 20 jednostek, a każdy dopływ wynosi 2. Wykonaj dwa przebiegi: 0,25 → 0,75 oraz 0,75 → 0,25.

1. Oblicz stan po każdej rundzie w obu przebiegach.
2. Jaka byłaby ilość końcowa w obu przebiegach, gdyby nie było dopływów?
3. Który dopływ i dlaczego odpowiada za różnicę między wynikami z pkt 1?

## Odpowiedź i uzasadnienie

1. Pierwszy przebieg: **7**, później **7,25** jednostki. Drugi: **17**, później **6,25**.
2. W obu pozostałoby **3,75 jednostki**, bo `20 × 0,25 × 0,75 = 3,75`.
3. Pierwszy dopływ zostawia odpowiednio **1,5** lub **0,5** jednostki po drugiej rundzie. Drugi jest dodawany po ostatnim usuwaniu, więc w obu wariantach pozostają z niego 2 jednostki.

To fikcyjna księgowość ilości, nie model dawkowania ani interpretacji wyniku hormonalnego. Źródło podstawy modelu bilansu: [Boyce i DiPrima, rozdział 3.2, Compartmental Analysis](https://www.ocf.berkeley.edu/~chiep/wp-content/uploads/2024/01/Differential-Equations-9th-Ed.pdf#page=116); równanie rund jest konstrukcją dydaktyczną z tego ćwiczenia.

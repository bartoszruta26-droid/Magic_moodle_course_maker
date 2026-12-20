# 1.3. Szybszy przepływ, mniejszy ułamek ekstrakcji

**Cel:** pokazać na modelu bilansu, jak mniejszy odsetek usuwanej substancji może oznaczać większą ilość usuwaną w ciągu minuty.

## Teoria

Wyobraź sobie jednolicie wymieszany zbiornik. W stałych warunkach dopływa i odpływa objętość Q litrów na minutę. Dopływ ma stężenie C₁, a odpływ C₂. Zbiornik usuwa substancję z szybkością **K × C₂**, gdzie K to stała modelu o jednostce l/min. Przyjmujemy, że nie ma innych źródeł, a ilość substancji w zbiorniku się nie zmienia.

Bilans jest prosty: **Q × C₁ = Q × C₂ + K × C₂**. Stąd **C₂ = Q × C₁/(Q + K)**, a ułamek ekstrakcji wynosi **(C₁ − C₂)/C₁ = K/(Q + K)** dla dodatniego C₁. Jeśli C₁ i K są stałe, przy szybszym przepływie maleje ułamek ekstrakcji, ale dopływa więcej substancji w każdej minucie.

## Przykład rozwiązany

Załóżmy C₁ = 12 j./l i K = 2 l/min:

| Q | Dopływ substancji | Ułamek ekstrakcji | Usuwana ilość na minutę |
|---|---:|---:|---:|
| 2 l/min | 24 j./min | 2/(2+2) = 50% | 12 j./min |
| 6 l/min | 72 j./min | 2/(6+2) = 25% | 18 j./min |

W drugim wariancie usuwana jest mniejsza część większego dopływu. Ułamek odpowiada na pytanie „jaka część?”, a szybkość usuwania na pytanie „ile na minutę?”.

## Zadanie samodzielne

Zmień parametry na C₁ = 10 j./l i K = 3 l/min. Porównaj Q = 2 i 6 l/min. Oblicz stężenie na odpływie, ułamek ekstrakcji i szybkość usuwania w obu wariantach. Czy kierunek zmiany odsetka jest taki sam jak kierunek zmiany szybkości usuwania?

### Odpowiedź i uzasadnienie

- **Q = 2:** C₂ = **4 j./l**; ekstrakcja **60%**; usuwanie **12 j./min**.
- **Q = 6:** C₂ = **6⅔ j./l**; ekstrakcja **33⅓%**; usuwanie **20 j./min**.
- **Nie.** Odsetek maleje, ale szybkość usuwania rośnie. Sprawdzenie bilansu w drugim wariancie: 60 j./min dopływa, 40 j./min odpływa, 20 j./min jest usuwane.

To analogia z literatury modeli klirensu. Parametry są fikcyjne; nie szacujemy klirensu konkretnego hormonu ani efektu interwencji.

**Źródło modelowe:** [Pang i Rowland, praca o modelu jednorodnie wymieszanego przedziału](https://pubmed.ncbi.nlm.nih.gov/599411/).

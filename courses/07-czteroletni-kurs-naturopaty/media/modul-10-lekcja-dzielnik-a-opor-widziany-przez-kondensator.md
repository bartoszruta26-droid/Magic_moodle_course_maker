# Moduł 10. Kondensator w dzielniku: napięcie końcowe i tempo ładowania

**Cel:** W modelu z dwoma rezystorami odróżnisz napięcie końcowe kondensatora od oporu, który decyduje o stałej czasowej.

## Teoria

Idealny dzielnik ma rezystor R₁ między źródłem i węzłem oraz R₂ między węzłem i punktem odniesienia. Kondensator C jest między tym samym węzłem a odniesieniem. Przy stałym źródle w stanie końcowym przez kondensator nie płynie prąd, więc jego napięcie wynosi **U źródła × R₂/(R₁ + R₂)**. Do obliczenia stałej czasowej używa się natomiast oporu widzianego z zacisków kondensatora: po zastąpieniu idealnego źródła napięcia w modelu połączeniem o zerowej różnicy potencjałów oba rezystory leżą równolegle. Ich opór zastępczy to **R₁R₂/(R₁ + R₂)**, a stała czasowa to ten opór razy C. Zastąpienie źródła to krok na schemacie matematycznym, nie czynność w rzeczywistym obwodzie.

## Rozwiązany przykład

Dla źródła 12 V, R₁ = 2 kΩ, R₂ = 2 kΩ i C = 1 μF napięcie końcowe to **6 V**. Opór od strony kondensatora wynosi 1 kΩ, więc stała czasowa to **1 ms**, nie 4 ms obliczone z sumy rezystorów.

## Zadanie samodzielne

W modelu A masz R₁ = 3 kΩ i R₂ = 6 kΩ. W modelu B R₁ = 1,5 kΩ i R₂ = 3 kΩ. W obu przypadkach źródło ma 12 V, a kondensator 1 μF. Policz napięcia końcowe i stałe czasowe. Czy równe napięcie końcowe oznacza takie samo tempo dochodzenia do niego?

### Odpowiedź i uzasadnienie

Oba modele osiągają **8 V**, bo stosunek R₂ do sumy rezystorów jest taki sam. Opór widziany przez kondensator to **2 kΩ w A** i **1 kΩ w B**, dlatego stałe czasowe to **2 ms i 1 ms**. Przy jednakowym napięciu początkowym B szybciej pokona tę samą część różnicy do napięcia końcowego.

Materiał dotyczy obliczeń na idealnym schemacie, nie podłączania sprzętu ani zastosowań medycznych.

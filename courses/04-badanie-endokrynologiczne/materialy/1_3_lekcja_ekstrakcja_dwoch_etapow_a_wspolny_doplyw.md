# 1.3. Dwa etapy ekstrakcji: odsetki mają różne podstawy

**Cel:** oblicz, jaka część fikcyjnej substancji pozostaje po jednym przejściu przez dwa etapy ustawione szeregowo.

## Teoria

Ułamek ekstrakcji opisuje część substancji usuwaną z **dopływu do danego etapu**. Jeśli odpływ z pierwszego etapu jest w całości dopływem do drugiego, drugi etap usuwa część tego, co pozostało po pierwszym. Nie działa drugi raz na początkowej ilości.

W prostym modelu, bez mieszania, nawrotu i dodatkowego źródła, po dwóch etapach pozostaje część `(1 − E₁) × (1 − E₂)` ilości początkowej. Od jedności odejmij tę część, aby otrzymać całkowity ułamek usunięty. To wynik bilansu dla zadanego modelu, nie reguła dla dowolnych narządów lub rzeczywistego krążenia.

## Rozwiązany przykład

Do modelu trafia 100 papierowych znaczników. Pierwszy etap usuwa 40% (40), więc przekazuje 60. Drugi usuwa 25% **z tych 60** (15), więc pozostaje 45. Łącznie usunięto 55%, nie 65%. Oba odsetki odnoszą się do innych dopływów.

## Zadanie

Przeprowadź papierową symulację z 80 znacznikami. Etap A usuwa 25% swojego dopływu, a B usuwa 50% swojego dopływu. Ustal, ile usuwa każdy etap, ile zostaje na końcu i jaki to łączny odsetek usunięcia. Następnie odwróć kolejność, zachowując te same ułamki. Co zmieni się w liczbie znaczników usuniętych przez A i B, a co pozostanie bez zmiany?

## Odpowiedź i uzasadnienie

- **A → B:** A usuwa 20 z 80, B usuwa 30 z 60. Zostaje 30, usunięto 50 z 80, czyli **62,5%**.
- **B → A:** B usuwa 40 z 80, A usuwa 10 z 40. Znów zostaje 30, usunięto **62,5%**.

Zmieniają się ilości przypisane etapom, bo zmienia się ich dopływ. W tym modelu stałe ułamki pozostałości są mnożone, więc kolejność ich nie zmienia. Jeśli ułamek ekstrakcji zależy od stężenia, nie wolno zakładać, że przestawienie rzeczywistych etapów da taki sam wynik.

Kontekst modelowania narządowego: [Pang i Rowland, model przepływu i klirensu](https://pubmed.ncbi.nlm.nih.gov/599411/). Układ dwóch etapów i wszystkie liczby są fikcyjną symulacją, nie zaleceniem klinicznym.

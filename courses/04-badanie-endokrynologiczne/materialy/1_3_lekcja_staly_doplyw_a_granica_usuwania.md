# 1.3. Lekcja: stały dopływ nie zawsze daje stały poziom

**Cel:** sprawdzić, czy w uproszczonym modelu z ograniczoną szybkością usuwania istnieje skończony poziom ustalony.

## Teoria

W papierowym modelu o stałej objętości dopływ to S, a szybkość usuwania wynosi R(C) = M·C/(K+C). Parametr M jest górną granicą usuwania; K jest dodatnim stężeniem, przy którym usuwanie wynosi M/2. Poziom jest ustalony, gdy S = R(C). Po przekształceniu otrzymujemy **C = K·S/(M − S)**, o ile 0 < S < M. Przy S = M usuwanie nadal nie dorównuje dopływowi dla żadnego skończonego C. Przy S > M tym bardziej nie ma równowagi, a dopływ przewyższa usuwanie o więcej niż S − M. Nie wstawiamy S > M do ułamka, by otrzymać ujemne „stężenie ustalone”.

## Przykład rozwiązany

W fikcyjnym modelu M = 12 jednostek/min i K = 3 jednostki/L. Przy dopływie S = 6 jednostek/min równowaga wypada przy 3 × 6/(12 − 6) = **3 jednostkach/L**. Przy S = 9 równowaga wypada przy **9 jednostkach/L**. Zwiększenie dopływu o połowę potroiło poziom ustalony w tym konkretnym modelu. Przy S = 12 nie ma skończonej równowagi: nawet przy C = 9 usuwanie wynosi tylko 9.

## Zadanie do samodzielnego wykonania

Przyjmij M = 10 jednostek/min i K = 2 jednostki/L. Osobno rozważ S = 8, 10 i 11 jednostek/min. Dla każdego wariantu określ, czy istnieje skończony poziom ustalony. Dla S = 8 podaj go i sprawdź przez podstawienie; dla S = 11 podaj dolną granicę nadwyżki dopływu nad usuwaniem.

## Odpowiedź i uzasadnienie

- **S = 8:** C = 2 × 8/(10 − 8) = **8 jednostek/L**; kontrola: R(8) = 10 × 8/10 = 8 jednostek/min.
- **S = 10:** brak skończonej równowagi. Usuwanie zbliża się do 10, ale przy skończonym C pozostaje niższe.
- **S = 11:** brak równowagi. Dla każdego skończonego C nadwyżka jest **większa niż 1 jednostka/min**, a dla coraz większego C zbliża się do 1.

Źródła składników modelu: [UC Berkeley, bilans w modelu jednokomorowym](https://ucb-bioe.github.io/textbook/chapters/04_pharmacokinetics/02_compartment_models_1.html) oraz [Wagner i wsp., model eliminacji z nasyceniem](https://pubmed.ncbi.nlm.nih.gov/4020623/). Przekształcenie i liczby są dydaktyczne. Nie opisują konkretnego hormonu, stężenia pacjenta ani schematu leczenia.

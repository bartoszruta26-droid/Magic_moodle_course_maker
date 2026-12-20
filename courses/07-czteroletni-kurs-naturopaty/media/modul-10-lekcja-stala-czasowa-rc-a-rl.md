# Moduł 10. Dlaczego większy opór inaczej zmienia czas w RC i RL?

**Cel:** obliczysz stałe czasowe prostych obwodów szeregowych RC i RL i odróżnisz szybkość dojścia do wartości końcowej od tej wartości.

## Teoria

Po włączeniu stałego napięcia niezależne, idealizowane obwody szeregowe nie osiągają od razu stanu ustalonego. W **RC** przyglądamy się napięciu na kondensatorze; stała czasowa to **τ = R·C**, gdzie C to pojemność. W **RL** przyglądamy się prądowi przez cewkę; stała czasowa to **τ = L/R**, gdzie L to indukcyjność. Przy starcie od zera po czasie τ dana wielkość osiąga około **63% własnej wartości końcowej**. Przy stałym C większy opór wydłuża τ w RC; przy stałym L większy opór skraca τ w RL. W RL większy opór jednocześnie zmniejsza prąd końcowy U/R, więc krótsze τ nie oznacza większego prądu.

## Rozwiązany przykład

W dwóch niezależnych modelach zmieniamy R z 10 Ω na 20 Ω. W modelu RC pojemność wynosi 100 µF, a w RL indukcyjność wynosi 10 mH.

| Obwód | Stała dla 10 Ω | Stała dla 20 Ω |
|---|---:|---:|
| RC | 10 × 0,0001 s = 1 ms | 20 × 0,0001 s = 2 ms |
| RL | 0,010 / 10 s = 1 ms | 0,010 / 20 s = 0,5 ms |

Początkowo oba modele mają tę samą stałą czasową. Po zmianie R różnią się czterokrotnie, mimo że w obu opór zwiększono tak samo.

## Zrób samodzielnie

W obwodzie RL z L = 20 mH i idealnym źródłem U = 2 V podwajasz R z 20 Ω do 40 Ω. Oblicz nową i wcześniejszą stałą czasową oraz oba prądy końcowe. Czy układ o krótszej stałej osiąga po jednej własnej stałej większy prąd?

### Odpowiedź i uzasadnienie

τ maleje z **1 ms do 0,5 ms**. Prąd końcowy maleje z **100 mA do 50 mA**. Po jednej własnej stałej jest to odpowiednio około **63 mA** i **32 mA**. Szybsze dojście do tego samego **ułamka** nie oznacza większej wartości bezwzględnej.

Ćwiczenie jest rachunkowe: bez budowania obwodu lub stosowania go do ciała. Źródło: [OpenStax, Fizyka dla szkół wyższych, Obwody RL](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-2/pages/14-4-obwody-rl).

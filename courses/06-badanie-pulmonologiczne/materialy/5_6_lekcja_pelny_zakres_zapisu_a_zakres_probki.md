# 5.6. Pełny zakres zapisu a pełny zakres użyty w obrazie

**Cel:** Na podstawie wartości skrajnych odróżnisz okno zachowujące całą możliwą skalę od okna rozciągającego tylko wartości faktycznie zapisane.

## Teoria

Syntetyczny, 8-bitowy zapis bez znaku może przyjmować liczby od 0 do 255, ale konkretny obraz nie musi zawierać wszystkich wartości ani obu skrajnych liczb. W domyślnej funkcji DICOM `LINEAR` dla całkowitych odczytów, bez wcześniejszego przeskalowania w tym przykładzie, zakres od a do b włącznie można wybrać przez **C = (a + b + 1)/2** oraz **W = b − a + 1**. Przy wyjściu 0–255 okno dla pełnej skali 0–255 zachowuje wartość wejściową. Okno dla węższego zakresu faktycznych danych może rozciągnąć tylko ten zakres do wyjściowego 0–255.

## Rozwiązany przykład

W fikcyjnym obrazie zapis 8-bitowy dopuszcza 0–255, lecz występują tylko liczby z zakresu 64–191. Pełna możliwa skala daje C = 128 i W = 256, więc 64 i 191 wyświetlą się jako 64 i 191 na przyjętej skali wyjścia. Okno dla faktycznego zakresu ma **ten sam C = 128**, ale **W = 128**. Te same dwie wartości staną się odpowiednio 0 i 255. Zmieniło się odwzorowanie, nie zapisane piksele.

## Zadanie samodzielne

W drugim fikcyjnym obrazie najniższa zapisana wartość to 16, a najwyższa 95. Ile wynoszą C i W dla faktycznego zakresu i dla całego możliwego zakresu 8-bitowego? Co stanie się z wartościami 16 i 95 w obu widokach?

### Odpowiedź i uzasadnienie

Zakres rzeczywisty daje **C = 56 i W = 80**: odwzorowuje 16 na 0 i 95 na 255. Zakres możliwy daje **C = 128 i W = 256**: 16 pozostaje 16, a 95 pozostaje 95 na skali wyjściowej tego modelu. Żaden wynik nie dowodzi zmiany danych ani tkanek. Rozciągnięcie zakresu danych jest innym wyborem niż zachowanie całej skali rejestracji.

Źródło: [DICOM PS3.3, VOI LUT Module, uwagi 4 i 7](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.11.2.html#sect_C.11.2.1.2.1). Przykładowe liczby nie pochodzą z badania pacjenta i nie służą do rozpoznania.

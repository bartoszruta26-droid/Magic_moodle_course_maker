# 7.3. Brak wentylacji to nie to samo co brak perfuzji

**Cel:** w papierowym modelu odróżnić pole z przepływem krwi bez wentylacji od pola z wentylacją bez przepływu krwi i rozpoznać, kiedy brakuje danych.

## Teoria

Wentylacja (V) opisuje dopływ powietrza, perfuzja (Q) przepływ krwi. Gdy w danym polu **V = 0, ale Q > 0**, krew płynie przez niewentylowany obszar. To model **przecieku płucnego**; V/Q = 0. Gdy **V > 0, ale Q = 0**, powietrze dociera do obszaru, przez który krew nie płynie. To model **pęcherzykowej przestrzeni martwej**; dzielenie przez zero nie daje liczbowego wyniku. Nie jest to opis całej przestrzeni martwej układu oddechowego. Zobacz też [lekcję o dopasowaniu i sumach](7_3_lekcja_suma_a_dopasowanie_wentylacji_i_perfuzji.md).

## Rozwiązany przykład

W polu A zapisano 0 niebieskich żetonów powietrza i 4 czerwone żetony krwi. Iloraz 0/4 = 0, więc to pierwszy model. W polu B zapisano 4 niebieskie żetony i 0 czerwonych. To drugi model: 4/0 nie jest zerem. W obu polach brakuje jednego składnika wymiany, ale w każdym innego.

## Zrób samodzielnie

| Pole | V: powietrze | Q: krew |
| --- | ---: | ---: |
| C | 0 | 3 |
| D | 3 | 0 |
| E | 3 | 3 |
| F | brak zapisu | 3 |
| G | 0 | 0 |

Wskaż pola odpowiadające obu modelom, oblicz ilorazy tylko tam, gdzie są określone, i wyjaśnij różnicę między F a G.

## Odpowiedź i uzasadnienie

- **C:** 0/3 = 0; przez niewentylowane pole płynie krew.
- **D:** 3/0 nie jest określone liczbowo; pole jest wentylowane bez perfuzji.
- **E:** 3/3 = 1; oba składniki są obecne. To tylko proporcja żetonów, nie ocena wymiany gazowej.
- **F:** nie znamy licznika. Nie wolno wpisać zera ani przypisać modelu przecieku.
- **G:** oba zera są zapisane, ale 0/0 nadal nie jest określone. Nie ma ani przepływającej krwi, ani dopływającego powietrza, więc to nie jest żaden z dwóch opisanych przypadków.

To modele z umownymi jednostkami, nie progi ani reguły rozpoznawania przyczyny. Interpretacja rzeczywistych badań wymaga oceny przez wykwalifikowany zespół.

[Program: moduł 7.3](../course.md) · [Wagner i wsp., pierwotne badanie rozkładu V/Q](https://pubmed.ncbi.nlm.nih.gov/4601004/) · [Roca i Wagner, ujęcie stanów brzegowych w pomiarze V/Q](https://thorax.bmj.com/content/thoraxjnl/49/8/815.full.pdf#page=4).

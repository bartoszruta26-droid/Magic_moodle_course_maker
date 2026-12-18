# 5.4. Ta sama średnia HU nie oznacza tego samego rozrzutu

**Cel:** odróżnić przeciętną wartość pola od różnic między jego pikselami. Uzupełnienie [rozdziału 5.4](../5_4_tomografia_komputerowa_tk_w_endokrynologii.md). Używamy czterech liczb z papierowego modelu, nie obrazów pacjentów ani parametrów aparatu.

## Teoria

Średnia HU mówi, jaki jest przeciętny odczyt w zaznaczonym obszarze. Nie mówi, czy piksele mają wartości bliskie sobie ani jak są rozmieszczone. W kontroli jakości TK średnią i szum ocenia się osobno; w jednorodnym obszarze fantomu szum opisuje m.in. odchylenie standardowe liczb HU. [IAEA, Quality Assurance Programme for Computed Tomography](https://www-pub.iaea.org/MTCD/Publications/PDF/Pub1557_web.pdf#page=104). W ćwiczeniu używamy prostego **rozstępu**, czyli maksimum minus minimum. Nie jest on pomiarem szumu klinicznego i nie pozwala ustalić przyczyny zróżnicowania.

## Rozwiązany przykład

Pole A: 9, 10, 10, 11 HU. Pole B: 6, 8, 12, 14 HU. Oba mają średnią **10 HU**, ale rozstępy wynoszą **2 HU** i **8 HU**. Zdanie „oba mają podobną średnią” nie uprawnia do powiedzenia, że wyglądają tak samo.

## Ćwiczenie samodzielne

Zapisz w siatkach 2 × 2 podane wiersze.

| Pole | Górny wiersz [HU] | Dolny wiersz [HU] |
|---|---|---|
| C | 18, 18 | 22, 22 |
| D | 18, 22 | 22, 18 |
| E | 19, 20 | 20, brak |

1. Oblicz średnią i rozstęp dla C i D. Czym różnią się układy przestrzenne?
2. Czy można tak samo policzyć średnią pełnego pola E? Jak poprawnie podpisać liczbę wyliczoną z trzech dostępnych pikseli?
3. Czy z identycznego rozstępu C i D możesz wywnioskować, że przyczyna zróżnicowania jest taka sama?

## Odpowiedź i uzasadnienie

1. **C i D: średnia 20 HU, rozstęp 4 HU.** W C niższe wartości tworzą jeden rząd, w D leżą po przekątnej. Takie same podsumowania liczbowe nie opisują położenia pikseli.
2. **Nie** dla pełnego pola. Można podać „średnia trzech dostępnych pikseli, 59/3 ≈ 19,67 HU”, nie zastępując brakującego piksela zerem.
3. **Nie.** Rozstęp nie rozróżnia przypadkowych odchyleń od wzoru przestrzennego ani nie ustala przyczyny. To zadanie o odczycie danych, nie o interpretacji tkanki.

# 5.5. Częstotliwość MR, obrazowane jądro i pole magnesu

**Cel:** rozróżnić trzy pola klasycznego DICOM MR Image i oddzielić oszacowanie fizyczne od wartości zapisanej w metadanych.

## Teoria

| Pole DICOM MR Image | Co opisuje |
|---|---|
| Imaging Frequency (0018,0084) | Częstotliwość precesji obrazowanego jądra, w MHz. |
| Imaged Nucleus (0018,0085) | Rodzaj jądra, np. proton wodoru `1H` albo `31P`. |
| Magnetic Field Strength (0018,0087) | Nominalne pole magnesu, w teslach (T). |

W klasycznym module MR Image wszystkie trzy pola mają Type 3, czyli są opcjonalne. Brak pola nie oznacza zera i sam nie potwierdza wartości pozostałych pól. W uproszczonym modelu dla protonu `f ≈ 42,58 MHz/T × B`. Współczynnik zależy od jądra; nie jest przelicznikiem jednostek MHz na T obowiązującym dla każdego obrazu. Nominalne pole wpisane w rekord nie musi być dokładnym lokalnym polem w miejscu pomiaru.

## Rozwiązany przykład

W syntetycznym rekordzie widzimy `1H` i nominalne 1,5 T, ale brak Imaging Frequency. Obliczenie daje około 63,87 MHz. Do notatki wpisujemy **„oszacowanie modelowe: 63,87 MHz”**, a obok **„częstotliwość w metadanych: nie podano”**. Nie wpisujemy wyniku obliczenia jako odczytanej wartości.

## Zadanie

| Rekord | Magnetic Field Strength | Imaged Nucleus | Imaging Frequency |
|---|---:|---|---:|
| A | 3 T | `1H` | nie podano |
| B | 3 T | `31P` | nie podano |
| C | 3 T | nie podano | 127,7 MHz |

1. Dla A oblicz przybliżoną częstotliwość protonu.
2. Czy możesz użyć tego samego współczynnika dla B tylko dlatego, że wpisano 3 T?
3. Czy w C można uzupełnić brakujące pole jądra kodem `1H`, przedstawiając go jako wartość odczytaną?

## Odpowiedź i uzasadnienie

1. A: 42,58 × 3 = około **127,74 MHz**. To oszacowanie, nie odczyt pola Imaging Frequency.
2. B: nie. Pole jest takie samo nominalnie, ale współczynnik dla protonu nie dotyczy `31P`. W zadaniu nie podano współczynnika dla `31P` ani zapisanej częstotliwości.
3. C: nie. Częstotliwość pasuje w przybliżeniu do modelu dla protonu, ale rodzaj jądra pozostaje **niepodany w metadanych**. Zgodność z przybliżeniem nie jest potwierdzeniem zawartości pola.

Ćwiczenie dotyczy dokumentowania syntetycznych rekordów, nie ustawień aparatu, doboru badania ani rozpoznania. Nie wyciągaj wniosków o jakości obrazu lub bezpieczeństwie z pojedynczego pola.

Źródła: [DICOM PS3.3: MR Image Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html#table_C.8-4), [NIST/CODATA: protonowy współczynnik w MHz/T](https://physics.nist.gov/cgi-bin/cuu/Value?gammapbar).

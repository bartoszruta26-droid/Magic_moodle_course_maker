# 5.6. Algorytm rekonstrukcji TK a grupa jądra

**Cel:** w fikcyjnej karcie porównasz trzy pola opisujące rekonstrukcję, bez domyślania się zgodności danych lub jakości obrazu.

## Teoria

W makrze CT Reconstruction DICOM pole **Reconstruction Algorithm** `(0018,9315)` opisuje metodę odtworzenia obrazu z pozyskanych danych, np. `FILTER_BACK_PROJ` lub `ITERATIVE`. **Convolution Kernel** `(0018,1210)` to etykieta użytego jądra lub algorytmu, natomiast **Convolution Kernel Group** `(0018,9316)` grupuje takie etykiety, np. `LUNG` i `SOFT_TISSUE`. Zgodność kategorii nie jest tym samym co zgodność parametrów lub obrazów.

## Rozwiązany przykład

W papierowym wykazie A i B mają algorytm `ITERATIVE`. A ma fikcyjną etykietę K1 oraz grupę `LUNG`, B etykietę K2 oraz grupę `SOFT_TISSUE`. Wolno powiedzieć, że w metadanych zgadza się pole algorytmu, a etykieta i grupa różnią się. Nie można z tych trzech pól ustalić, czy A i B pochodzą z tego samego pozyskania danych lub który obraz jest lepszy do konkretnego zadania.

## Zadanie

Porównaj trzy rekordy z modelowego archiwum. Nazwy K1 i K2 są umowne i odnoszą się wyłącznie do tej makiety.

| Rekord | Reconstruction Algorithm | Convolution Kernel | Convolution Kernel Group |
|---|---|---|---|
| C | `ITERATIVE` | K1 | `LUNG` |
| D | `ITERATIVE` | K2 | `LUNG` |
| E | `FILTER_BACK_PROJ` | K1 | `LUNG` |

1. Co dokładnie zgadza się między C i D, a co nie?
2. Czy zgodność etykiety i grupy pozwala powiedzieć, że C i E mają tę samą metodę rekonstrukcji?
3. Czy sama grupa pozwala potwierdzić, że obrazy reprezentują to samo pozyskanie?

## Odpowiedź i uzasadnienie

1. C i D mają ten sam wpis algorytmu oraz tę samą grupę, ale różne etykiety.
2. Nie. C ma wpis `ITERATIVE`, a E `FILTER_BACK_PROJ`; zgodność pozostałych pól nie zmienia tej różnicy.
3. Nie. Grupa porządkuje etykiety rekonstrukcji, nie identyfikuje akwizycji. Do porównania pochodzenia trzeba mieć osobny udokumentowany związek z danymi źródłowymi.

Źródło: [DICOM PS3.3, C.8.15.3.7 CT Reconstruction Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.15.3.7.html). Nie użyto obrazów ani danych pacjentów; nie jest to zalecenie doboru parametrów.

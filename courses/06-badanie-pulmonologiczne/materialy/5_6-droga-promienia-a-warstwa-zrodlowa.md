# 5.6 · Grubość klatki projekcji a odstęp warstw źródłowych

**Cel:** w opisie DICOM odróżnisz długość drogi próbkowania w projekcji od grubości i odstępu warstw źródłowych.

## Teoria

W zwykłym obrazie przekrojowym pole **Slice Thickness (0018,0050)** opisuje nominalną grubość warstwy. W klatce **SAMPLED** utworzonej techniką **MAX_IP** ten sam tag opisuje długość drogi, jaką promień środka płaszczyzny projekcji przebył przez objętość źródłową. Nie mówi, na jakiej głębokości wystąpiło maksimum, ile obrazów źródłowych wykorzystano ani jaki był odstęp ich środków.

O tym, którą interpretację stosujesz, rozstrzyga opis klatki. Sama liczba w milimetrach nie pozwala zastąpić jednego znaczenia drugim.

## Rozwiązany przykład

Papierowa karta A opisuje przekroje źródłowe z grubością 1 mm i odstępem środków 0,7 mm. Karta B opisuje projekcję SAMPLED/MAX_IP z wartością Slice Thickness równą 12 mm. Dwanaście milimetrów opisuje drogę promienia środka płaszczyzny. Nie zmienia grubości 1 mm źródłowych warstw i nie znaczy, że narzędzie użyło dokładnie 12 przekrojów. Źródłowe warstwy mogą na siebie zachodzić, a przebieg promienia może nie pokrywać się z kierunkiem między ich środkami.

## Zadanie

Karty X i Y pokazują dwie fikcyjne klatki SAMPLED/MAX_IP. Obie mają Slice Thickness = 16 mm. X utworzono z przekrojów o odstępie środków 1 mm, Y z przekrojów o odstępie 2 mm. W uproszczonej tabeli Z pozostała tylko liczba „16 mm”, bez informacji o rodzaju klatki.

1. Co takiego samego opisuje 16 mm w X i Y?
2. Czy można z tego przyjąć tę samą liczbę warstw albo przyjąć, że maksima leżą w tej samej odległości od początku promienia?
3. Czego brakuje, żeby rozstrzygnąć znaczenie liczby w Z?

## Odpowiedź i uzasadnienie

1. W obu kartach wartość opisuje długość drogi promienia środka płaszczyzny przez objętość wykorzystaną w projekcji.
2. Nie. Odstępy źródłowych warstw różnią się, a sama długość drogi nie opisuje ich liczby, układu ani położenia maksimum.
3. Potrzebny jest pełny zapis pola w kontekście klatki, w tym Volumetric Properties i technika obliczeniowa. Sama liczba nie rozstrzyga, czy chodzi o nominalną grubość warstwy, czy drogę w projekcji.

Źródło: [DICOM PS3.3, C.7.6.16.2.3.1, Position and Orientation for SAMPLED Frames](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_c.7.6.16.2.html#sect_C.7.6.16.2.3.1). Liczby są fikcyjne i nie służą do planowania badania ani podejmowania decyzji klinicznych.

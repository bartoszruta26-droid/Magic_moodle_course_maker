# 5.11. Obszar wyświetlania a zapisany obraz

**Cel:** na fikcyjnej siatce odróżnisz prostokąt wybrany do wyświetlenia od rozmiaru zapisanej macierzy pikseli. Nie używamy obrazów klinicznych.

## Teoria

Stan prezentacji DICOM może wskazać prostokąt obszaru wyświetlania w obrazie, do którego się odnosi. W prostej siatce bez obrotu i odbicia dwa narożniki zapisuje się w kolejności **kolumna, wiersz**. Początek współrzędnych pikseli obrazu to **(1,1)**. Licząc pola między narożnikami, uwzględnij oba krańce. Jest to zakres widoku, a nie polecenie skasowania pikseli spoza niego. Rozmiar okna na ekranie i faktyczne renderowanie mogą dodatkowo zmienić to, co widać.

## Rozwiązany przykład

Fikcyjny obraz ma 10 kolumn i 8 wierszy. Prostokąt od (3,2) do (7,5) ma `7 − 3 + 1 = 5` kolumn i `5 − 2 + 1 = 4` wiersze. W wyznaczonym prostokącie znajduje się 20 pozycji obrazu. Zapisany obraz nadal ma 80 pozycji. Nie opisuj pozostałych 60 jako usuniętych albo pustych tylko dlatego, że leżą poza tym prostokątem.

## Samodzielna praktyka

W tej samej siatce ktoś zapisał prostokąt od **(0,1)** do **(4,4)**. W tym modelu narożnik może wypaść poza zapisaną macierzą.

1. Oblicz wymiary wyznaczonego prostokąta.
2. Ile jego pozycji ma odpowiadający piksel źródłowy?
3. Czy z podanych współrzędnych wynika, że pozycje poza obrazem muszą być czarne?

### Odpowiedź i uzasadnienie

1. Prostokąt ma 5 kolumn (od 0 do 4) i 4 wiersze.
2. Kolumna 0 nie należy do zapisanej macierzy. Wspólny obszar to kolumny 1–4 i wiersze 1–4, czyli **16 pikseli źródłowych**.
3. Nie. Współrzędne definiują wybrany obszar, a nie wartości nieistniejących pikseli ani ich kolor w konkretnym oprogramowaniu. Do ustalenia tego, co zapisano, potrzeba źródłowego obrazu, nie samego widoku.

Źródło: [DICOM PS3.3, C.10.4: Displayed Area Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.10.4.html), tabela C.10-4 i uwagi o narożnikach poza macierzą.

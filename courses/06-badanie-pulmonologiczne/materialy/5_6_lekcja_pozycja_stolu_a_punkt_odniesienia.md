# 5.6. Pozycja stołu TK: wspólne zero w ramach instancji, niekoniecznie między instancjami

**Cel:** rozpoznasz, kiedy z metadanych `Table Position` można obliczyć różnicę położeń, a kiedy potrzebne są informacje o punkcie odniesienia.

## Teoria

W obiekcie Enhanced CT pole `Table Position` opisuje podłużne położenie akwizycji danej klatki w milimetrach względem punktu odniesienia określonego przez urządzenie. Wszystkie klatki w tej samej instancji DICOM mają w tym polu ten sam punkt odniesienia. Inna instancja może używać innego punktu. Wartości stają się bardziej ujemne w kierunku odpowiadającym wsuwaniu stołu w otwór gantry (pierścienia aparatu). Pole nie opisuje przesunięcia bocznego ani pochylenia.

Źródło: [DICOM PS3.3, C.8.15.3.5, CT Position Macro](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_C.8.15.3.5.html).

## Rozwiązany przykład

W fikcyjnej instancji A kolejne klatki mają −40 mm i −46 mm. Druga wartość jest o 6 mm bardziej ujemna, więc między tymi położeniami można podać różnicę podłużną 6 mm. W instancji B pierwsza wartość też wynosi −46 mm. Równa liczba nie dowodzi wspólnego położenia fizycznego: punkt zerowy B może być inny.

## Zadanie samodzielne

| Instancja | Klatka 1 | Klatka 2 |
|---|---:|---:|
| C | −15 mm | −19 mm |
| D | −19 mm | −22 mm |

Oblicz różnicę podłużną w obrębie każdej instancji. Czy z podanych danych wynika, że C2 i D1 mają to samo położenie? Czy można odczytać z nich przesunięcie w bok?

## Odpowiedź i uzasadnienie

W C druga pozycja jest o 4 mm bardziej ujemna, w D o 3 mm bardziej ujemna. C2 i D1 mają zapisane −19 mm, ale bez potwierdzenia wspólnego punktu odniesienia nie można zrównać ich fizycznego położenia. Nie da się także wyznaczyć przesunięcia bocznego. To różnice w polu geometrii akwizycji, a nie rozpoznanie ani dowód identyczności widocznej struktury.

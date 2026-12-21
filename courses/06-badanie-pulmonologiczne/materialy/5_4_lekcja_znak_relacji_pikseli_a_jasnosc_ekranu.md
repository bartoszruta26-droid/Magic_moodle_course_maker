# 5.4. Znak relacji pikseli nie ustala jasności ekranu

**Cel:** w papierowym przykładzie DICOM DX rozróżnisz kierunek zależności między zapisanymi wartościami a natężeniem wiązki na detektorze od sposobu prezentacji obrazu.

## Teoria

Pixel Intensity Relationship i Pixel Intensity Relationship Sign opisują zależność między wartościami zapisanymi w danych pikseli a względnym natężeniem promieniowania docierającego do detektora. Dla relacji LIN i znaku −1 mniejsza zapisana wartość odpowiada większemu natężeniu; przy znaku +1 kierunek jest przeciwny. Znak nie jest poleceniem odwrócenia obrazu na ekranie. Jasność prezentacji zależy od zastosowanego odwzorowania skali szarości.

## Przykład rozwiązany

Fikcyjna karta DX ma relację LIN, znak −1 i wartości 40 w punkcie A oraz 90 w B. A odpowiada większemu natężeniu na detektorze niż B. Jeżeli papierowy symulator wyświetlania przypisze wartości 40 szarość 60, a wartości 90 szarość 200 w skali od czerni 0 do bieli 255, na tym ekranie jaśniejszy jest **B**. Nie ma sprzeczności: porównujemy natężenie przy pozyskaniu danych i jasność po umownym odwzorowaniu.

## Ćwiczenie samodzielne

Dwie makiety mają wartości 30 w C i 70 w D. W jednej zapisano LIN ze znakiem +1, w drugiej LIN ze znakiem −1. Wskaż punkt o większym natężeniu dla każdej makiety. Następnie dla drugiej makiety porównaj dwa jawne odwzorowania: P przypisuje C szarość 45 i D szarość 180; Q przypisuje C szarość 200 i D szarość 50. Czy zmiana odwzorowania zmienia natężenie zapisane w pierwotnej relacji?

## Odpowiedź i uzasadnienie

Przy +1 większemu natężeniu odpowiada **D**, przy −1 **C**. Na ekranie P jaśniejsze jest **D**, a na ekranie Q **C**. Zmiana prezentacji nie zmienia pierwotnej relacji danych do natężenia. Sam znak nie pozwala określić, co było jaśniejsze na ekranie, ani potwierdzić przyczyny obserwowanej zmiany obrazu. Liczby i odwzorowania są sztuczne; nie oceniamy rzeczywistych zdjęć.

Źródło: [DICOM PS3.3, DX Image Module, C.8.11.3.1.2](https://dicom.nema.org/Medical/Dicom/current/output/chtml/part03/sect_C.8.11.3.html#sect_C.8.11.3.1.2).

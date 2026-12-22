# 5.5. Kąt odchylenia a informacja, że kąt zmieniano

**Cel:** w uproszczonym opisie klasycznego obrazu MR odróżnić wartość kąta od flagi zmienności.

## Teoria
W module MR Image standardu DICOM pole `Flip Angle (0018,1314)` opisuje kąt odchylenia wektora magnetyzacji w stopniach. Odrębne pole `Variable Flip Angle Flag (0018,1315)` informuje, czy podczas akwizycji stosowano zmianę kąta: `Y` oznacza tak, `N` nie. Sama flaga nie zawiera kolejności, liczby ani wartości poszczególnych kątów. Oba pola mają w tym module typ 3, czyli są opcjonalne: brak pola nie jest równoważny zapisanej wartości.

## Przykład rozwiązany
W fikcyjnym wyciągu A zapisano `(0018,1314)=30` i `(0018,1315)=Y`; w B zapisano `(0018,1314)=30` i `(0018,1315)=N`. W obu widzimy wartość skalarną 30°, ale tylko A ma informację o zastosowaniu zmiennego kąta. Nie rozpisuję dla A sekwencji „30°, 30°, …”, bo liczba w pierwszym polu nie jest listą impulsów. Samo B nie mówi też, że wszystkie pozostałe parametry obrazowania są takie same jak w A.

## Zadanie
Wyciąg C zawiera tylko `Flip Angle=45`, a w D podano wyłącznie `Variable Flip Angle Flag=Y`. Zapisz osobno informację o wartości kąta i zmienności dla C i D. Który wyciąg pozwala stwierdzić, że kąt zmieniano, i czy pozwala odtworzyć wartości?

## Odpowiedź i uzasadnienie
W C odczytuję wartość 45°, ale zmienność pozostaje nieudokumentowana w tych polach. W D zmienność jest jawnie oznaczona, lecz wartości kąta nie podano w wyciągu. Tylko D dokumentuje stosowanie zmiennego kąta. Żaden wyciąg nie daje kolejności wartości. Takie odczyty opisują metadane; nie wystarczają do przypisania różnic jasności jednej przyczynie.

Ćwiczenie nie podaje ustawień aparatu ani zaleceń klinicznych. Źródło: [DICOM PS3.3, tabela C.8-4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html#table_C.8-4).

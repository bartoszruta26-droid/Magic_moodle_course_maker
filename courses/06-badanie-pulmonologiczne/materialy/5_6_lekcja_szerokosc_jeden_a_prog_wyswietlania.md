# Lekcja 5.6. Szerokość okna 1 oznacza próg wyświetlania

**Cel:** Rozpoznasz, kiedy okno DICOM typu `LINEAR` daje tylko dwie wartości wyjściowe, a kiedy pojawiają się wartości pośrednie. Ćwiczenie dotyczy skali wyświetlania, nie progu diagnostycznego.

Uzupełnienie [lekcji o środku i szerokości okna](5_6_lekcja_srodek_i_szerokosc_okna_jako_pary.md). Stosujemy tylko liczby z kartki po ewentualnym przeskalowaniu wejścia. Nie analizujemy obrazów pacjentów.

## Teoria

DICOM rozróżnia kilka funkcji okna. Tutaj używamy wyłącznie domyślnej funkcji `LINEAR`, nie `LINEAR_EXACT`. Wybieramy umowną skalę wyjścia od 0 do 1. Przy szerokości 1 nie ma stopni pośrednich: wejście mniejsze lub równe **środkowi minus 0,5** daje 0, a większe daje 1. To reguła konwersji wyświetlania. Wartości wejściowe w pliku się od niej nie zmieniają.

## Przykład rozwiązany

Przy środku 40 i szerokości 1 próg wynosi **39,5**. Wartości 39 i 39,5 dają 0, a 39,75 i 40 dają 1. Równość z 39,5 należy do niższego wyniku.

## Zrób samodzielnie

Ustaw środek na 40. Przy szerokości 2 funkcja `LINEAR` przechodzi liniowo od 0 dla wejścia 39 do 1 dla wejścia 40. Poza tym odcinkiem wyniki pozostają na odpowiednim krańcu.

1. Porównaj wyjście dla szerokości 1 i 2, gdy podasz kolejno **39, 39,25, 39,5, 39,75 i 40**.
2. Czy na samych wartościach całkowitych 39 i 40 można odróżnić te dwie szerokości według tego przykładu?
3. Czy po wartości wyjściowej 1 przy szerokości 1 możesz odtworzyć dokładne wejście?

## Odpowiedź i uzasadnienie

1. Szerokość 1: **0; 0; 0; 1; 1**. Szerokość 2: **0; 0,25; 0,50; 0,75; 1**. Różnicę widać we wnętrzu przedziału, nie na jego końcach.
2. Nie. Dla obu ustawień 39 daje 0, a 40 daje 1.
3. Nie. Na przykład 39,75, 40 i 41 dają tu ten sam wynik wyświetlania. To nie znaczy, że stały się taką samą wartością w danych wejściowych.

**Źródło:** [DICOM PS3.3, C.11.2.1.2.1: domyślna funkcja LINEAR](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.11.2.html#sect_C.11.2.1.2.1).

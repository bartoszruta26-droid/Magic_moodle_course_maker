# 1.3. Korekta po błędzie a sygnał uprzedzający o zmianie

**Cel:** rozpoznaj, czy papierowy regulator reaguje na odczyt stanu, czy na zapowiedź zakłócenia; wyjaśnij, dlaczego te drogi mogą działać razem.

## Teoria

W ujemnym sprzężeniu zwrotnym działanie zależy od zaobserwowanego odchylenia od celu i ma mu przeciwdziałać. Sterowanie wyprzedzające używa informacji o zakłóceniu lub poleceniu, zanim stan musi odchylić się od celu. Może zmniejszyć odchylenie, ale nietrafna zapowiedź może wywołać niepotrzebną korektę. Rozróżnienie opiera się na informacji użytej do działania, nie wyłącznie na kolejności czasowej. To analogia do rozumowania o regulacji, nie opis konkretnej osi hormonalnej.

## Przykład rozwiązany

Na papierowej planszy ma zostać 10 żetonów. Karta zapowiada, że za chwilę z planszy znikną 3. Regulator W dodaje 3 po odczytaniu karty, nim cokolwiek zniknie. Jeśli zapowiedź się sprawdzi, stan po obu ruchach wynosi 10 + 3 − 3 = 10. Regulator Z nie widzi karty: po ruchu widzi 7 i dopiero wtedy dodaje 3. Obie drogi mogą skończyć na 10, ale Z reaguje na zmierzony błąd, W na zapowiedź.

## Ćwiczenie samodzielne

Karta ponownie zapowiada ubytek trzech żetonów, lecz rzeczywisty ubytek wynosi jeden. Start: 10. Policz stan po korekcie W i rzeczywistym ubytku. Następnie zaproponuj ruch regulatora Z, jeśli widzi wynik po zadziałaniu obu tych czynników. Co zrobiłby Z w osobnym przebiegu, gdy W w ogóle nie działał?

## Odpowiedź i uzasadnienie

Po ruchu W i zdarzeniu zostaje 10 + 3 − 1 = **12**. Z, widząc nadwyżkę 2, usuwa 2, aby wrócić do 10. Gdy W nie działał, po ubytku byłoby 9, więc Z dodałby 1. Z reaguje w przeciwnych kierunkach zależnie od odczytu. W tej analogii stan w trakcie i po zakończeniu to różne obserwacje; brak końcowego odchylenia nie wskazuje, która droga je wyrównała.

Źródło analogii: [Åström i Murray, *Feedback Systems*, rozdział 1](https://www.cds.caltech.edu/~murray/books/AM08/pdf/am08-intro_28Sep12.pdf#page=22).

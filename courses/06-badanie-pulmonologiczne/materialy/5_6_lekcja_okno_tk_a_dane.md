# 5.6. Lekcja: okno TK zmienia widok, nie dane przekroju

**Cel:** rozpoznasz zmianę ustawienia wyświetlania na podstawie dwóch widoków tych samych fikcyjnych danych i zapiszesz, czego nie można z nich wywnioskować.

## Teoria

Dane przekroju tomografii komputerowej są liczbami, które przeglądarka przedstawia jako odcienie szarości. Ustawienie okna wybiera, jakie zakresy mają być pokazane z rozróżnieniem poziomów szarości. Zmiana okna może zmienić wygląd tego samego przekroju bez zmiany zapisanych wartości obrazu. Jeżeli widać różnicę w dwóch ilustracjach, trzeba wiedzieć, czy porównujemy różne dane, czy tylko różne sposoby wyświetlenia.

## Przykład rozwiązany

W syntetycznym modelu trzy pola mają wartości **20, 50, 80**. Umowna skala ekranu ma zakres 0–10. Przy oknie od 0 do 100 pokazuje je jako **2, 5, 8**. Przy oknie od 40 do 60 model ustawia wartości poniżej zakresu na 0, powyżej na 10, a wartość pośrodku na 5: **0, 5, 10**. Zmieniły się kolory pól, nie wartości **20, 50, 80**. To uproszczona skala dydaktyczna, nie implementacja standardu.

## Ćwiczenie samodzielne

Zapisano te same dwa pola: **25 i 75**. Widok A ma okno 0–100. Widok B ma okno 30–70. Użyj liniowej skali 0–10 w środku zakresu; liczby poniżej zakresu dają 0, a powyżej 10.

1. Oblicz odcienie w widokach A i B.
2. W którym widoku różnica odcieni jest większa? Czy różnica liczb zapisanych dla pól też jest większa?
3. Jak odnotujesz wynik, jeśli oba widoki na pewno pochodzą z jednego przekroju?

## Odpowiedź i uzasadnienie

1. **A: 2,5 i 7,5. B: 0 i 10.**
2. W B różnica odcieni wynosi 10, a w A 5. Różnica zapisanych liczb jest w obu przypadkach taka sama: **75 − 25 = 50**.
3. „Ten sam przekrój pokazano w dwóch oknach. Większy kontrast prezentacji nie świadczy o zmianie danych”. Gdyby nie dało się ustalić pochodzenia widoków, sama jasność nie rozstrzygałaby ich porównywalności.

Nie są to ustawienia dla pacjenta ani instrukcja interpretacji obrazu.

- [Program kursu: moduł 5.6](../course.md)
- [Standard DICOM PS3.17: funkcje okna w prezentacji skali szarości](https://dicom.nema.org/medical/dicom/2023b/output/chtml/part17/chapter_Y.html)

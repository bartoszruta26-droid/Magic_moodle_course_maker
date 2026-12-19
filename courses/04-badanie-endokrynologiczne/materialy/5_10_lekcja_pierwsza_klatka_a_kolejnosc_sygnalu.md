# Lekcja 5.10: pierwsza widoczna klatka to nie dokładny moment pojawienia się sygnału

**Cel:** na papierowym modelu wskażesz przedział początku widoczności i rozpoznasz, kiedy nie można ustalić kolejności dwóch zdarzeń.

Uzupełnienie [rozdziału 5.10](../course.md). Tabela nie przedstawia naczyń ani rzeczywistej angiografii. Nie podaje parametrów wykonywania badania lub podawania kontrastu.

## Teoria

Seria czasowa to kolejność obrazów, a nie ciągła obserwacja tego, co dzieje się pomiędzy nimi. Jeżeli w jednej klatce sygnału jeszcze nie widać, a w następnej już tak, czas drugiej klatki mówi, kiedy **po raz pierwszy stwierdzono go w dostępnym zapisie**. Nie wyznacza dokładnej chwili jego początku. Na widoczność wpływa też jakość obrazu. [Badanie RSNA dotyczące mapowania czasu pojawienia się sygnału](https://pmc.ncbi.nlm.nih.gov/articles/PMC2770111/) zwraca uwagę między innymi na częstość klatek i czytelność początku sygnału.

W modelu przyjmujemy dla uproszczenia, że klatki są chwilowe, oba pola widać równie wyraźnie i po pojawieniu się sygnał nie gaśnie. Jeśli zapis to „nie” w chwili 2 i „tak” w chwili 4, początek leży **po 2 i nie później niż 4**. To przedział modelowy, nie sposób wyliczania czasu klinicznego.

## Przykład rozwiązany

Pole A ma wartości „nie, tak, tak” w chwilach 0, 2 i 4. Pole B ma „nie, nie, tak”. W tym modelu początek A leży w (0, 2], a B w (2, 4], więc A pojawiło się wcześniej. Nie wiemy, o ile wcześniej; nie wolno po prostu przyjąć różnicy dwóch jednostek.

## Zrób samodzielnie

| Pole | Chwila 0 | Chwila 2 | Chwila 4 | Chwila 6 |
| --- | --- | --- | --- | --- |
| C | nie | nie | tak | tak |
| D | nie | nie | tak | tak |
| E | nie | nieocenialna klatka | tak | tak |

1. Podaj przedział C i D. Czy te dwa zdarzenia na pewno były jednoczesne?
2. Podaj przedział E. Czy wcześniejszy początek E niż C jest możliwy? Czy jest pewny?
3. Zapisz krótki wniosek, który odróżnia „pierwszy raz widać w chwili 4” od „na pewno zaczęło się w chwili 4”.

## Odpowiedź i uzasadnienie

1. C i D: (2, 4]. Przedziały są takie same, ale początki mogą być różne: przykładowo 2,5 i 3,5. Możliwa jest też jednoczesność.
2. E: (0, 4], bo klatka z chwili 2 niczego nie rozstrzyga. E może zacząć się wcześniej niż C (np. 1 przed 3), ale także później (np. 3,5 po 2,5).
3. „Na dostępnych klatkach sygnał wykazano najpierw w chwili 4; dokładny początek nie jest rozstrzygnięty”. W rzeczywistym opisie nie zastępuj nieocenialnej klatki wynikiem przeczącym i pozostaw ocenę specjalistyczną pełnej serii.

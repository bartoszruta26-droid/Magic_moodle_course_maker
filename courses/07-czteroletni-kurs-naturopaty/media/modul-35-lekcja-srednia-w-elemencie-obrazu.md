# Moduł 35. Jedna liczba może opisywać kilka materiałów

Rok II · semestr III · Diagnostyka obrazowa i elektroradiologia  
[Wróć do programu kursu](../course.md) · Czas: około 12 minut.

## Cel
W modelu siatki obliczysz średnią ważoną w jednej komórce i pokażesz, dlaczego na podstawie tej średniej nie da się odtworzyć ułożenia materiałów w środku.

## Teoria
Obraz tomografii komputerowej przedstawia objętość jako siatkę małych elementów przestrzennych, czyli **wokseli**. W uproszczonym modelu woksel na granicy dwóch materiałów może przedstawiać wartość pośrednią zależną od tego, jaką część jego objętości każdy materiał zajmuje. To efekt objętości częściowej. Ćwiczenie używa płaskiej kartki jako uproszczenia siatki przestrzennej. Nie stosujemy jednostek klinicznych, a obliczenia są tylko modelem mieszania wartości.

## Przykład rozwiązany
Podziel jedną komórkę na cztery równe pola. Materiał A ma umowną wartość 20, a B wartość 80. Jeżeli trzy pola zajmuje A, a jedno B, odczyt modelu to (3 × 20 + 80) ÷ 4 = **35**. B może leżeć w lewym górnym lub prawym dolnym rogu: odczyt nadal wynosi 35. Jedna liczba nie zachowuje ułożenia wewnątrz komórki.

## Praktyka samodzielna
Narysuj trzy kwadraty, każdy podzielony na cztery pola tej samej wielkości.

1. W pierwszym zaznacz dwa pola A i dwa B. Oblicz odczyt, używając wartości z przykładu.
2. W drugim zaznacz jedno pole A i trzy B. Czy wynik będzie równy wynikowi z pierwszego kwadratu? Pokaż obliczenie.
3. Trzeci kwadrat ma jednolity materiał C o wartości 50. Czy liczba z pierwszego kwadratu pozwala odróżnić go od trzeciego? Wskaż jedną rzecz, jakiej nie odzyskasz z samego powiększenia jednego piksela na ekranie.

## Odpowiedzi z uzasadnieniem

1. **50**: (2 × 20 + 2 × 80) ÷ 4.
2. **65**, więc odczyt jest inny: (20 + 3 × 80) ÷ 4.
3. **Nie.** Dwa różne wnętrza dały w tym modelu tę samą liczbę 50. Powiększenie obrazu na ekranie nie tworzy brakujących pomiarów; nie zdradza np. położenia granicy między A i B.

To ćwiczenie z modelu obrazu, nie sposób rozpoznawania tkanki ani samodzielnego interpretowania TK. Źródło przykładu ważenia wkładów: [badanie metodologiczne, część „partial-volume effect”](https://pmc.ncbi.nlm.nih.gov/articles/PMC2736708/).

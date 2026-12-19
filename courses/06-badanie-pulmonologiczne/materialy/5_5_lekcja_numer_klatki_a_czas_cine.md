# 5.5. Zapis ruchu: numer klatki a czas od pierwszej klatki

**Cel:** w papierowym modelu sekwencji obrazów odróżnić numer klatki od czasu, który upłynął od pierwszej klatki. To ćwiczenie o opisie danych, nie ocena obrazu płuc ani instrukcja wykonywania USG.

## Teoria

Numer klatki wskazuje kolejność, nie mówi jeszcze, ile czasu minęło. W module Cine standardu DICOM odstępy mogą być opisane m.in. wektorem czasów klatek. W takim wektorze pierwszy element jest zerem, a dalsze wartości to odstępy od poprzedniej klatki. Dla czasu liczonego **od pierwszej klatki** trzeba je sumować. Szybkość odtwarzania na ekranie może być inną informacją niż odstępy udokumentowane dla obrazów.

## Rozwiązany przykład

Wektor czterech fikcyjnych klatek: **0, 40, 40, 80 ms**. Czasy od pierwszej klatki to **0, 40, 80, 160 ms**. Między pierwszą a czwartą klatką są trzy odstępy, a trzeci jest dłuższy. Nie wolno więc pomnożyć numeru 4 przez 40 ms jako ogólnej reguły. Równość wyniku w tym przykładzie jest przypadkowa: ostatni odstęp akurat jest podwójny.

## Ćwiczenie samodzielne

- Sekwencja A: **0, 30, 30, 30 ms**.
- Sekwencja B: **0, 20, 50, 20 ms**.
- Sekwencja C: **0, 20, brak wpisu, 20 ms**. To niekompletna notatka, nie przykładowy poprawny plik DICOM.

1. Oblicz czas trzeciej i czwartej klatki w A oraz B. Czy jednakowy czas czwartej klatki oznacza jednakowe czasy pośrednie?
2. Który odstęp w C nadal da się podać dokładnie między trzecią i czwartą klatką? Czy można podać czas czwartej klatki od pierwszej?
3. Czy ustawienie „odtwórz 25 klatek/s” wystarczy, by odzyskać brakujący wpis w C?

## Odpowiedź i uzasadnienie

1. A: **60 i 90 ms**. B: **70 i 90 ms**. Czasy końcowe są równe, ale pośrednie różne.
2. Ostatni krok w C wynosi **20 ms**. Czas od pierwszej klatki do czwartej to **40 ms plus nieznany odstęp**, więc liczby końcowej nie da się ustalić.
3. Nie. Ustawienie odtwarzania nie jest dowodem, jaki odstęp wpisano w notatce lub zapisano w danych. Nie zastępuj nieznanego odstępu zerem ani wartością z odtwarzacza.

**Źródło:** [DICOM PS3.3, C.7.6.5 „Cine Module”, w tym „Frame Time Vector”](https://dicom.nema.org/medical/dicom/2025b/output/chtml/part03/sect_C.7.6.5.html).

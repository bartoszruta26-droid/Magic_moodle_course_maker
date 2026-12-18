# 5.6. Liczba zliczeń a względna niepewność

**Cel:** obliczysz przybliżony względny rozrzut dwóch fikcyjnych zliczeń i wyjaśnisz, dlaczego mniejszy rozrzut względny nie oznacza, że obraz jest wolny od innych błędów.

## Teoria

Dwa pomiary wykonane w identycznych warunkach nie muszą dać identycznej liczby zliczeń. W prostym modelu Poissona zakładamy niezależne zdarzenia i niezmienną średnią liczbę zdarzeń w rozpatrywanym oknie. Gdy obserwujemy n zliczeń, przybliżenie odchylenia standardowego w jednostkach zliczeń to √n. Do porównania rozrzutu **względem odczytu** dzielimy √n przez n, o ile n > 0. To oszacowanie składnika losowego, a nie granica, której żaden pomiar nie przekroczy.

## Rozwiązany przykład

W papierowym modelu dwie karty mają 100 i 400 zliczeń.

- 100: √100 = 10 zliczeń, a 10/100 = **10%**.
- 400: √400 = 20 zliczeń, a 20/400 = **5%**.

Druga karta ma większy rozrzut w jednostkach zliczeń, ale mniejszy w stosunku do własnego odczytu. Czterokrotnie większa liczba zliczeń w tym modelu daje dwukrotnie mniejszy rozrzut względny.

## Ćwiczenie samodzielne

Dwie karty, A i B, mają odpowiednio 25 i 225 zliczeń.

1. Oblicz przybliżone odchylenie w jednostkach zliczeń i w procentach dla A i B.
2. Ile razy zmniejszył się rozrzut względny?
3. Karta B pochodzi z modelu, do którego wprowadzono stałe przesunięcie pomiaru. Czy mniejszy obliczony procent wystarczy, by stwierdzić, że wynik B lepiej zgadza się z prawdziwą wartością?

## Odpowiedź i uzasadnienie

1. **A:** 5 zliczeń i **20%**. **B:** 15 zliczeń i około **6,7%**.
2. Około **trzykrotnie**: 225/25 = 9, a pierwiastek z 9 to 3.
3. **Nie.** Wzór opisuje losowy rozrzut w modelu. Nie wykrywa przesunięcia systematycznego; odczyty mogą mieć mały rozrzut względny i nadal być przesunięte.

Karty są fikcyjne. W rzeczywistym obrazie rekonstrukcja i korekty mogą zmienić zależności między pikselami, więc tego prostego rachunku nie traktuj jako gotowej oceny obrazu ani instrukcji ustawiania aparatu.

[Wróć do modułu 5.6 w programie kursu](../course.md#56-scyntygrafia-i-diagnostyka-radioizotopowa)

**Źródło:** [IAEA, Nuclear Medicine Physics, rozdział 5: Statistics for Radiation Measurement](https://www-pub.iaea.org/MTCD/Publications/PDF/Pub1617web-1294055.pdf#page=198).

# 5.7. W PET maksimum i średnia odpowiadają na inne pytania

**Cel:** obliczysz maksimum i średnią dla fikcyjnych elementów obrazu oraz rozpoznasz zmianę, którą powoduje sama zmiana obszaru.

## Teoria

Obraz PET można przedstawić jako siatkę elementów przestrzennych, czyli wokseli. Jeśli w obszarze zainteresowania znamy wartości SUV każdego woksela, **SUVmax** jest najwyższą z nich, a **SUVmean** jest średnią dla wskazanego obszaru. Dołączenie słabszych wokseli może obniżyć średnią, nie zmieniając maksimum. Dlatego przed porównaniem dwóch średnich trzeba sprawdzić, czy opisują odpowiadające sobie obszary narysowane porównywalną metodą. Maksimum i średnia nie są miarą średnicy ani same nie rozstrzygają przyczyny obserwacji.

## Rozwiązany przykład

Na papierowej siatce mały obszar obejmuje wartości **8, 4**. Maksimum to 8, średnia to 6. Na tym samym rysunku większy obszar obejmuje **8, 4, 2, 2**. Maksimum nadal wynosi 8; średnia spadła do 4, bo dołączyliśmy dwie komórki o wartości 2. Żadna wartość na siatce się nie zmieniła.

## Ćwiczenie samodzielne

- Obrys A na tej samej fikcyjnej siatce obejmuje **9, 6, 3**.
- Obrys B dodaje do A dwie komórki o wartościach **1 i 1**.
- Raport C podaje średnią **5**, ale bez informacji o obrysie i bez wykazu wartości.

1. Oblicz maksimum i średnią dla A oraz B.
2. Czy różnica średnich A i B wymaga zmiany wartości w którymś z wokseli?
3. Czy z raportu C można odtworzyć największą wartość albo porównać obrys z A?

## Odpowiedź i uzasadnienie

1. **A:** maksimum 9, średnia (9 + 6 + 3)/3 = **6**. **B:** maksimum 9, średnia (9 + 6 + 3 + 1 + 1)/5 = **4**.
2. **Nie.** Przeliczono średnią dla większej liczby elementów z tego samego rysunku. Zmieniło się to, co liczymy, a nie wartości komórek.
3. **Nie.** Sama średnia nie wyznacza maksimum ani granic obszaru. Należy zachować brak tych informacji, zamiast wnioskować o zmianie między badaniami.

To model do czytania nazw miar, bez interpretacji obrazów pacjentów, progów i zaleceń wykonania badania.

[Wróć do modułu 5.7 w programie kursu](../course.md#57-pozytonowa-tomografia-emisyjna-petct-i-petmr)

**Źródło:** [EANM FDG PET/CT procedure guidelines, wersja 3.0](https://doi.org/10.1016/j.eanmj.2025.100006), pojęcia SUV i obszaru zainteresowania.

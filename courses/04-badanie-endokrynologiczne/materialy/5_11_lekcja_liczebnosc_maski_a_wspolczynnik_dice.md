# 5.11. Tyle samo pól nie oznacza takiego samego położenia maski

**Cel:** policzysz pola wspólne dwóch masek na tej samej siatce i obliczysz współczynnik Dice’a bez utożsamiania go z jakością kliniczną.

## Teoria

Maska binarna wskazuje, które pola zaliczono do obszaru. Jeżeli obie maski leżą na tej samej siatce, można policzyć wspólne pola. Współczynnik Dice’a to **dwa razy liczba pól wspólnych podzielona przez sumę liczebności obu masek**. Dla par z niezerową sumą liczebności wynosi 0 przy braku pól wspólnych, a 1 przy identycznych maskach. W rachunku nie używamy pól, które obie maski pozostawiły puste. Przed porównaniem rzeczywistych danych trzeba potwierdzić, że odpowiadające sobie pozycje oznaczają te same miejsca. W tym ćwiczeniu zestaw pól jest dany wprost.

## Przykład rozwiązany

Na papierowej siatce maska A zawiera pola **1, 2, 3, 4**, a B **3, 4, 5, 6**. Obie mają po cztery pola, ale wspólne są tylko 3 i 4. Wynik wynosi **2 × 2 ÷ (4 + 4) = 0,50**. Sama równa liczebność nie ujawnia wspólnej części.

## Ćwiczenie samodzielne

Zachowaj maskę A z przykładu. Porównaj ją kolejno z maskami:

- **C:** 1, 2, 3, 4, 5, 6.
- **D:** 1, 2, 3, 7.
- **E:** 7, 8, 9, 10.

Dla każdej pary wypisz pola wspólne i oblicz współczynnik. Czy w tym przykładzie maska o innej liczebności niż A może mieć większe nakładanie niż maska o tej samej liczebności?

## Odpowiedź i uzasadnienie

| Para | Pola wspólne | Współczynnik |
| --- | --- | ---: |
| A i C | 1, 2, 3, 4 | 2 × 4 ÷ (4 + 6) = **0,80** |
| A i D | 1, 2, 3 | 2 × 3 ÷ (4 + 4) = **0,75** |
| A i E | Brak | 2 × 0 ÷ (4 + 4) = **0** |

Tak: C ma sześć pól i obejmuje całą A, a D ma cztery pola, ale jedno z nich leży poza A. Współczynnik streszcza nakładanie. Sam nie wskazuje, w którym miejscu maski się różnią ani która maska jest właściwsza. Przy dwóch pustych maskach wzór daje 0/0; konwencję obsługi tego przypadku trzeba określić oddzielnie.

Wszystkie maski są papierowymi przykładami, bez danych obrazowych pacjentów.

- [Program kursu: moduł 5.11](../course.md)
- [L. R. Dice, publikacja źródłowa miary nakładania](https://onlinelibrary.wiley.com/doi/10.2307/1932409/full)

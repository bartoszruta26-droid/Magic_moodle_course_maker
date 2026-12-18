# Moduł 50. Lekcja: krok wyświetlacza a błąd wskazania

**Cel:** rozróżnisz krok wyświetlacza od odchylenia wskazania od wartości odniesienia i wyjaśnisz, dlaczego mniejszy krok nie gwarantuje lepszego pomiaru.

## Teoria

Wyświetlacz z krokiem 0,1 mm może pokazać dwie sąsiednie wartości, np. 20,0 i 20,1 mm. To opis odczytu, a nie obietnica, że wskazanie jest bliskie rzeczywistemu wymiarowi. W prostym porównaniu z wartością odniesienia policz **wskazanie minus wartość odniesienia**. Znak mówi, czy wynik jest wyższy, czy niższy. Wartość bezwzględna mówi, jak duża jest różnica. Pojedyncza próba nie dowodzi, że narzędzie zachowa się tak samo przy innych wymiarach lub w innych warunkach.

## Przykład rozwiązany

Na papierowym stanowisku wzorzec ma umownie dokładnie 20,0 mm. Symulator A wyświetla co 0,1 mm i pokazuje 20,8 mm. Symulator B wyświetla co 1 mm i pokazuje 20 mm. Różnice wynoszą odpowiednio **+0,8 mm** i **0 mm**. A pokazuje drobniejsze kroki, ale w tej próbie to wskazanie B jest bliższe wartości odniesienia. Nie oznacza to, że każdy pomiar B będzie lepszy.

## Ćwiczenie samodzielne

Na drugiej kartce wpisz wartość odniesienia **35,0 mm**. Symulator C ma krok **0,01 mm** i pokazuje **34,72 mm**. Symulator D ma krok **0,1 mm** i pokazuje **35,1 mm**.

1. Oblicz różnice ze znakiem i wskaż odczyt bliższy odniesieniu.
2. Oceń zdanie: „C ma dwa miejsca po przecinku, więc jego błąd nie może przekroczyć 0,01 mm”.
3. Na trzeciej kartce widzisz jedynie wskazanie C: **48,26 mm**, bez wartości odniesienia. Czy można z niego obliczyć różnicę?

## Odpowiedź i uzasadnienie

1. **C: −0,28 mm; D: +0,1 mm.** W tej próbie odczyt D jest bliższy odniesieniu: 0,1 mm jest mniejsze niż 0,28 mm.
2. **Nie.** Krok wyświetlacza opisuje odstęp między dostępnymi wskazaniami, a nie granicę błędu. Próba C wprost przeczy podanej granicy.
3. **Nie.** 48,26 mm to wskazanie; bez wartości odniesienia nie ma czego od niego odjąć.

Wszystkie liczby są fikcyjne. W rzeczywistym porównaniu uwzględnia się również niepewność wartości odniesienia i warunki pomiaru. To ćwiczenie nie służy do sprawdzania ani dopasowywania sprzętu medycznego.

- [Program kursu: moduł 50](../course.md)
- [JCGM VIM 2.13: dokładność pomiaru](https://jcgm.bipm.org/vim/en/2.13.html)
- [JCGM VIM 4.15: rozdzielczość urządzenia wskazującego](https://jcgm.bipm.org/vim/en/4.15.html)

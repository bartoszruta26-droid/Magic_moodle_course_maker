# Bank zadań 107. Klucz: kontrast nietekstowy

1. **Nie spełnia progu.** 2,99 jest mniejsze od 3 i nie podnosimy wartości przez zaokrąglenie. Przykładowa poprawka: zmienić barwę ikony albo tła tak, aby współczynnik tej sąsiadującej pary osiągnął co najmniej 3:1.
2. **Spełnia próg w odniesieniu do haczyka.** 3,00:1 jest dokładnie równy minimalnej wartości. Ocena nie oznacza zatwierdzenia całego pola ani innych aspektów sygnalizowania stanu.
3. **Nie jest to samo w sobie naruszenie 1.4.11.** Element rzeczywiście nieaktywny jest wyłączony z tego wymagania dla komponentów, co nie usprawiedliwia słabego kontrastu po ponownym uaktywnieniu.
4. **Nie.** Ozdobna strzałka nie jest potrzebna do rozpoznania funkcji lub stanu, zatem sam ten współczynnik nie dowodzi naruszenia 1.4.11. Kontrast napisu wymaga odrębnego sprawdzenia według 1.4.3; nie można go obliczyć z kontrastu strzałki ani potwierdzić na podstawie słowa „czytelny”.

## Kryteria (8 pkt)

- **2 pkt:** poprawna ocena 2,99 bez zaokrąglenia (1), poprawka dotycząca właściwej pary kolorów (1).
- **2 pkt:** poprawna ocena równości 3,00 (1), wskazanie, że dotyczy wskaźnika i jego tła (1).
- **2 pkt:** brak naruszenia z samego pomiaru (1), uzasadnienie wyjątkiem elementu nieaktywnego (1).
- **2 pkt:** poprawne rozpoznanie dekoracji (1), odrębna ocena napisu bez deklarowania zgodności z braku danych (1).

**Źródła:** [W3C WAI, WCAG 2.2 SC 1.4.11: Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) oraz [SC 1.4.3: Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).

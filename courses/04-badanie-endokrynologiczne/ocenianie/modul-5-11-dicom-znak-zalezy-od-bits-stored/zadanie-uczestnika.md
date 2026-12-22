# 5.11. Gdzie jest bit znaku próbki DICOM? (8 punktów)

**Cel:** wyjaśnij, dlaczego pozycja bitu znaku zależy od liczby zapisanych bitów, a nie od rozmiaru miejsca na całą próbkę.

W fikcyjnych danych całkowitoliczbowych DICOM tryb ze znakiem jest określony przez Pixel Representation = 1. Dla B zapisanych bitów znak wynika z najwyższego z nich. Gdy ten bit wynosi 1, od nieujemnej wartości tych samych bitów odejmujemy 2 do potęgi B. Na przykład przy 8 zapisanych bitach wzorzec 1111 1111 ma wartość 255 bez znaku i 255 − 256 = −1 ze znakiem.

A i B mają po 16 bitów przydzielonych, lecz różnią się polem Bits Stored. Obie mają Pixel Representation = 1. Dla pola wartości po pominięciu niewykorzystywanych bitów:

- A: 12 bitów zapisanych, wzorzec 0111 1111 1111 (2047 bez znaku).
- B: 11 bitów zapisanych, wzorzec 111 1111 1111 (2047 bez znaku).

1. Wskaż pozycję bitu znaku w A i B, licząc od zera od najmniej znaczącego bitu. (2 pkt)
2. Oblicz odczyt A i B ze znakiem. Pokaż, dlaczego wyniki się różnią. (4 pkt)
3. Oceń twierdzenie: „Pole 16 bitów i ta sama liczba 2047 wystarczą, by ustalić wynik w obu próbkach”. Podaj potrzebną dodatkową informację i jedno ograniczenie wnioskowania z odczytanej liczby. (2 pkt)

[Źródło: DICOM PS3.5, §8.1.1–8.1.2](https://dicom.nema.org/medical/dicom/current/output/chtml/part05/chapter_8.html).

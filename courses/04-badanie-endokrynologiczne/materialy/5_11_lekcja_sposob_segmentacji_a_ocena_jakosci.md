# 5.11. Sposób utworzenia segmentu a jego jakość

**Cel:** rozpoznasz trzy sposoby zapisania pochodzenia segmentu w DICOM i nie pomylisz tej informacji z oceną jego poprawności.

## Teoria

Segment to oznaczony fragment obrazu, np. maska pokazująca, które pola modelu zaliczono do wybranego obszaru. Pole DICOM `Segment Algorithm Type` (0062,0008) informuje, jak utworzono dany segment: `AUTOMATIC` oznacza segment obliczony, `SEMIAUTOMATIC` segment obliczony z udziałem użytkownika, a `MANUAL` segment wprowadzony przez użytkownika. Samo odczytanie wyniku po wygenerowaniu nie jest udziałem w jego obliczeniu. Typ nie mówi, czy ktoś sprawdził granicę ani czy granica odpowiada temu, co miała oznaczać.

## Przykład rozwiązany

Na papierowym modelu wzorzec składa się z czterech pól: **A, B, C, D**. Program sam oznaczył **A, B, C, E**. Prowadząca obejrzała wynik, niczego nie zmieniając. Sposób utworzenia nadal odpowiada `AUTOMATIC`. Porównanie ze wzorcem ujawnia dwa rozbieżne pola: brakuje D, a E zaznaczono dodatkowo. Liczba zaznaczonych pól nadal wynosi cztery, więc sama liczebność nie wystarcza do sprawdzenia zgodności.

## Ćwiczenie samodzielne

Dla wszystkich trzech masek wzorcem jest **B, C, D**. Określ typ powstania każdej maski i wypisz pole brakujące lub nadmiarowe względem wzorca.

| Maska | Jak powstała | Pola |
| --- | --- | --- |
| 1 | Osoba wpisała każde pole ręcznie; aplikacja tylko zapisała jej wybór. | B, C |
| 2 | Osoba podała pole startowe, z którego program obliczył resztę maski. | B, C, D, E |
| 3 | Program wyznaczył maskę bez udziału osoby; osoba obejrzała ją dopiero po zakończeniu. | B, C, D |

Czy z tych trzech kart można wnioskować, że jeden sposób tworzenia segmentów jest zawsze dokładniejszy?

## Odpowiedź i uzasadnienie

1. **`MANUAL`**. Brakuje D; nie ma pola nadmiarowego. Zapis wyboru przez aplikację nie zmienia ręcznego sposobu zaznaczenia.
2. **`SEMIAUTOMATIC`**. E jest nadmiarowe; brakujących pól nie ma. Wskazanie pola startowego wpłynęło na obliczenie maski.
3. **`AUTOMATIC`**. Żadne pole nie jest brakujące ani nadmiarowe. Obejrzenie już obliczonej maski nie zmienia sposobu jej utworzenia.

Maska 3 jest zgodna z tym konkretnym wzorcem. Nie daje to podstaw do oceny innych masek ani do ogólnego porównania metod. Bez wzorca lub odrębnej udokumentowanej oceny można podać sposób utworzenia, ale nie stwierdzić poprawności.

Wyłącznie papierowy model edukacyjny; to nie jest instrukcja interpretacji obrazu pacjenta.

- [Program kursu: moduł 5.11](../course.md)
- [DICOM PS3.3, C.8.20.4: Segment Description Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.20.4.html)

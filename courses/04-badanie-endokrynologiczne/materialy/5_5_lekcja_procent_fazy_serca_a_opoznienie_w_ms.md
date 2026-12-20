# 5.5. Procent fazy serca to nie opóźnienie w milisekundach

**Cel:** przeliczyć nominalne położenie czasowe klatki w cyklu i wskazać, kiedy sama liczba milisekund nie wystarcza do porównania dwóch klatek MR.

## Teoria

W makrze synchronizacji kardiologicznej DICOM pole `Nominal Cardiac Trigger Delay Time (0020,9153)` opisuje nominalny odstęp w milisekundach od poprzedniego załamka R do czasu odniesienia klatki. `Nominal Percentage of Cardiac Phase (0020,9241)` podaje nominalne położenie jako część nominalnego odstępu R–R: **100 × opóźnienie nominalne / nominalny odstęp R–R**. Pole procentowe jest wymagane, gdy służy jako indeks wymiaru, i może wystąpić również w innych przypadkach. Odczytu nominalnego nie należy utożsamiać z rzeczywiście zmierzonym opóźnieniem; dla niego makro ma odrębne pole `Actual Cardiac Trigger Delay Time (0020,9252)`.

## Rozwiązany przykład

W dwóch fikcyjnych klatkach opóźnienie nominalne wynosi **300 ms**. W A odstęp nominalny R–R to **600 ms**, w B **1000 ms**. A wypada nominalnie w **50%**, B w **30%** cyklu. Taka sama liczba milisekund nie oznacza tej samej fazy procentowej ani nie pozwala wnioskować o wyglądzie obrazu.

## Zadanie samodzielne

- C: opóźnienie nominalne 180 ms, nominalny odstęp R–R 720 ms.
- D: opóźnienie nominalne 240 ms, nominalny odstęp R–R 960 ms.
- E: znamy tylko opóźnienie nominalne 240 ms, nie mamy odstępu R–R ani pola procentowego.

1. Oblicz procent dla C i D. Czy te klatki mają identyczne opóźnienie w ms?
2. Czy można przypisać E taki sam procent jak D?
3. Czy obliczona wartość potwierdza rzeczywisty czas wyzwolenia albo rozpoznanie?

### Odpowiedź i uzasadnienie

1. **C: 25%. D: 25%.** Opóźnienia nominalne są różne, odpowiednio 180 i 240 ms. Różne mianowniki dają w tym przykładzie ten sam udział.
2. **Nie.** Nie znamy mianownika w E. Brak pola procentowego nie oznacza zera; jeśli ma ono służyć jako indeks wymiaru, trzeba zweryfikować kompletność obiektu.
3. **Nie.** To nominalne metadane położenia klatki. Rzeczywisty czas i interpretacja obrazu wymagają odrębnych informacji. Ćwiczenie nie zawiera zaleceń dotyczących wykonania badania.

[Źródło: DICOM PS3.3, tabela C.7.6.16-8 i opis relacji czasowych](https://dicom.nema.org/medical/dicom/2026c/output/chtml/part03/sect_C.7.6.16.2.html#sect_C.7.6.16.2.7).

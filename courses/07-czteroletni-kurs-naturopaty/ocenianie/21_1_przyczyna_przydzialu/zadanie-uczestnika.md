# 21.1 · Zadanie sprawdzające: przyczyna przydziału a obserwowane następstwo

**Forma:** papierowy pakiet oceniania do recenzji, sześć stacji oraz odrębny bank GIFT. Powiązanie z tematem farmakologii i farmakoterapii ogranicza się do krytycznego rozumienia informacji o ryzyku i związku przyczynowym. Wszystkie dane są wymyślonymi kartkami o papierowych makietach przeznaczonych na wystawę, nie dotyczą rzeczywistych osób, zdrowia, produktów leczniczych, substancji, procedur, badań, dawek, diagnoz ani terapii. Nie przeprowadzamy rzeczywistych doświadczeń. Model nie jest algorytmem decyzji klinicznych ani oceną skuteczności czegokolwiek medycznego. Wymaga recenzji dydaktycznej; nie zaimportowano do Moodle.

## 🎯 Kompetencja

Po wykonaniu zadania uczestnik powinien potrafić:
- oddzielić przyczynę przydzielenia umownego oznaczenia od późniejszego następstwa,
- odczytać zróżnicowanie grup przed przydziałem,
- wyjaśnić, dlaczego proste zestawienie obserwowanych proporcji może przedstawiać mieszankę różnych populacji,
- wskazać brak wspólnego obszaru porównania i nie utożsamiać braku danych z wynikiem zerowym,
- zapisać ograniczony wniosek, nie zastępując go nieuprawnionym twierdzeniem przyczynowym.

## 📖 Model

Na fikcyjnej wystawie makiet papierowych znajdują się egzemplarze z dwóch kategorii: S — szczegółowe modele i P — proste modele. Umowna naklejka A lub B nie jest żadnym rzeczywistym produktem ani działaniem biologicznym. Oznacza tylko zapis kategorii przydziału. Wynik Y = 1 to odnotowany brak elementu dekoracyjnego w opisie wystawowym, Y = 0 oznacza odnotowany komplet dekoracji. Mamy także kartki z nieustalonym wynikiem „?”. Różne dekoracje nie oznaczają zagrożenia dla ludzi. Ćwiczenie ma pomóc odróżnić mechanizmy generowania danych.

Przydział naklejki może być związany z wcześniejszą kategorią makiety. Jeśli S częściej otrzymuje A, a jednocześnie niezależnie od naklejki makiety szczegółowe częściej mają niekompletne dekoracje, suma wyników Y może być inna w A i B nawet wtedy, gdy wewnątrz obu kategorii odsetki są identyczne. W farmakoepidemiologii podobna trudność jest opisywana jako confounding by indication — zakłócenie związane z przyczyną wyboru danej ekspozycji. Wykorzystujemy wyłącznie ogólny sens pojęcia zgodnie z podręcznikiem ENCePP, bez odtwarzania przykładów medycznych i bez omawiania rzeczywistych interwencji. 

W modelu L jest kategorią przed oznaczeniem, E jest zapisaną naklejką A lub B, Y późniejszym wynikiem opisu makiety. Można narysować graf hipotezy L→E oraz L→Y. Współistnienie tych dwóch strzałek otwiera możliwość zakłócenia obserwowanego zestawienia E z Y. Czy dodatkowo istnieje strzałka E→Y, nie rozstrzyga sama tabela. Nie twierdzimy, że w świecie każda zmienna związana z E i Y jest przyczyną obu. W naszych zadaniach role są przyjętymi elementami fikcyjnego opisu. W rzeczywistej analizie wymagałyby niezależnego uzasadnienia.

```mermaid
flowchart TD
    L["L: wcześniejsza kategoria makiety"]
    E["E: etykieta A/B"]
    Y["Y: późniejszy wynik opisu"]
    L --> E
    L --> Y
    E -. "hipoteza, nie dowód" .-> Y
```

Alternatywa: wcześniejsza kategoria makiety może wiązać się zarówno z etykietą, jak i późniejszym brakiem dekoracji. Związek etykiety z wynikiem jest odrębną hipotezą. [Autorski SVG](mapa_przyczyny_przydzialu.svg). [H5P uzupełniające](../../h5p/21_1_mapa_przyczyny_przydzialu.h5p) to nieoceniane przygotowanie, cztery hotspoty, slajdy, oryginalny GIF czterofazowy, bez pętli, alternatywa tekstowa. Nie importowano pakietu ani GIFT, nie testowano renderu w Moodle.

## 🧩 Przykład rozwiązany

| Kategoria L | A: wszystkie | A: Y=1 | B: wszystkie | B: Y=1 |
|---|---:|---:|---:|---:|
| P | 10 | 2 | 40 | 8 |
| S | 40 | 20 | 10 | 5 |
| Razem | 50 | 22 | 50 | 13 |

W A odnotowano 22/50 = 44%, w B 13/50 = 26%. Różnica to 18 punktów procentowych w obserwowanej mieszance. Dla kategorii P oba odsetki są równe 20%, dla S oba równe 50%. W A udział S jest większy niż w B (40/50 kontra 10/50). Zgodność porównań w warstwach nie dowodzi braku wszystkich przyczynowych różnic, ponieważ w modelu nie sprawdzono innych możliwych cech. Możemy jednak wykazać matematycznie, że sama odmienna kompozycja znanej kategorii wyjaśnia różnicę sum przy identycznych odsetkach warstwowych.

Jeżeli przyjmiemy do porównania umowną wspólną mieszaninę połowy P i połowy S, w obu grupach otrzymamy 0,5×20% + 0,5×50% = 35%. To wynik przeliczenia dla jawnie zdefiniowanej mieszanki, nie nowo zaobserwowany wynik i nie przesądza o przyczynowości. W tym zadaniu mamy obsadzone obie kategorie w obu grupach. Jeżeli w innej tabeli jedna komórka nie ma żadnych egzemplarzy, nie można w ten sam sposób obliczyć jej odsetka, chyba że podano dodatkowe założenie; wtedy wynik byłby warunkowy. Uczestnik powinien podawać mianowniki, ale celem nie jest wyłącznie rachunek procentów. Najważniejsze jest wyjaśnienie, skąd bierze się odmienny skład grup oraz granice wnioskowania.

## 📝 Zestaw oceniany: sześć stacji

### A. Odwrócenie obserwowanej różnicy

| L | A razem | A Y=1 | B razem | B Y=1 |
|---|---:|---:|---:|---:|
| P | 10 | 1 | 40 | 8 |
| S | 40 | 16 | 10 | 5 |

Przydział naklejki odbył się po oznaczeniu wcześniejszej kategorii L. Oblicz odsetek w każdej kategorii i dla całych grup, wyraźnie zapisując mianownik. Ustal kierunek różnicy A minus B w każdej kategorii oraz w łącznym zestawieniu. Wytłumacz, w jaki sposób odmienny skład kategorii może zmienić kierunek obserwowanej różnicy po agregacji. Następnie policz dla obu grup umowne odsetki we wspólnej mieszance 50% P i 50% S. Zapisz osobno różnice warstwowe i wspólne przeliczenie, odróżniając je od wartości rzeczywiście zaobserwowanych. Czy wynik tabeli wystarcza do udowodnienia przyczynowej przewagi jednej etykiety? Uzasadnij bez domyślania się innych cech makiet.

### B. Brak wspólnej kategorii

| L | A razem | A Y=1 | B razem | B Y=1 |
|---|---:|---:|---:|---:|
| P | 12 | 3 | 0 | 0 |
| S | 8 | 4 | 20 | 10 |

W notatce roboczej wpisano „B osiąga 0% w P”. Popraw to zdanie i oblicz odsetki tylko tam, gdzie mianownik jest dodatni. Czy można wykonać wspólne przeliczenie 50% P i 50% S bez dodatkowych założeń? Które porównanie jest dostępne bezpośrednio? Wskaż wartość dla S w obu grupach oraz opis braku porównania w P. Napisz, dlaczego wpis Y=1 równy zero przy braku egzemplarzy nie jest obserwacją zerowego odsetka. Przygotuj krótkie neutralne podsumowanie, w którym nie imputujesz wartości dla B/P na podstawie B/S, A/P ani łącznego odsetka B.

### C. Różne prawdopodobne wyjaśnienia

Dwie plansze zawierają identyczne podsumowanie: A 12/30, B 6/30 odnotowanych braków elementu. Nie podano L. W planszy C1 przydział etykiety zależał od wcześniejszej kategorii złożoności; w planszy C2 nie ma opisu przyczyny przydziału. Naszkicuj dwa możliwe zestawy warstw P/S zgodne z łącznymi liczbami. W jednym niech odsetki w każdej porównywalnej warstwie będą równe między A i B, a różnica wynika z kompozycji; w drugim niech kompozycja będzie taka sama, ale odsetki różne. Nie musisz używać tych samych liczebności warstw w obu przykładach, zachowaj łączne 30 i liczniki 12, 6. Opisz, dlaczego żaden z zaproponowanych rozkładów nie jest dowiedzionym faktem o planszy C1 albo C2. Rozdziel jawnie możliwe wyjaśnienie od potwierdzonego zdarzenia.

### D. Czas przydziału i opisu

Przyjmij cztery fikcyjne karty:

| Obiekt | Kategoria L | E | Y |
|---|---|---|---|
| D1 | S przed oznaczeniem | A po kategorii | 1 po A |
| D2 | P przed oznaczeniem | B po kategorii | 0 po B |
| D3 | S przed oznaczeniem | A po opisie Y | 1 przed A |
| D4 | P przed oznaczeniem | A, moment nieustalony | 0, moment nieustalony |

Ustal, w których kartach dostępna jest kolejność L, E, Y, a w których nie. Nie łącz D3 automatycznie z D1 w analizie opisu późniejszego następstwa. W D3 wpis Y pojawia się przed przydziałem A. Czy można go uznać za następstwo wcześniejszej etykiety A na podstawie tej kartki? Wyjaśnij dlaczego sama informacja o kolejności w D1 i D2 jest konieczna dla określonego rozumowania, ale nie jest wystarczająca do potwierdzenia przyczynowości. Zapisz status D4, bez wnioskowania o kolejności z układu kolumn.

### E. Niepełne wyniki

| L | A wszystkie | A Y=1 | A Y=0 | A ? | B wszystkie | B Y=1 | B Y=0 | B ? |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| P | 10 | 2 | 6 | 2 | 10 | 2 | 8 | 0 |
| S | 10 | 4 | 4 | 2 | 10 | 4 | 5 | 1 |

Dla każdej komórki najpierw oblicz odsetek wyłącznie wśród kart z ustalonym Y. Podaj mianownik. Następnie określ zakres możliwego odsetka wśród wszystkich kart, przyjmując kolejno, że wszystkie brakujące wyniki są 0 i że wszystkie są 1. Nie twierdź, że którakolwiek skrajna możliwość jest stanem faktycznym. Porównaj tylko granice wynikające z tych założeń. Dla P oraz S napisz osobne wnioski o dostępności porównania, brakach i możliwych wartościach. Zastanów się, jak niewiadome mogą współistnieć z błędem kompozycji i dlaczego rozwiązanie jednego problemu nie rozwiązuje automatycznie drugiego.

### F. Raport do recenzji

| L | A razem | A Y=1 | B razem | B Y=1 |
|---|---:|---:|---:|---:|
| P | 15 | 3 | 30 | 6 |
| S | 30 | 15 | 15 | 9 |

Autor gotowej kartki stwierdził: „A jest gorsza, ponieważ ma większą liczbę niekompletnych makiet”. Sprawdź najpierw, czy twierdzenie o większej liczbie w ogóle jest prawdziwe. Oblicz odsetki łączne i warstwowe, a potem wspólną mieszankę 50% P, 50% S. Przedstaw różnicę między liczbą, odsetkiem, składem grup i hipotezą przyczynową. Przygotuj nowy raport z trzema częściami: fakty obserwowane, informacja o przyczynie przydziału lub braku takiej informacji, ograniczenia wniosków. Wskaż, że model L obejmuje tylko jedną kategorię i nie dowodzi równoważności innych cech. Zadbaj o neutralny styl bez oceniania autorów, osób lub jakiegokolwiek produktu rzeczywistego.

## Ocena

Każda stacja 2 punkty według odrębnego klucza (łącznie 12). GIFT osobno, 12 pytań z feedbackiem. H5P to materiał przygotowawczy, nie dodatkowy egzamin. Przed udzieleniem odpowiedzi nie otwieraj klucza. Przedstaw pełne uzasadnienie i zachowaj nieustalone wartości. Model dotyczy wyłącznie makiet.

## Źródła pojęciowe i media

[ENCePP, rozdział 6](https://encepp.europa.eu/encepp-toolkit/methodological-guide/chapter-6-methods-address-bias-and-confounding_en) (EN) oraz [Hernán i Robins, Causal Inference: What If](https://www.hsph.harvard.edu/miguel-hernan/wp-content/uploads/sites/1268/2024/01/hernanrobins_WhatIf_2jan24.pdf) (EN, 2024) — wyłącznie kontekst metodologiczny, bez przykładów medycznych. [UMC Utrecht, Confounding](https://www.youtube.com/watch?v=q3AMKDwKm6s) 20.03.2023, EN; [NTU OCW, Chin-Kuo Chang, Principles of Epidemiology 05](https://www.youtube.com/watch?v=J1o77mx6yfg) 5.09.2024, EN, licencja ograniczona do NTU OCW; [Gemma Sharp, University of Bristol, Distinguishing correlation from causation](https://www.youtube.com/watch?v=4Wx-a3Qh37w) 10.03.2020, EN. Metadane publiczne sprawdzone, nagrań nie oglądano ani nie kopiowano, licencje ponownego użycia niepotwierdzone. Nie są wymagane do zadania. Nie wykonujemy żadnych rzeczywistych badań ani procedur.

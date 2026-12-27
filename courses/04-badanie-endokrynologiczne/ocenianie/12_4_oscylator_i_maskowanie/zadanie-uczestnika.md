# 12.4 — Zadanie oceniane: rytm wewnętrzny, synchronizacja i maskowanie

Moduł 12, temat [Sen i rytmy okołodobowe](../../12_4_sen_i_rytmy_okolodobowe.md). Materiał ćwiczy rozumienie dwóch odmiennych mechanizmów opisu rytmów, wyłącznie na fikcyjnych papierowych sekwencjach. Nie zawiera danych o osobach, godzin rzeczywistych, procedur badania snu, praktyk ekspozycji na światło ani zaleceń dotyczących zdrowia. Nie próbujemy zmieniać rytmów biologicznych. Umowny takt t to kolejna pozycja na kartce, nie jednostka czasu biologicznego.

## 🎯 Cel i organizacja

Uczestnik rozpoznaje różnicę między własną sekwencją oscylatora a zewnętrznym cyklem, między sygnałem obserwowanym i mechanizmem jego powstania. Potrafi wyjaśnić, że podobny przebieg może być skutkiem synchronizacji stanu wewnętrznego albo bezpośredniej zmiany obserwowanego wyjścia. Umie zapisać hipotezy zgodne z kartami i wskazać brakujące rozróżnienie bez wnioskowania ponad dane.

Pracuj na czterech arkuszach. Każda stacja zawiera sześć podzadań za jeden punkt (24 punkty łącznie). Każde rozwiązanie ma zawierać odwołanie do określonej karty lub konkretne obliczenie. Sam poprawny numer pozycji bez uzasadnienia może być oceniony częściowo. Nie potrzebujesz odtwarzać interaktywnego materiału, aby wykonać zadanie. Można odpowiadać tekstem, tabelą lub rysunkiem z podpisanymi symbolami.

## 1. Teoria: trzy warstwy

Rytmy okołodobowe są przykładami cyklicznych zjawisk biologicznych. NIGMS opisuje zegary biologiczne jako systemy regulujące rytmiczność organizmu i wrażliwe na sygnały środowiskowe, ale nie każda obserwowana okresowość musi być pełnym odzwierciedleniem wewnętrznego zegara. W badaniach nad oscylatorami rozróżnia się synchronizację (entrainment), czyli dopasowanie własnego rytmu do cyklicznego odniesienia z utrwaloną relacją fazową, oraz maskowanie (masking), które zmienia wyrażenie rytmu bez koniecznej zmiany stanu wewnętrznego. Praca badawcza Roenneberga i współautorów z 2005 r. przedstawia tę różnicę w kontekście modelu zegara Neurospora. Nie odtwarzamy jej eksperymentów; niżej stosujemy abstrakcyjny model kartek.

Warto oddzielić pojęcia: okres opisuje odstęp pomiędzy powtarzającymi się charakterystycznymi zdarzeniami, faza oznacza położenie zdarzenia w danym cyklu liczonym względem określonego początku, a amplituda dotyczy wielkości zmiany. Zmiana miejsca maksimum w obserwowanym sygnale może wynikać z różnych mechanizmów. Sama zgodność okresu w krótkiej obserwacji nie dowodzi synchronizacji przyczynowej: oscylator niezależny może przypadkowo mieć taki sam okres jak odniesienie.

W papierowym modelu używamy trzech niezależnych wierszy:

| Symbol | Warstwa | Znaczenie |
|---|---|---|
| R(t) | Zewnętrzny znacznik odniesienia | Pozycje, w których zapisano 1 zamiast 0 |
| O(t) | Wewnętrzny stan modelowego oscylatora | Umowny znak 1 oznacza zdarzenie własnego rytmu |
| Y(t) | Znak widoczny na kartce odbiorcy | Może być równy O lub wynikać z innego jawnego przekształcenia |
| ? | Brak odczytu | Nieuprawnione jest podstawienie 0 |

Reguła S (uproszczony model synchronizacji): O ma stale określoną relację względem R; Y = O. Reguła M (uproszczony model maskowania): O pozostaje opisany oddzielnie, a Y = R w umownej przesłoniętej części kartki. Jest to celowo skrajna, łatwa do analizy reguła symboliczna, nie fizjologiczne równanie maskowania. Reguła N: O i R mają przypadkowo takie same pozycje w widocznym oknie, a Y = O; żadna reguła zależności O od R nie została podana. Możliwe jest też współistnienie różnych mechanizmów, gdy zarówno O, jak i relacja Y do O ulegają zmianie. Nie zakładamy, że tylko jeden mechanizm może występować w rzeczywistości.

![Dwa modele: identyczne znaki Y przy różnych znakach O; po ujawnieniu warstwy widać różnicę.](../../materialy/12_4_oscylator_i_maskowanie.svg)

```mermaid
flowchart TD
 R[Znacznik R] --> S[Model S: relacja rytmu O do R]
 S --> Y[Widoczna warstwa Y]
 R --> M[Model M: bezpośrednie przesłonięcie Y]
 O[Oddzielny rytm O] --> M
 M --> Y
 Y --> Q{Czy podano warstwę O?}
 Q -->|nie| B[Możliwe różne modele]
 Q -->|tak| A[Porównaj zapis O i Y]
```

Alternatywa: model S wiąże stan O z cyklem R i pokazuje Y równy O; model M zachowuje odrębny O i zastępuje Y znacznikami R. Sam widok Y może być jednakowy. Dodatkowe informacje o O pomagają odróżnić modele wyłącznie w granicach tych definicji.

## 2. Rozwiązany przykład W

Indeksy w umownym oknie W to 0–11. R posiada znaki 1 na pozycjach 0, 4, 8, a wszystkie pozostałe są 0. Dwa modele mają następujące dane:

| Karta | R = 1 | O = 1 | Y = 1 |
|---|---|---|---|
| W-S | 0, 4, 8 | 0, 4, 8 | 0, 4, 8 |
| W-M | 0, 4, 8 | 1, 6, 11 | 0, 4, 8 |

Każdy wiersz to kompletny spis pozycji z jedynkami; pominięte pozycje w tej tabeli wynoszą zero. W obu kartach Y jest taki sam i ma odstępy 4, 4. W-S podaje jawne O identyczne z R; zgodnie z regułą S oznacza to model stanu O zsynchronizowanego z R przy zerowej różnicy pozycji. W W-M O ma odstępy 5, 5; widok Y jest jednak przesłonięty w tym oknie. Gdybyśmy poznali tylko Y, oba modele byłyby zgodne z obserwacją. Nie można obliczyć okresu O z Y, dopóki nie ustalono związku tych warstw.

Karta W2 jest gotowym dodatkowym fragmentem, a nie poleceniem wykonania eksperymentu. W indeksach 12–20 w niej podano dla W-S O i Y na pozycjach 12, 16, 20. Dla W-M reguła przesłonięcia nie obowiązuje w nowym fragmencie, O i Y są na pozycjach 16, a poprzednie jedynki O to 6 i 11. Odstępy rzeczywiście wynoszą 5. R nadal jest opisany na pozycjach 12, 16, 20. Porównanie całych kart, w których znamy jawny model, pozwala stwierdzić, że różnica pochodzi z zapisu O i reguły Y. Jednak zauważmy, że w indeksie 16 oba modele ponownie pokazują jedynkę. Pojedyncza zbieżna pozycja po ujawnieniu warstwy nie rozstrzyga mechanizmu.

## 3. Stacja A — dwa przebiegi widoczne jednakowo

Okno A ma indeksy 0–14. R = 1 na pozycjach 0, 4, 8, 12. Karta A-S: O = 1 na 1, 5, 9, 13; Y = O. Karta A-M: O = 1 na 2, 7, 12; przesłona w tym oknie pokazuje Y = 1 na 1, 5, 9, 13. Poza wymienionymi pozycjami wartości są zerowe.

A1. Wypisz odstępy pomiędzy kolejnymi jedynkami R, O i Y dla obu kart. Zaznacz, że są to odstępy w taktach papierowych, a nie rzeczywista długość cyklu biologicznego.
A2. Porównaj Y obu kart. Czy ten sam zapis wystarcza do ustalenia odstępów O? Podaj konkretną parę niezgodnych wartości tej wielkości dla dwóch modeli.
A3. Dla A-S oblicz przesunięcie pozycji jedynki O względem poprzedniej jedynki R dla czterech cykli. Czy stała relacja wynika z samego widoku Y bez podanej reguły? Rozdziel opis i mechanizm.
A4. Dla A-M oblicz analogicznie różnicę pozycji O do ostatniego R dla każdej jedynki O. Czy relacja jest stała? Wyjaśnij, jak nieregularność względem R może współistnieć z regularną sekwencją Y.
A5. Ktoś otrzymał wydruk wyłącznie Y i stwierdził „wewnętrzny oscylator ma okres 4”. Ułóż poprawiony wniosek dotyczący tego, co wiadomo i co jest hipotezą. Nie dodawaj nowego faktu o O.
A6. Karta A-N ma O = Y = 1 w pozycjach 1, 5, 9, 13, lecz deklaruje niezależne powstawanie O od R. Porównaj A-S i A-N. Czy nawet znajomość takiego samego O w skończonym oknie pozwala odróżnić deklarowany mechanizm? 

## 4. Stacja B — zmiana odniesienia i dwa rodzaje przesunięcia

Przed zmianą okno 0–7 zawiera R na 0, 4. O i Y są na 1, 5. Następne gotowe karty podają R na 10, 14 i 18. Model B-S: O i Y mają pozycje 9, 12, 15, 19. Model B-M: O zachowuje pozycje 9, 13, 17, a Y przyjmuje pozycje 11, 15, 19. Nie jest to opis działania na organizmie; wszystkie pozycje są wymyślonym zapisem.

B1. W początkowym oknie oblicz relację O do R. Dla B-S porównaj pozycje 15 i 19 z R 14 i 18; wskaż, czy odpowiadają wcześniejszej relacji.
B2. W B-S oblicz odstępy O pomiędzy 5, 9, 12, 15, 19. Czy wszystkie są równe czterem? Opisz fragment przejściowy bez uznawania tego modelu za fizjologiczny opis zmiany rytmu.
B3. W B-M oblicz odstępy O od 5 do 9, 13, 17. Następnie oblicz relacje Y 11, 15, 19 do R 10, 14, 18. Jakie dwa ustalenia różnią się w zależności od analizowanej warstwy?
B4. Porównaj końcowy widok Y B-S i B-M w indeksach 14–19. Czy pokazuje tę samą listę jedynek? Jakie dane poza tym fragmentem pozwalają odróżnić karty?
B5. Karta B-X dotyczy tylko zmiany etykiety początku osi o +2; wszystkie trzy wiersze przesuwają się razem. Wyjaśnij, co stanie się z odstępami oraz relacją O–R. Dlaczego nie jest to dowód synchronizacji bądź maskowania?
B6. Zapisz dwa zdania: jedno opisujące widoczny stan po zmianie, drugie wskazujące, że mechanizm zależy od informacji o O. Oddziel ustalenie relacji fazowej od postulowania przyczyny.

## 5. Stacja C — reguła wyjścia i niepełne dane

O ma pozycje 1, 5, 9, 13; R pozycje 0, 4, 8, 12. Karta C1 definiuje Y = O. C2 definiuje Y = R. C3 definiuje symboliczną alternatywę Y = 1, jeśli O lub R mają wartość 1 (także gdy oba byłyby jedynkami). C4 definiuje Y = 1 tylko wtedy, gdy jednocześnie O i R są 1. To reguły papierowej widoczności, nie zasady fizjologiczne.

C1. Wypisz listę jedynek Y dla C1 i C2. Porównaj liczbę znaków i odstępy, a także ich położenie względem R. Czy dwie listy o jednakowym okresie mają jednakową fazę?
C2. Oblicz listę jedynek Y w C3. Wypisz kolejne odstępy. Dlaczego w widoku pojawia się więcej jedynek, mimo że O nie uległ zmianie?
C3. Co będzie widać w C4? Czy otrzymany brak jedynek oznacza, że model O nie ma własnego rytmu? Wyjaśnij rolę reguły widoczności.
C4. Karta C5 ma regułę taką jak C1, ale na pozycji 5 wpis O = ?; pozostałe wartości są znane. Wypisz znane jedynki Y i zaznacz brak. Czy można podać odstęp 8 pomiędzy pozycjami 1 i 9 jako pewny odstęp kolejnych zdarzeń O?
C5. Karta C6 zawiera Y = 1 w pozycjach 0, 4, 8, 12, a wszystkie O są ?. R jest znane. Podaj dwa odmienne modele zgodne z danymi, odwołując się do wcześniej opisanych reguł. Nie zastępuj nieznanych wartości przez zera.
C6. Przygotuj krótkie porównanie czterech reguł C1–C4: zmiana w widocznym Y, niezmieniony O i granica wnioskowania. Nie przypisuj zaburzeń zdrowotnych żadnej z kart.

## 6. Stacja D — opis wyniku bez nadinterpretacji

Zespół fikcyjnej biblioteki prezentuje wybrane diagramy. D1: Y na 2, 6, 10, a R na 1, 5, 9; O nieznane. D2: O na 0, 5, 10; Y = R na 1, 5, 9. D3: O = Y na 2, 6, 10, R na 1, 5, 9, bez podania reguły relacji O–R. D4 jest kopią D1 z inną paletą symboli, lecz bez nowych informacji.

D1. Zapisz odstępy Y i relację wobec R w D1. Podaj, czego nie można wywnioskować o O. 
D2. Porównaj D2 i D3. Który model zawiera wprost Y różne od O? Czy w obu przypadkach można podać okres Y? Podaj go dla każdej karty.
D3. W D3 brak reguły zależności. Czy obserwowany rytm O względem R jest zgodny zarówno z założeniem synchronizacji, jak i przypadkowej równości okresu? Dlaczego karta nie rozstrzyga przyczyny?
D4. D4 ma identyczną treść D1, ale narysowano ją innymi kolorami. Czy stanowi nowy niezależny przebieg? Jak zapewnić możliwość odczytu bez koloru? 
D5. Zapisz brakujące informacje, które należałoby znać, aby odróżnić dwie hipotezy w ramach papierowego modelu. Nie proponuj rzeczywistych doświadczeń czy badań. Ogranicz się do pól na dodatkowych fikcyjnych kartach, np. warstwa O, reguła Y, zakres i odniesienie.
D6. Napisz końcowe cztery zdania: okres obserwowany, relacja wobec R, znajomość lub brak O oraz granica interpretacji. Zrób to dla D1 i oprzyj każde zdanie na określonej karcie.

## 📌 Materiały

[Interaktywna infografika H5P](../../h5p/12_4_oscylator_i_maskowanie.h5p): cztery hotspoty, cztery fazy odkrywania, autorski GIF 4 klatki po 1,8 sekundy bez pętli i trzy pytania formatywne z informacją zwrotną. Alternatywa: przykład W i tabele. Walidacja statyczna pakietu, bez importu i renderu Moodle. Formalny bank 12 pytań GIFT jest osobnym zestawem w question-bank/12_4.gift.

Źródła zweryfikowane 27.12.2026: [NIGMS, Circadian Rhythms](https://www.nigms.nih.gov/education/fact-sheets/Pages/circadian-rhythms), EN; [Roenneberg i in., Demasking biological oscillators](https://pmc.ncbi.nlm.nih.gov/articles/PMC1140435/), 2005, EN, pierwotne badanie naukowe; stosujemy tylko rozróżnienie pojęć. Nie kopiujemy materiału ani nie odtwarzamy metod badań.

Multimedia, wyłącznie metadane publiczne sprawdzone bez odtwarzania i bez potwierdzenia licencji reprodukcji: Szwecja EN, Nobel Prize 2017, [Michael Rosbash, The Circadian Clock](https://www.youtube.com/watch?v=0X2jY8isna8); USA/Chiny EN, Nobel Prize 2018, [Michael Young, Genes that Regulate Sleep and Circadian Rhythms](https://www.youtube.com/watch?v=AIB3E70QzEY); Szwecja/USA EN, [2017 Nobel Lectures in Physiology or Medicine](https://www.youtube.com/watch?v=U1r6GyifrE8) (Hall, Rosbash, Young). Trzeci link zawiera również drugi występ Rosbasha z pierwszego linku; nie traktujemy nagrania zbiorczego jako niezależnego źródła. Nie wymagamy oglądania żadnego nagrania.

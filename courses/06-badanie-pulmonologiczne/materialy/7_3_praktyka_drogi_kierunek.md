# 7.3 — Ćwiczenie formujące: połączenie, kierunek, skrzyżowanie i droga na planszy

**Moduł 7, temat 7.3: choroby naczyniowe płuc.** Cel związany z metadanymi kursu: odczyt struktury sieci i malformacji jako pojęć przestrzennych, bez klasyfikowania ani interpretowania rzeczywistych obrazów. Samodzielna praktyka logiczna, 60–80 min, nieoceniana. Wszystkie plansze są fikcyjnymi schematami ruchu papierowych żetonów w grze, bez reprezentacji ciała, naczyń, krwi, wyników, wartości klinicznych lub realnych danych. Nie jest to ćwiczenie z diagnostyki, symulacja biologiczna, instrukcja badania lub leczenia. Wymaga recenzji dydaktycznej przed użyciem w kursie.

## 🎯 Odróżnij rysunek od relacji

Przy czytaniu schematycznych ilustracji w naukach przyrodniczych ważne jest rozumienie, że pewne elementy obrazu pokazują strukturę relacji, a inne są wyborem autora: położeniem napisu, odległością na stronie, sposobem poprowadzenia linii. Podręczniki anatomii opisują układ krążenia jako sieć elementów połączonych w obiegi. W tym materiale nie analizujemy rzeczywistej sieci anatomicznej. Korzystamy z zasad grafów skierowanych przedstawianych przez MIT OpenCourseWare. Wykonujemy wyłącznie zadania formalne: ustalamy, czy na neutralnej papierowej planszy istnieje droga między dwoma oznaczonymi punktami, czy widać wspólny fragment dróg i czy geometria rysunku jest zgodna z listą relacji. Wyniku nie przenosimy na organizm, nie wnioskujemy o przepływie, parametrach, zagrożeniu ani żadnym rozpoznaniu.

| Pole | Pytanie | Jednostka odpowiedzi |
|---|---|---|
| W — węzeł | Czy oznaczenie jest zdefiniowanym punktem? | ID punktu planszy |
| K — kierunek | Czy strzałka prowadzi w wymaganym kierunku? | para uporządkowana |
| D — droga | Czy istnieje ciąg sąsiednich strzałek od startu do celu? | liczba krawędzi i lista ID |
| U — umowa | Czy krzyżujące się linie oznaczają węzeł, czy tylko skrzyżowanie graficzne? | legenda i źródłowa lista |

Graf to model wierzchołków i relacji. W wersji skierowanej strzałka S→A pozwala przejść od S do A w ramach reguł gry; sama nie oznacza A→S. Droga stanowi ciąg strzałek o kolejnych, wspólnych końcach. Kierunek ma znaczenie, nawet jeśli punkty wydają się bliskie na kartce. W zadaniach liczymy długość drogi jako liczbę krawędzi, a nie odległość fizyczną. Aby liczby nie zależały od nieograniczonego wielokrotnego okrążania cyklu, w zadaniach dotyczących liczby dróg uwzględniamy jedynie drogi bez powtarzania węzłów.

Nie każda linia krzyżująca się z inną ma z nią wspólny węzeł. Na naszej planszy węzeł jest jawnie wymieniony w tabeli i zapisany symbolem. Wersja graficzna z nieczytelnym środkiem powinna być porównana z listą strzałek. Gdy nie znamy umowy autora, nie dodajemy samodzielnie połączenia. Nie oznacza to, że każdy projekt graficzny w świecie stosuje tę samą konwencję. Właśnie dlatego stosunek rysunku do legendy jest częścią celu dydaktycznego.

![Cztery pola: węzeł, kierunek, droga i umowa graficzna](../assets/7_3_praktyka_mapa_drog.svg)

[H5P: cztery pola sieci papierowej](../h5p/7_3_praktyka_mapa_drog.h5p) — cztery hotspoty, cztery fazy nawigowane przez uczestnika, oryginalny jednokrotny GIF oraz trzy pytania z feedbackiem. Alternatywa dostępna bez animacji: opis tabeli powyżej, przykład tekstowy i stanowiska. Pakiet sprawdzono statycznie przed zapisaniem, nie potwierdzono importu ani renderu w Moodle.

## ✍️ Przykład rozwiązany: plansza z warunkiem wspólnego końca

Fikcyjna gra ma sześć punktów: S, A, B, C, D, T. Lista strzałek to S→A, S→B, A→C, B→C, B→D, C→T, D→T. Żeton tekstowy startuje w S; nie przesuwamy niczego w rzeczywistym otoczeniu. Czytelnik chce znać wszystkie dozwolone drogi do T.

```mermaid
flowchart LR
 S[S] --> A[A]
 S --> B[B]
 A --> C[C]
 B --> C
 B --> D[D]
 C --> T[T]
 D --> T
```

Alternatywa: z S można przejść do A i B; A prowadzi do C; B prowadzi do C i D; oba C i D prowadzą do T. Wszystkie punkty są oznaczone ID i żadne inne połączenie nie jest domyślne.

Najpierw rozpisujemy możliwości po pierwszej strzałce. Po S→A istnieje tylko A→C, potem C→T. Otrzymujemy S–A–C–T. Po S→B możemy wybrać B→C lub B→D, a następnie odpowiednio C→T lub D→T. W modelu istnieją trzy drogi proste, każda ma trzy krawędzie. S–A–D–T nie jest drogą, ponieważ A→D nie figuruje w liście. Samo występowanie punktów A i D w schemacie nie dowodzi ich sąsiedztwa. T→S nie jest wykazane, nawet gdy rysunek można obejrzeć od prawej do lewej.

Dwie spośród trzech dróg zawierają C→T, a jedna D→T. Jeżeli w hipotetycznej kopii planszy usuniemy C→T, choćby pozostawić wszystkie punkty, zostanie tylko S–B–D–T. Jeżeli usuniemy S→A, nie zniknie możliwość dotarcia do T, ale utracimy wariant przez A. To porównanie jest eksperymentem matematycznym na symbolach, nie opisem jakiegokolwiek obiegu biologicznego ani wnioskiem o następstwach klinicznych. Nie mamy też podstaw, by powiedzieć, ile żetonów w grze rzeczywiście dotrze do T lub w jakim czasie. Model podaje tylko istnienie relacji.

Przykładowy podpis pod diagramem: „Trzy proste drogi od S do T, z czego dwie mają wspólną końcową krawędź C→T. Nie określono czasu przejścia, obciążenia ani liczby przechodzących żetonów”. To rozróżnienie jest ważniejsze niż szybkość wypisania wariantów. Gdy w następnym arkuszu zobaczysz tę samą listę strzałek narysowaną na mniejszej powierzchni, nie traktuj krótszych linii jako dowodu na krótszy czas.

## 🧩 Pięć stanowisk praktycznych

### 1. Kierunek i osiągalność, nie wygląd

Na planszy Z występują punkty P,Q,R,S,T. Strzałki to P→Q, Q→R, R→P, Q→S, T→S. Zapisz tabelę sąsiedztwa: dla każdego punktu wypisz jego bezpośrednie cele. Wyznacz, czy P może dojść do S, S do P, T do Q, R do S. Poprzyj odpowiedzi listą drogi, kiedy istnieje, a gdy jej nie ma, podaj wszystkie osiągalne punkty po starcie, nie licząc samego startu. Czy P,Q,R tworzą cykl? Wskaż uporządkowaną listę strzałek, która to pokazuje.

Następnie przerysuj graf, umieszczając T tuż obok Q. Nie zmieniaj listy strzałek. Czy bliskość zmieni odpowiedź o T→Q? Wyjaśnij różnicę między odległością na stronie a liczbą krawędzi. Zaproponuj opis tekstowy dla osoby, która nie widzi Twojego rysunku. Zamiast „idź w prawo” użyj wyłącznie identyfikatorów i kierunków.

### 2. Skrzyżowanie nie zawsze oznacza węzeł

Na kwadratowej kartce M1 umieszczono P w lewym górnym rogu, Q w prawym górnym, R w lewym dolnym, S w prawym dolnym. Narysowano przekątne P→S oraz Q→R. Linie przecinają się w środku, lecz w tabeli M1 podano tylko cztery punkty. Na drugiej kartce M2 w środku oznaczono dodatkowy punkt X i tabelę zastąpiono listą P→X, Q→X, X→S, X→R.

| model | punkty | strzałki |
|---|---|---|
| M1 | P,Q,R,S | P→S; Q→R |
| M2 | P,Q,R,S,X | P→X; Q→X; X→S; X→R |

Policz liczbę zdefiniowanych punktów oraz strzałek w każdym modelu. Następnie dla każdego startu P i Q wypisz zbiór osiągalnych narożników. Czy w M1 P może dotrzeć do R? Czy w M2 może? Podaj drogę. Zaznacz, że zmiana wynika z jawnie zmienionych relacji, a nie z faktu, że geometrycznie linie się przecinają.

Dodatkowa karta M3 zawiera nieczytelny środek, rysunek bez tabeli. Czy masz podstawę, aby wybrać M1 albo M2? Zapisz warunkowe odpowiedzi dla obu umów. Wskaż pojedyncze pytanie do autora rysunku: czy środek jest punktem o ID i jakie są strzałki wychodzące? W ten sposób nie zastępujesz braku informacji własnym wyobrażeniem.

### 3. Wspólne odcinki różnych dróg

Na planszy N znajdują się strzałki S→A, S→B, A→C, B→C, C→E, A→D, D→E, E→T. Rysunek jest opcjonalny. Wypisz wszystkie proste drogi od S do T oraz długość każdej. Zaznacz strzałki wspólne wszystkim drogom, korzystając z przecięcia list krawędzi. Porównaj z przecięciem samych węzłów — czy oba zbiory mają tę samą postać? Ile dróg zawiera C→E, ile D→E?

Na kopii N2 usuń w abstrakcyjnym modelu E→T. Czy pozostaje droga do T? W innej niezależnej kopii N3 usuń A→D. Ile wariantów zostaje? Oba eksperymenty wykonuj zawsze na oryginalnej liście wyjściowej, nie kolejno na coraz mniejszym grafie, ponieważ wtedy odpowiesz na inne pytanie. Napisz dokładny komunikat porównawczy o liczbie istniejących dróg. Nie używaj pojęć takich jak „przepływ ustaje” lub „wydolność spada”: żaden z takich parametrów nie istnieje w tej grze.

### 4. Ten sam graf, inne długości, osobna miara

Plansza W pokazuje dwie drogi S→A→T i S→B→C→T. Wszystkie strzałki istnieją w obu wydaniach arkusza. Dodatkowo w grze każdej strzałce przypisano umowną liczbę punktów logistycznych, które służą wyłącznie do sumowania, nie odpowiadają czasowi ani wielkości fizycznej.

| strzałka | liczba punktów W1 | liczba punktów W2 |
|---|---:|---:|
| S→A | 4 | 2 |
| A→T | 5 | 2 |
| S→B | 2 | 2 |
| B→C | 1 | 1 |
| C→T | 2 | 2 |

Oblicz liczbę krawędzi i sumę punktów osobno dla obu dróg w W1 i W2. Która droga ma mniej krawędzi? Która mniej punktów w W1? Jak zmienia się to w W2? Czy lista relacji zmieniła się choćby w jednej pozycji? Napisz dwa zdania: jedno opisujące topologię, drugie opisujące punkty w określonym wydaniu. Wskaż, co stracilibyśmy z tabeli, gdybyśmy publikowali jedynie nazwę „najkrótsza droga” bez definicji miary.

Spróbuj wymyślić własne wagi, przy których obie drogi mają dokładnie siedem punktów. Nie wolno zmieniać liczby krawędzi. Wyjaśnij, dlaczego równość wartości nie zmienia tożsamości dróg.

### 5. Audyt niepełnej listy połączeń

Otrzymujesz zapis: „Wariant U ma dwie drogi z S do T”. Tabela U1 zawiera S→A, A→T, S→B, B→C oraz symbol „?” w wierszu dotyczącym C. Nie ma informacji, czy C prowadzi do T. W kopii U2 ostatni wiersz opisano potwierdzonym C→T. W trzeciej kopii U3 ostatni wiersz to potwierdzone C→S. W każdym zadaniu liczymy tylko proste drogi bez powtarzania węzłów.

Porównaj, ile dróg można potwierdzić na podstawie U1, ile istnieje w U2, ile w U3. Czy przy U1 wolno przyjąć, że symbol „?” oznacza brak relacji? Czy można powiedzieć, że w U3 jest nowa droga do T przez C, jeśli zawrócenie do S wymaga powtórzenia S? Przygotuj trzy odrębne komunikaty z podaniem źródła i ograniczenia. Zaproponuj pytanie, które nie sugeruje autorowi właściwego końca strzałki. Zrób dodatkową planszę U4, w której C→T jest potwierdzone, ale strzałka S→B odwrócona do B→S. Sprawdź, czy oba węzły pośrednie B i C są osiągalne ze startu.

Na zakończenie narysuj własną czteropunktową planszę z dwiema drogami do celu, a następnie zmień tylko kierunek jednej strzałki. Zaproś kolegę do sprawdzenia listy bez obserwowania Twojego rysunku. Jeśli dochodzicie do różnych odpowiedzi, zacznijcie od porównania tabel, nie od dyskusji o wyglądzie.

## 🔗 Źródła i multimedia

- [OpenStax — Anatomy and Physiology 2e, 20.5 Circulatory Pathways](https://openstax.org/books/anatomy-and-physiology-2e/pages/20-5-circulatory-pathways), EN, kontekst ogólnego pojęcia sieci; nie korzystamy z opisów klinicznych ani z ilustracji tej strony.
- [MIT OpenCourseWare — Mathematics for Computer Science, Readings](https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/pages/readings/), EN, semestr wiosenny 2024, rozdziały o grafach i osiągalności; tekst podręcznika opisano jako CC BY-SA. Schematy niniejsze są autorskie.
- [MIT OpenCourseWare — Lecture 14: Digraphs and DAGs](https://www.youtube.com/watch?v=E33i67e_X9Q), Erik Demaine, 22.07.2025, EN; opis CC BY-NC-SA, tylko publiczny odnośnik, nie kopiujemy nagrania.
- [Universitat Politècnica de València — Conceptos básicos de la teoría de grafos](https://www.youtube.com/watch?v=pzca71UtH-A), Cristina Jordan Lluch, 21.09.2011, ES; wprowadzenie do pojęć grafu.
- [Wszechnica FWW — O uogólnieniach kolorowań grafów](https://www.youtube.com/watch?v=kfYK1TeR5eM), Wojciech Przybyszewski, publikacja 30.03.2023, PL; ogólne pojęcia grafów, nie wszystkie części są potrzebne do ćwiczenia.

Metadane sprawdzono 26.12.2026, odtwarzania i napisów nie potwierdzono. Licencje dwóch ostatnich nagrań do ponownego użycia niepotwierdzone; podano wyłącznie linki. Nie pobieraj ani nie umieszczaj filmów w pakiecie. Można wykonać wszystkie stanowiska bez dostępu do nagrań.

Po rozwiązaniu przejdź do [klucza](7_3_praktyka_drogi_kierunek_klucz.md) i [samotestu](7_3_praktyka_drogi_kierunek_samotest.md). Nie ma punktów, ocen ani progów zaliczenia.

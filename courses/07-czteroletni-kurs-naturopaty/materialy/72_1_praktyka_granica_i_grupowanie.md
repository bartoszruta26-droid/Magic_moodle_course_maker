# 72.1 — Ćwiczenie formujące: liczba grup, podział wewnętrzny i granica

**Semestr VI, kurs czteroletni.** Samodzielny nieoceniany materiał do [Muzykoterapii medycznej i terapii dźwiękiem](../72_1_muzykoterapia_medyczna_i_terapia_dzwiekiem.md). Tematem jest rozróżnianie pojęć struktury i metrum na podstawie **niemych, statycznych diagramów geometrycznych**. Nie wykonujemy muzyki, nie tworzymy ani nie odtwarzamy motywów, melodii, nut, MIDI, sekwencji rytmicznych, nagrań, dźwięku ani działań na osobach. Nie ma tu zalecenia muzykoterapeutycznego, pomiaru słuchu, instrukcji ekspozycji czy wpływu na zdrowie. Wszystkie diagramy są autorskimi abstrakcyjnymi siatkami pól, bez skali czasu, częstotliwości, amplitudy lub przyporządkowania komórkom dźwięków. Teoretyczny zakres pojęć nie jest kompetencją terapeutyczną.

## 🎯 Umiejętności

- Rozpoznasz różnicę między liczbą grup równej wielkości a liczbą elementów wewnątrz jednej grupy.
- Odróżnisz poziom główny organizacji od niższego poziomu podziału, nie przypisując wniosków o jednym poziomie drugiemu.
- Porównasz granice dwóch podziałów tej samej siatki, określając ich część wspólną.
- Wskażesz, dlaczego samo wyróżnienie graficzne nie jest dowodem granicy grupy.
- Rozpoznasz niepełny fragment diagramu, który dopuszcza kilka różnych struktur nadrzędnych.

## 1. Pojęcia metrum z dala od wykonania muzycznego

W teorii muzyki odróżnia się regularną organizację nadrzędnych jednostek oraz ich wewnętrzny podział. W zwykłym opisie metrum prostego i złożonego chodzi o to, czy nadrzędna jednostka dzieli się zwyczajowo na dwie czy trzy części. Niezależnie od tego opis dwudzielny lub trójdzielny może odnosić się do liczby nadrzędnych jednostek w grupie wyższego poziomu. University of Puget Sound oraz podręcznik Open Music Theory rozróżniają oba wymiary. Nie wszystkie tradycje muzyczne dają się sprowadzić do tych dwóch kategorii, dlatego w tej lekcji pozostajemy przy określonym modelu dydaktycznym. Nie przytaczamy żadnych fragmentów utworów, ćwiczeń wykonawczych, zapisu nutowego ani nagrań.

Przedstawmy ideę hierarchii na nieruchomym prostokącie podzielonym na sześć identycznych kolumn. Kolumny mają identyfikatory od 1 do 6, nie odpowiadają czasowi ani żadnym zdarzeniom dźwiękowym. Granica to linia pomiędzy kolumnami, a nie dźwięk lub ruch. Jeden schemat tworzy dwie grupy po trzy kolumny. Inny tworzy trzy grupy po dwie kolumny. Oba mają ten sam obszar i sześć kolumn. Różnią się liczbą grup i zawartością każdej z nich.

| Warstwa opisu | Schemat A | Schemat B |
|---|---|---|
| Cały prostokąt | 6 kolumn | 6 kolumn |
| Liczba grup | 2 | 3 |
| Liczba kolumn w każdej grupie | 3 | 2 |
| Wewnętrzne granice grup (po kolumnie nr) | 3 | 2, 4 |

Własność 2 × 3 = 3 × 2 jest prawdziwa dla liczby wszystkich kolumn. Nie znaczy to, że dwa podziały mają tę samą strukturę. Dla każdego poziomu odrębnie wskazujemy jednostkę, liczbę grup i położenie granic. W opisie muzycznym analogicznym rozróżnieniem jest liczba nadrzędnych jednostek i rodzaj ich wewnętrznego podziału, a nie jedynie suma jednostek najniższego poziomu. Ćwiczenie nie tworzy ani nie zastępuje utworu. Analizujemy podział obszaru i jego dokumentację, nie wzorzec do wykonania.

Jeszcze inna warstwa to wyróżnienia graficzne, np. pieczęć „kontrola” na kolumnie. Pieczęć nie jest granicą, o ile legenda nie nadaje jej takiego znaczenia. Może oznaczać wybranie kolumny do obejrzenia, jej źródło lub zwykłe wyróżnienie. Jeśli oba schematy mają tę samą pozycję pieczęci, nie dowodzi to identyczności podziałów. Podobnie w opisie struktury artystycznej trzeba odróżniać warstwę organizacji od warstwy konkretnej realizacji, ale nasza zabawa nie modeluje wykonania muzyki.

## 2. Rozwiązany przykład W

Dwie statyczne płyty katalogowe mają po 12 kolumn i dwa nadrzędne prostokąty po sześć kolumn. Na płycie A każdy nadrzędny prostokąt dzieli się na dwie grupy po trzy; na B każdy na trzy grupy po dwie. Liczymy granice wewnętrzne między grupami jako numer ostatniej kolumny przed kreską. Zewnętrzną krawędź po kolumnie 12 zapisujemy osobno, nie jako dodatkową grupę.

| Poziom | A | B |
|---|---|---|
| Nadrzędne prostokąty | po 6, razem 2 | po 6, razem 2 |
| Grupy w całej płycie | po 3, razem 4 | po 2, razem 6 |
| Granice pomiędzy grupami | 3, 6, 9 | 2, 4, 6, 8, 10 |
| Granica między dwoma nadrzędnymi prostokątami | 6 | 6 |

Wspólną wewnętrzną granicą obu podziałów jest 6. Wynika to ze wspólnej organizacji nadrzędnej, mimo odmiennego grupowania wewnątrz. Gdyby nie zaznaczono nadrzędnych prostokątów, sam fakt wspólnej linii po kolumnie 6 nie wystarczyłby do uznania jej za konkretny wyższy poziom. Musimy znać legendę. Podział na grupy i podział nadrzędny są dwiema warstwami diagramu.

![Nieruchoma siatka dwunastu kolumn, podział A 4 grupy po trzy, B 6 grup po dwie, wspólne przecięcie po kolumnie 6. Bez dźwięku i czasu.](72_1_praktyka_granica_i_grupowanie.svg)

```mermaid
flowchart TD
 P["Płyta: 12 kolumn"] --> N["Dwa prostokąty nadrzędne po 6"]
 N --> A["Schemat A: w każdym dwie grupy po trzy"]
 N --> B["Schemat B: w każdym trzy grupy po dwie"]
 A --> G["Porównanie granic grup"]
 B --> G
 G --> W["Wspólna granica przy 6; odmienne granice pozostałe"]
```

Alternatywa: obie płyty mają 12 kolumn i wspólną granicę wyższego poziomu po 6. W A wewnątrz każdego prostokąta znajdują się dwie grupy po trzy, w B trzy grupy po dwie. Porównujemy nieruchome podziały obszaru, bez zdarzeń do wykonania.

## 3. Stacje samodzielnej pracy

Rysuj prostokąty o równej szerokości kolumn. Można je oglądać i opisywać w dowolnej kolejności; układ nie definiuje czasu ani odtwarzania. Jeżeli nie zaznaczono legendy, wpisz „nieznana warstwa” zamiast uznawać każdy widoczny znak za początek grupy. Nie wykonujemy klaskania, stukania, nucenia ani innej aktywności dźwiękowej. Odpowiedzi są wyłącznie opisami geometrycznymi i rachunkami grupowania.

### A — Dwa wymiary podziału

Rozważ trzy płyty o identycznych 24 kolumnach. Płyta C ma cztery prostokąty nadrzędne po sześć. W każdym są trzy grupy po dwie. Płyta D również ma cztery prostokąty nadrzędne po sześć, ale w każdym są dwie grupy po trzy. Płyta E ma dwa prostokąty nadrzędne po dwanaście, a w każdym cztery grupy po trzy.

1. Sporządź tabelę: liczba kolumn, liczba prostokątów nadrzędnych, liczba grup na prostokąt, liczba kolumn w grupie, liczba grup w całości. Poprawnie rozdziel wszystkie poziomy.
2. Które płyty mają tyle samo grup w całej płycie? Czy również mają tyle samo grup w jednym prostokącie nadrzędnym?
3. Które płyty mają wspólne granice prostokątów nadrzędnych? Wypisz je, pomijając zewnętrzną krawędź końcową.
4. Porównaj D i E na poziomie grup po trzy. Czy odczyt samego podziału na grupy wystarcza do rozróżnienia ich dwóch nadrzędnych struktur?
5. Zaproponuj czwartą płytę F z dwiema częściami nadrzędnymi po 12, lecz sześcioma grupami po dwie w każdej. Zestaw ją z C, odróżniając granice grup od granic prostokątów.
6. Zapisz dwa zdania: pierwsze o tym, czego można się dowiedzieć z samej liczby kolumn, drugie o tym, jakiej dodatkowej informacji potrzeba, by ustalić strukturę hierarchiczną. Nie nazywaj grup zdarzeniami dźwiękowymi.

### B — Granice, wspólny podział i nadmiarowe linie

Płyta G ma 30 kolumn. Schemat I tworzy grupy po sześć kolumn, schemat II grupy po dziesięć. Nie ma dodatkowej warstwy nadrzędnej pomiędzy grupą a całą płytą.

1. Wypisz wewnętrzne granice I oraz II w porządku numerów kolumn. Zewnętrzna krawędź końcowa nie jest wewnętrzną granicą.
2. Wyznacz część wspólną wewnętrznych granic. Czy wspólna końcowa krawędź po 30 oznacza obecność wspólnego wewnętrznego podziału?
3. Wypisz wszystkie linie otrzymane po nałożeniu obu podziałów na jedną siatkę. Oblicz wielkości powstałych podobszarów od lewej do prawej. Są to obszary przestrzenne, nie odcinki czasu.
4. Czy wspólne udokładnienie w zadaniu 3 daje grupy o jednakowej wielkości? Porównaj je z dodatkowym jednolitym podziałem po dwie kolumny. Wyjaśnij różnicę między dodaniem koniecznych granic a dodaniem dodatkowych linii ponad konieczne.
5. Przyjmij nową płytę H o 60 kolumnach z identycznymi regułami grupowania po sześć i dziesięć. Wskaż pierwszą wspólną wewnętrzną linię. Uzasadnij za pomocą najmniejszej wspólnej wielokrotności, nie poprzez wyliczanie tempa czy wzorca dźwiękowego.
6. Napisz, dlaczego dwóch różnych jednolitych podziałów nie zastępuje jedna średnia wielkość grupy. Porównanie ma zachować informację o granicach, a nie tylko sumę ich długości.

### C — Wyróżnienie graficzne a strukturalna granica

Katalog trzech kopert:
- J ma 12 kolumn, grupy po trzy oraz tekstową pieczęć „kontrola” na kolumnach 1 i 7.
- K ma 12 kolumn, grupy po dwie oraz te same pieczęcie „kontrola” na kolumnach 1 i 7.
- L ma grupy po trzy jak J, ale pieczęcie na kolumnach 3 i 8.

W każdej kopercie pieczęć odnosi się do kolumny, nie do linii między kolumnami. Nie oznacza akcentu dźwiękowego, tylko wyróżnienie dokumentacyjne.

1. Dla każdej koperty wypisz granice grup, a następnie osobno zbiory wyróżnionych kolumn. Nie mieszaj nazw pozycji i granic.
2. Które koperty mają dokładnie te same wyróżnione kolumny, lecz różne grupowanie? Podaj konkretną granicę, która je różni.
3. Które mają dokładnie takie samo grupowanie, lecz różne wyróżnienia? Wskaż, dlaczego odmienne pieczęcie nie zmieniają wielkości grup.
4. Zaznacz, do których grup należą pieczęcie w każdym przypadku, licząc grupy od lewej krawędzi. Porównaj J i K mimo identycznych pozycji pieczęci.
5. Na odpisie J zachowano kolumny i pieczęcie, ale usunięto linie grup. Czy na podstawie tego odpisu można jedynie z pozycji pieczęci odtworzyć podział? Wskaż dwie wcześniejsze koperty zgodne z tym ograniczonym odczytem.
6. Sformułuj notatkę, która oddziela symbol powierzchniowy od informacji o hierarchii. Wyjaśnij, dlaczego w opisie struktury artystycznej także warto pamiętać, że dostrzegalne wyróżnienie nie jest automatycznie definicją organizacji, i nie wyprowadzaj z tego żadnych skutków terapeutycznych.

### D — Wycięty fragment i nieznany początek wyższego poziomu

Koperta M zawiera kopię sześciu sąsiadujących kolumn ze środka większej płyty. Zachowano dwie wewnętrzne linie po lokalnych kolumnach 2 i 4. Nie wiadomo, czy to pełny prostokąt nadrzędny; jego granice nie zostały zachowane. Znamy tylko regułę, że wszystkie widoczne linie są granicami grup po dwie, a cały prostokąt nadrzędny mógł mieć sześć, osiem lub dwanaście kolumn.

1. Odtwórz widoczne grupy na sześciu kolumnach, zakładając, że obydwie zachowane linie są dokładnie granicami pomiędzy pełnymi grupami. Ile grup widać? Czy wynik zależy od długości całej oryginalnej płyty?
2. Zbuduj zgodną możliwość, w której widoczne sześć kolumn jest całym prostokątem nadrzędnym. Pamiętaj, że linie wyższego poziomu mogły być utracone przy kopiowaniu.
3. Zbuduj drugą zgodną możliwość, gdzie sześć kolumn to ostatnia część prostokąta o ośmiu kolumnach. Wskaż, ile kolumn pozostawało przed wycinkiem.
4. Zbuduj trzecią możliwość, gdzie wycinek to środek prostokąta o dwunastu kolumnach, a przed i po nim są pełne grupy. Wskaż jeden konkretny zgodny wybór liczby kolumn przed i po wycinku. Nie jest wymagane, by wycinek był symetryczny.
5. Wyjaśnij, dlaczego dwie linie grup po 2 i 4 potwierdzają organizację niższych grup w tym wycinku przy podanej regule, ale nie rozstrzygają liczby grup w wyższym prostokącie. Jakiego typu odrębnej dokumentacji brakuje?
6. Przygotuj krótkie podsumowanie „wiadomo — możliwe — nieustalone”. W żadnym zdaniu nie przeliczaj kolumn na rzeczywisty czas, tempo lub dźwięk.

## 4. Materiały

🧩 [H5P: niema mapa podziału i grupowania](../h5p/72_1_praktyka_granica_i_grupowanie.h5p) — cztery hotspoty, cztery przewijane statyczne plansze, oryginalny niemy GIF 300 × 160 z czterema klatkami po 1,8 s bez zapętlenia, trzy pytania i alternatywa tekstowa. Animacja odsłania porównanie nieruchomych schematów; nie reprezentuje czasu muzycznego ani nie posiada ścieżki dźwiękowej. Zadania można wykonać bez obrazów. Sprawdzenie statyczne, nie import do Moodle, nie potwierdzony render.

[Klucz i rubryka samooceny](72_1_praktyka_granica_i_grupowanie_klucz.md); [12 pytań samosprawdzenia](72_1_praktyka_granica_i_grupowanie_samosprawdzenie.gift), nie egzamin.

### Źródła i materiały multimedialne

- University of Puget Sound, [Music Theory for the 21st-Century Classroom, 4.4 Meter](https://musictheory.pugetsound.edu/mt21c/meter.html), EN, USA, dostęp publiczny; pojęcia liczby jednostek i ich podziału.
- Gotham, Hamm, Shaffer, [Open Music Theory: Simple Meter and Time Signatures](https://viva.pressbooks.pub/openmusictheory/chapter/simple-meter-and-time-signatures/), EN, międzynarodowy otwarty podręcznik; terminologia strukturalna. Nie kopiujemy przykładów muzycznych.
- MusicTheoryAcademy, [Simple and Compound Meter](https://www.youtube.com/watch?v=XF6ZS-9I918), 2022-01-11, EN; według opisu odrębne pojęcia podziału i liczby jednostek.
- Muza na szkle, Margo Promińska, [Metrum i takty — podstawy muzyki](https://www.youtube.com/watch?v=USVsi0hSKg8), 2025-09-06, PL; opis zawiera osobne fragmenty terminologii metrum i grupowania.
- Ema Taverna, [El compás: ¿Cómo se organiza el pulso musical?](https://www.youtube.com/watch?v=ocfU6gu1sUk), 2022-05-23, ES; według opisu definicje pojęć, link do materiału edukacyjnego.

Weryfikacja 27.12.2026: wyłącznie strony, tytuły i opisy, bez odtwarzania lub pobierania nagrań. Materiały multimedialne są linkami, nie zadaniami odsłuchowymi. Dostęp regionalny, napisy i prawa do ponownego użycia nagrań niepotwierdzone. Nie kopiujemy przykładów muzycznych, grafik ani ścieżek audio. Wszystkie nasze diagramy przedstawiają abstrakcyjne nieruchome podziały; brak muzyki w każdym zasobie.

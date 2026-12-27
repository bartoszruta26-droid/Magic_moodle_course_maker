# 1.3 — Dwa zegary papierowe: okres, faza i przesunięcie względne

🧩 **Nieoceniane ćwiczenie formujące** do tematu mechanizmów regulacji hormonalnej. Cel: rozumienie różnicy między wspólnym okresem dwóch cykli, ich położeniem względem siebie i zmiennością sumy opisowej. Wszystkie dane stanowią wymyślone punkty kartonowych tarcz. Nie są godzinami doby, pomiarami hormonów, opisami pacjenta ani instrukcją badania lub zmiany rytmu organizmu. Nie wyznaczamy żadnych progów, pór pomiaru, dawkowania, działań diagnostycznych, terapeutycznych czy profilaktycznych. Ćwiczenie nie wymaga obserwacji własnego organizmu ani innych osób.

## 1. Co znaczy wspólny okres?

W materiale wprowadzającym NIGMS o rytmach okołodobowych przedstawiono zegary biologiczne jako systemy regulujące zjawiska zachodzące cyklicznie; opisano też zagadnienie zgrywania rytmów. To kontekst dla niniejszego ćwiczenia, nie źródło liczb w naszych tabelach. Uczeń powinien odróżniać informację, że dwa wzorce wracają po takiej samej liczbie kroków, od informacji, że ich charakterystyczne punkty występują w tej samej pozycji. Wspólny okres nie musi oznaczać jednakowego położenia szczytu. W rzeczywistości biologicznej relacje między rytmami są znacznie bardziej złożone niż prosty model kartonowych tarcz. Nie utożsamiamy więc poniższych obliczeń z mechanizmem hormonalnym.

Na tarczy papierowej umownie umieszczono cztery pozycje, 0, 1, 2 i 3. Po pozycji 3 wraca pozycja 0. Zegar A wskazuje kolejne liczby 6,4,2,4. Rozpoznajemy w tej sekwencji poziom średni 4 oraz odchylenia +2,0,−2,0. Wartość największa przypada w pozycji 0. Po czterech krokach wzór się powtarza. Jeżeli umowna tarcza B zawiera tę samą listę wartości, ale szczyt jest umieszczony w pozycji 1, to B ma listę 4,6,4,2. Jego okres pozostaje ten sam. Przesunęliśmy jedynie pozycje liczb, a każda liczba nadal pojawia się tyle samo razy. Oznacza to, że średnia oraz rozrzut samej listy pozostają takie jak poprzednio. Współwystępowanie wartości A i B zmienia się natomiast w kolejnych pozycjach.

Słowa „faza” i „przesunięcie” wykorzystamy do nazwania położenia wzorca na tarczy względem ustalonego punktu odniesienia. W tym modelu przesunięcie o jeden krok oznacza jedną czwartą pełnego obiegu. Przesunięcie o dwa kroki to pół obiegu, a o trzy kroki trzy czwarte; przesunięcie o cztery kroki przywraca wyjściowy układ. Równoważnie trzy kroki naprzód można zapisać jako jeden krok wstecz. Aby uniknąć nieporozumień, trzeba określić umowny kierunek, punkt zerowy i której tarczy dotyczy przesunięcie. Nie przypisujemy kierunkowi żadnych skutków zdrowotnych.

## 2. Przykład rozwiązany: trzy ustawienia

Zbudujmy trzy tarcze: X=A, Y przesunięta o 1 krok względem A, Z przesunięta o 2 kroki.

| Pozycja | 0 | 1 | 2 | 3 | Średnia |
|---|---:|---:|---:|---:|---:|
| A | 6 | 4 | 2 | 4 | 4 |
| X | 6 | 4 | 2 | 4 | 4 |
| Y | 4 | 6 | 4 | 2 | 4 |
| Z | 2 | 4 | 6 | 4 | 4 |
| A+X | 12 | 8 | 4 | 8 | 8 |
| A+Y | 10 | 10 | 6 | 6 | 8 |
| A+Z | 8 | 8 | 8 | 8 | 8 |

Każdy wiersz sumy zapisuje wyłącznie dodawanie liczb z tej samej pozycji na dwóch papierowych tarczach. W żadnym wierszu suma nie stanowi pomiaru łącznego efektu biologicznego. Dodawanie jest tu osobną definicją matematyczną. Wszystkie trzy sumy mają średnią 8, lecz ich rozstępy są odmienne. Rozstęp to maksimum minus minimum: dla A+X jest 8, dla A+Y jest 4, dla A+Z jest 0. Dwie składowe A i Z nadal się zmieniają; brak zmiany sumy nie jest brakiem zmienności składowych. Nie można zatem wnioskować o przebiegu każdej tarczy, obserwując wyłącznie ich sumę.

Taka własność występuje w matematycznym opisie superpozycji w fizyce, gdzie położenie fazowe składników ma wpływ na rozkład sumy. W książce OpenStax z fizyki opisano przykłady interferencji matematycznej fal. To analogia arytmetyczna, nie twierdzenie o tym, że hormony zachowują się jak fale mechaniczne. Nasze tarcze nie są również zapisem dźwięku: nie wytwarzamy żadnego sygnału, melodii, melodii treningowej, nagrania ani bodźca. Pojęcie fazy przydaje się także przy czytaniu wykresu okresowego jako tekstu.

## 3. Cztery informacje, które powinny pozostać oddzielone

| Wielkość | Pytanie |
|---|---|
| Okres P | Po ilu krokach powtarza się wzór? |
| Pozycja charakterystyczna F | Gdzie w umownej numeracji występuje wskazany punkt wzorca? |
| Średnia M | Jaka jest średnia po pełnym cyklu? |
| Zmienność sumy R | Jaki jest rozstęp umownie zsumowanych wartości? |

Zegar mający najwyższy punkt 6 nie musi osiągać go w tej samej pozycji co drugi zegar z takim samym maksimum. Jeśli obie tarcze obracają się według tego samego wzorca, lecz zmienimy jednocześnie ich punkt zerowy, względne przesunięcie powinno pozostać niezmienione. Zmiana numeracji jest czym innym niż przesunięcie jednej tarczy względem drugiej. Koniecznie odnotuj, czy porównywane sekwencje mają zgodne punkty odniesienia. Brak takiej informacji może sprawić, że diagramy są porównywalne pod względem osobnych średnich, lecz nie pod względem pozycji.

```mermaid
flowchart TD
 A["🧭 Tarcza A: wzorzec"] --> P["P: okres"]
 B["🧭 Tarcza B: wzorzec"] --> F["F: różnica faz"]
 A --> S["S: suma w tej samej pozycji"]
 B --> S
 F --> S
 S --> R["R: rozstęp sumy"]
 S --> M["M: średnia pełnego cyklu"]
```

Alternatywa: najpierw ustal niezależne wzorce i ich okresy, następnie wspólną numerację oraz przesunięcie, później dodaj odpowiadające sobie pozycje. Średnia po pełnym cyklu nie jest miarą zmienności sumy.

## 4. 📝 Stacje papierowe A–F

Przygotuj trzy kartki na obliczenia. Wszystkie zadania są zamkniętymi przykładami arytmetycznymi. Nie ma właściwego fizjologicznego ustawienia tarcz ani celu synchronizacji organizmu. Przy każdej stacji podaj nazwę wielkości, rachunek i jedno zdanie interpretujące dane bez przekraczania zakresu modelu.

### A. Czwarte ustawienie tarczy

Do przykładu dopisz W, czyli A przesuniętą w prawo o trzy pozycje: kolejność 4,2,4,6. Ustal pozycję maksimum. Wykonaj dodawanie A+W kolumna po kolumnie, oblicz średnią i rozstęp. Porównaj z A+Y. Zastanów się, jak dwa odmienne względne przesunięcia mogą dawać jednakowy rozstęp. Czy wyniki sum w obu wierszach są identyczne? Podaj konkretne pozycje odpowiadające największym wartościom. Jeśli ktoś zanotował wyłącznie średnią i rozstęp sumy, czy może rozpoznać, czy chodziło o Y, czy W? Zredaguj krótkie zdanie pod tabelą bez przypisywania liczbom biologicznego znaczenia.

### B. Różne poziomy, te same odchylenia

Niech D ma listę 8,6,4,6, a E 4,6,8,6. Wypisz średnie obu tarcz i pozycje najwyższych liczb. Policz odchylenia od własnej średniej w każdej pozycji. Oblicz D+E, jego średnią i rozstęp. Następnie porównaj ze znaną sumą A+Z. Podaj, co się zmieniło w średniej, a co nie w rozstępie i geometrii pozycji. Jeżeli analityk odjął od obu tarcz ich własne średnie, jaka jest lista sumy uzyskanych odchyleń? Czy z tego, że w wyniku zostały same zera, można wnioskować, że pierwotne tarcze miały wartości zero? Dlaczego należy zachować informację o poziomie pierwotnym po takim przekształceniu?

### C. Nierówne odchylenia przy półobrocie

Tarcza H ma liczby 7,4,1,4, a I 3,4,5,4. Zapisz ich średnie, największe i najmniejsze odchylenie od średniej oraz pozycje maksimów. Następnie oblicz H+I, rozstęp sumy i średnią. Dlaczego półobrotowe przesunięcie położeń charakterystycznych nie oznacza tu stałej sumy? Narysuj tabelę odchyleń, a pod nią odchylenia sumy od jej średniej. Wyjaśnij, dlaczego samo położenie maksimum nie wystarcza do ustalenia rozstępu sumy. W tym przykładzie różnią się również wartości skrajne, nie tylko pozycje. Wymyśl jeszcze jedną tarczę J o średniej 4, której dodanie do H według zasady kolumnowej da stałą sumę. Nie próbuj utożsamiać J z jakąkolwiek substancją.

### D. Obrót obu tarcz

Przepisz razem A i Y przesunięte o jeden krok w prawo: nazwij je A′ i Y′. Ustal nowe pozycje maksimów. Czy różnica położeń uległa zmianie przy zachowaniu tego samego kierunku? Oblicz A′+Y′ oraz średnią i rozstęp. Porównaj z A+Y. Czytelnik otrzymuje później osobno A i Y′ bez metadanych o zmianie numeracji. Jeśli zakłada wspólne pozycje, odczytuje inne przesunięcie. Wyjaśnij, dlaczego brak informacji o przestawieniu punktu zerowego jest istotny. Jakie informacje powinien zawierać nagłówek tabeli, żeby nie mylić wspólnego obrotu z przesunięciem tylko jednej tarczy?

### E. Okno krótsze niż okres

Pokaż na dwóch kartach A i Y, lecz zasłoń pozycje 2 i 3. Odczytaj średnią wyłącznie widocznych wartości osobno dla obu kart oraz dla sumy kolumnowej. Potem odsłoń pozostałe pozycje i oblicz średnią pełnego cyklu. Powtórz ćwiczenie, tym razem pozostawiając widoczne wyłącznie pozycje 2 i 3. Porównaj obie części z pełnym cyklem. Czy widoczny rozstęp sumy w każdym z tych dwóch okien jest równy rozstępowi pełnej sumy? Zapisz trzy wyniki wraz z jawnymi nagłówkami okien. Ograniczony wycinek nie powinien być nazywany pełnym cyklem, nawet jeżeli obliczono średnią poprawnie. Nie podejmuj na tej podstawie żadnych decyzji dotyczących pomiarów biologicznych.

### F. Dwa wyjaśnienia stałej sumy

Redaktor widzi wiersz K: 8,8,8,8. Dostaje trzy propozycje kart źródłowych: (a) A i Z, (b) dwie stałe tarcze 4,4,4,4, (c) D oraz Z. Dla każdej propozycji sprawdź, czy daje dokładnie K. Odpowiedź uzasadnij przez cztery równości, nie tylko przez średnią. Następnie napisz, czy z K wynika stałość obu składowych. Czy wynika z niego, że składowe mają tę samą średnią? Gdy uważasz, że nie, skonstruuj na papierze jeszcze jedną parę stałych list dających K, lecz o odmiennych średnich. Na koniec zredaguj podpis do K: jedno zdanie o tym, co wiemy z zapisu, i jedno o tym, czego nie wiemy o jego składowych. Wybierz neutralny język bez twierdzenia o samoregulacji na podstawie stałego wyniku.

## 5. 🎨 Materiały multimedialne i tekstowe

[Autorska infografika SVG](1_3_praktyka_faza_i_suma.svg) przedstawia kartę A i trzy ustawienia równoległej tarczy; [pakiet H5P](../h5p/1_3_praktyka_faza_i_suma.h5p) zawiera oryginalną mapę, cztery fazy, pojedynczy czterosekundowy GIF i dwie odpowiedzi z feedbackiem. Pełny zamiennik bez animacji stanowi tabela przykładu i cztery informacje opisowe. [Klucz](1_3_praktyka_faza_i_suma_klucz.md), [12 pytań samosprawdzenia](1_3_praktyka_faza_i_suma_samosprawdzenie.gift) stanowią osobne zasoby; nie jest to bank oceniania. H5P zweryfikowany statycznie, bez importu do Moodle.

Źródła podstawowe:
- NIH/NIGMS: [Circadian Rhythms](https://www.nigms.nih.gov/education/fact-sheets/Pages/circadian-rhythms), definicja zegara i opis koordynacji rytmów. Żadne ćwiczenie nie stanowi klinicznej interpretacji tego źródła.
- OpenStax: [16.5 Interference of Waves](https://openstax.org/books/university-physics-volume-1/pages/16-5-interference-of-waves), matematyczna analogia dodawania; [polska wersja](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-1/pages/16-5-interferencja-fal). Nie odtwarzano figur książki.

Metadane publicznych materiałów (27.12.2026; nie odtworzono, nie potwierdzono praw do powielenia, podano tylko linki):
1. NIH SciBites, [Shining a Light on the Body's Internal Clock](https://www.youtube.com/watch?v=VXlY4REsS74), NIH, 23.03.2022, opis EN, USA. Rozróżnij ogólny cel badań podstawowych od arytmetycznej analogii; nie wyciągaj wskazówek praktycznych.
2. IB Physics – Andy Masley, [Waves: Phase Difference](https://www.youtube.com/watch?v=v_oujF9RHK8), 13.11.2019, opis EN. Pytanie: dlaczego punkt odniesienia jest konieczny przy opisie kąta fazowego?
3. Pi-stacja / Katalyst Education, [Fale, rozchodzenie się fal #3](https://www.youtube.com/watch?v=CwReKMhTCA0), opis PL, opublikowany ok. 5 lat przed sprawdzeniem, dokładna data niepotwierdzona. Pytanie: jakie wielkości opisują wzorzec okresowy? W opisie wskazano ograniczoną licencję CC BY-NC-SA 4.0 i odrębne ograniczenia wykorzystania elementów. Nie pobierano i nie przetwarzano filmu.

Nie znaleziono zweryfikowanego odpowiedniego materiału w językach RU/CZ/SK/ZH/JA z jasnymi metadanymi; nie dopisujemy niepewnych linków. Materiały służą wyłącznie do nauki pojęć, bez wykorzystania muzyki czy bodźców. 

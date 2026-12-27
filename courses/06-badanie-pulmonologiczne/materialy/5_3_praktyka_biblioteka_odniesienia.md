# 5.3 — Identyfikator i biblioteka odniesienia: dopasowanie, niejednoznaczność i brak pokrycia

🧩 **Samodzielny materiał formujący, bez oceny**, do zagadnienia danych identyfikacyjnych w badaniach mikrobiologicznych. Ćwiczenie pokazuje ogólną logikę dopasowań na fikcyjnych kartach muzealnych. Nie zawiera danych organizmów, sekwencji genetycznych, identyfikacji drobnoustrojów, procedur pobrania lub analizy materiału, rozpoznań, leczenia ani rzeczywistych przykładów klinicznych. Nie uczymy się projektowania metod identyfikacji biologicznej, tylko czytania już gotowych papierowych tabel. Materiał do recenzji dydaktycznej; nie jest instrukcją diagnostyczną.

## Zgodność identyfikatora zależy od tego, z czym go porównujemy

Nazwa kategorii, etykieta pozwalająca wyszukać obiekt oraz fizyczna tożsamość obiektu stanowią różne informacje. W kolekcji muzealnej obiekt może być zidentyfikowany przez wiele opisowych cech. Niekiedy cecha wspólna dla wielu obiektów pomaga rozpoznać większą grupę, ale nie rozróżnia jej członków. Osobny identyfikator egzemplarza może natomiast odróżnić dwa przedmioty o tym samym wyglądzie i tej samej kategorii. To, że etykieta pozwala odszukać jeden wiersz w małym katalogu, nie oznacza jeszcze, że w większej kolekcji będzie przypisana tylko do jednego obiektu.

Smithsonian National Museum of Natural History opisuje bibliotekę odniesienia stosowaną w badaniach różnorodności biologicznej jako powiązanie danych z zachowanymi okazami i rozpoznaniami ekspertów. International Barcode of Life podkreśla znaczenie zakresu pokrycia biblioteki dla wniosków identyfikacyjnych. W tym ćwiczeniu nie wykorzystujemy żadnych rzeczywistych danych biologicznych ani metod laboratoryjnych. Zachowujemy tylko ogólne pojęcie biblioteki, relacji między wpisem i źródłowym obiektem oraz ograniczenia wynikającego z zakresu odniesienia. Nie formułujemy na tej podstawie wniosków o obecności, żywotności, właściwościach czy znaczeniu medycznym jakiegokolwiek organizmu.

Nasze identyfikatory są prostymi nazwami pól R, S i T oraz fikcyjnymi słowami KORA, FALA, KOŁO, MOST, WSTĘGA, KROPKA. Nie są ciągami nukleotydów ani analogią do konkretnego systemu badań. Nazwy wybrano wyłącznie dlatego, że można je wygodnie zapisać i porównać wzrokowo. Ustalmy, że w bibliotece pierwsza kolumna jest identyfikatorem wiersza, druga kategorią kolekcji, a trzy pozostałe odpowiadają niezależnie opisywanym polom etykiety, w których zapisano jedno słowo. Wartość „?” oznacza brak zapisu, nie brak cechy i nie osobną wartość. Przy dopasowaniu rozpatrujemy tylko potwierdzone pola zapytania i jawne wpisy biblioteki. Nie wolno zastępować braków przypadkową etykietą.

W naszej uproszczonej zabawie wyróżniamy trzy typy wyniku: jedno dopasowanie w danej wersji, wiele dopasowań w tej wersji oraz brak dopasowania w tej wersji. Przypadek pierwszy oznacza dokładnie jedną zgodną kartę w udostępnionej bibliotece, nie nieomylne rozpoznanie w całym świecie. Przypadek drugi oznacza, że kryteria nie rozdzielają znanych kandydatów. Przypadek trzeci mówi o braku zgodnego wiersza w tym zbiorze, ale sam przez się nie dowodzi, że taki obiekt nie istnieje. Jeżeli w samej bibliotece brakuje któregoś pola potrzebnego do sprawdzenia, wynik dla tego wiersza może pozostawać nierozstrzygnięty. Dlatego w dalszej części odróżnimy potwierdzone dopasowanie, jawny konflikt i zgodność nierozstrzygniętą.

## 📝 Przykład rozwiązany: katalog L1

| ID | Kategoria | R | S | T |
|---|---|---|---|---|
| A1 | A | KORA | FALA | MOST |
| A2 | A | KORA | FALA | WSTĘGA |
| B1 | B | KORA | KOŁO | MOST |
| C1 | C | KROPKA | FALA | MOST |

Zapytanie Q1 zawiera R=KORA, S=?, T=?. W kolumnie R zgodność dotyczy A1,A2,B1. Nie rozstrzyga nawet kategorii, ponieważ kandydaci należą do A i B. Q2 zawiera R=KORA, S=FALA, T=?. Teraz zgodne są A1 i A2. Mimo braku jednoznacznego wiersza wszystkie zgodne karty należą do kategorii A. Stwierdzenie „w katalogu L1 kategoria A” jest więc dobrze uzasadnionym opisem skupienia kandydatów, lecz „A1” nie ma wystarczającego uzasadnienia. Q3 zawiera R=KORA, S=FALA, T=MOST: zgodne jest wyłącznie A1. Zapis „jedyny kandydat A1 w L1 przy tych trzech polach” jest precyzyjniejszy niż „jedyny taki obiekt”. Czym różnią się te sformułowania? Pierwsze wskazuje dokładny zakres biblioteki i kryteriów; drugie wykracza poza to, co zostało udowodnione.

Kolekcja L2 powstaje przez dodanie wiersza D1 z kategorią D i polami KORA,FALA,MOST. Zapis Q3 się nie zmienił, ale obecnie ma dwóch zgodnych kandydatów: A1 i D1. Zmieniło się pokrycie biblioteki, a nie odczyt zapytania. Nie jest to dowód, że wcześniejsze obliczenie było arytmetycznie błędne. Było prawidłowe dla określonej wersji odniesienia, pod warunkiem właściwego podpisania wyniku. Z tego względu zarówno kryteria, jak i wersja odniesienia powinny pozostawać przy opisie, a nie być domyślną, odłączoną informacją.

```mermaid
flowchart TD
 Q["🗂️ Q3: KORA / FALA / MOST"] --> L1["Biblioteka L1"]
 Q --> L2["Biblioteka L2"]
 L1 --> A["A1: jeden kandydat"]
 L2 --> B["A1 i D1: dwa dopasowania"]
 A --> S["Wniosek ograniczony do wersji"]
 B --> S
```

Alternatywa: to samo Q3 porównujemy z dwiema wersjami biblioteki; L1 daje A1, L2 daje A1 i D1. Każdy wniosek jest prawdziwy wyłącznie w zadanym katalogu. Zmiana liczby kandydatów następuje bez zmiany zapisu Q3.

## 🔎 Stacje praktyczne A–F

Przy każdej stacji zapisuj osobno liczbę zgodnych wpisów, ich kategorie i wersję biblioteki. Dodatkowo napisz, czy rozstrzygnięcie dotyczy kategorii czy konkretnego wiersza. Nie używaj rzeczywistych danych ani nie przenoś ćwiczeń na realne badania.

### A. Niepełne pole i poziom rozstrzygnięcia

W L1 porównaj Q4=(KORA,?,MOST), Q5=(?,FALA,MOST), Q6=(KROPKA,?,?) oraz Q7=(KORA,KOŁO,WSTĘGA). Dla każdego wykonaj tabelę zgodnych wierszy i ich kategorii. Następnie zapisz, które zapytanie pozwala w L1 wskazać pojedynczą kartę, które więcej niż jedną, a które nie daje zgodnego wiersza. Dlaczego Q4 i Q5 mogą mieć tyle samo dopasowań, mimo że odpowiadają różnym zbiorom kandydatów? Przygotuj jedno zdanie, które informuje o braku dopasowania Q7 w L1, bez twierdzenia, że obiekt nie istnieje. W tym ćwiczeniu nie używamy reguły wybierania pierwszego wiersza z wykazu; pozycja w tabeli jest jedynie kolejnością prezentacji.

### B. Rozszerzenie biblioteki

W L2 znane są A1,A2,B1,C1 oraz D1=(D,KORA,FALA,MOST). Oblicz wyniki Q2 i Q3 w obu wersjach. Dla każdej pary zapisz odrębnie zbiory kart i kategorii. Ustal, czy jedna dodatkowa karta może zmienić wniosek o kategorii przy niezmienionym zapytaniu. Wskaż, które ze znanych pól Q3 było w L1 wystarczające do rozróżnienia A1 i A2, a dlaczego nie rozróżnia A1 i D1 w L2. Nie projektuj dodatkowych cech rzeczywistych obiektów; możesz jedynie stwierdzić, że udostępniona tabela nie rozdziela tej pary. Zredaguj krótką legendę pokazującą, dlaczego wyniki z L1 i L2 są ze sobą zgodne, choć zawierają różną liczbę kandydatów.

### C. Brak zapisu po stronie biblioteki

L3 zawiera całą L1 i dodatkowy wiersz E1=(E,KORA,FALA,?). Dla zapytania Q3 sporządź osobną tabelę trzech klas: wpis potwierdzony zgodny we wszystkich znanych polach zapytania, wpis z potwierdzonym konfliktem, wpis nierozstrzygnięty z powodu braku pola biblioteki. Policz klasy, wypisz identyfikatory. Czy E1 można zaliczyć do konfliktów tylko dlatego, że nie ma jawnego MOST? Czy można bezwarunkowo zaliczyć go do potwierdzonych zgodnych? Następnie zrób porównanie dla Q2, w którym T jest nieznane po stronie zapytania. Jak zmienia się status E1? Wyjaśnij różnicę między brakiem kryterium w zapytaniu a nieudokumentowanym polem potrzebnym do spełnienia kryterium.

### D. Niezależność pól a powtórzenie pola

Nowy papierowy wykaz L4 zawiera R,S,T oraz U. W każdym wierszu U jest dokładną kopią R. Dla Q1 dopisano U=KORA, a dla Q3 U=KORA. Sprawdź, czy powtórzenie pola R pod inną nazwą rozdzieli A1 i D1 z L2. Następnie wyjaśnij, dlaczego cztery wypełnione pola nie muszą oznaczać czterech niezależnych informacji. W naszym fikcyjnym modelu zdefiniowano kopię wprost, nie trzeba szacować żadnych zależności. Przygotuj opis jednego wiersza, w którym osobno odnotujesz oryginalne R i jego kopię U, bez uznawania drugiego za nowe potwierdzenie tożsamości. Opisz, ile informacji o rozróżnianiu A1 i D1 wnosi powtórzona kolumna.

### E. Wiele zgodnych wierszy a liczba kategorii

Biblioteka L5 = L1 bez D1, plus A3 o kategorii A i polach KORA,FALA,MOST oraz C2 o kategorii C i polach KROPKA,FALA,MOST. Dla Q3 oblicz liczbę zgodnych wierszy i liczbę różnych kategorii. Powtórz dla Q5 i Q6. Czy liczba dwóch zgodnych kart zawsze oznacza dwie kategorie? Czy jeden wspólny identyfikator etykiety oznacza jeden egzemplarz kolekcji? Przygotuj krótki dwukolumnowy raport „wiersze” i „kategorie”; zaznacz, że kolumny mają inne jednostki. Porównaj Q3 z L2 i L5: oba wyniki zawierają po dwóch zgodnych kandydatów, ale czy równie szczegółowo określają kategorię? Uzasadnij bez twierdzenia o jakości rozpoznawania organizmów.

### F. Raport bez fałszywej pewności

Fikcyjny plakat o L1 głosi: „Q3 identyfikuje A1 bez żadnego ograniczenia; Q7 nie istnieje”. Sprawdź obie części względem tabeli, a potem przygotuj poprawiony podpis składający się z czterech zdań: kryteria Q3, zgodny wpis w L1, ograniczenie do dostępnej wersji, brak zgodnego wiersza Q7 bez rozstrzygania istnienia obiektu. Dodaj osobny akapit o rozszerzeniu do L2 i nieznanym polu E1 w L3. Wskaż, która zmiana dotyczy zbioru odniesienia, a która statusu dostępności informacji. Zachowaj pierwotne zapytania w formie niezmienionej. Nie przedstawiaj korekty jako nowego odczytu danych. To tylko jawniejsze uzasadnienie, ograniczone do papierowego katalogu.

## 🎨 Zasoby wizualne i literatura

[Autorski SVG](5_3_praktyka_biblioteka_odniesienia.svg) przedstawia stopniowe zawężanie w L1 i rozszerzenie L2. [Pakiet H5P](../h5p/5_3_praktyka_biblioteka_odniesienia.h5p) zawiera mapę z punktami opisowymi, cztery fazy, pojedynczy czterosekundowy GIF i dwa pytania z feedbackiem. Pełny zamiennik bez animacji stanowi tabela L1 i jej tekstowe rozwinięcie. [Klucz](5_3_praktyka_biblioteka_odniesienia_klucz.md) i [12 pytań samosprawdzenia](5_3_praktyka_biblioteka_odniesienia_samosprawdzenie.gift) stanowią odrębne zasoby, bez oceny. H5P sprawdzany statycznie, nie zaimportowano do Moodle.

Źródła: Smithsonian National Museum of Natural History, [eDNA Reference Library](https://naturalhistory.si.edu/research/invertebrate-zoology/research/MDBC/Library); International Barcode of Life, [BIOSCAN](https://ibol.org/wp/bioscan/). Wykorzystano ogólne pojęcia biblioteki, odniesienia i ograniczeń zakresu, nie metodologię eksperymentalną.

Publiczne multimedia (sprawdzenie tytułów, autorów i opisów 27.12.2026; nie odtworzono, nie potwierdzono licencji do powielania, wyłącznie odsyłacze):
1. Smithsonian National Museum of Natural History, Dr Melissa Betters, [Museums as Treasure Troves of New Ocean Species](https://www.youtube.com/watch?v=A2EQcV_uJ-8), 06.05.2026, opis EN, USA. Pytanie: dlaczego zachowane kolekcje mogą prowadzić do ponownego opisu?
2. Natural History Museum, Jon Ablett, [Naming nature, putting life in order](https://www.youtube.com/watch?v=b5dbYHuM_NE), 04.08.2015, opis EN, Wielka Brytania. Pytanie: czym różni się nazewnictwo od identyfikatora egzemplarza?
3. Harvard Museum of Natural History, James Hanken, [Natural History Collections and Evolution](https://www.youtube.com/watch?v=hLig298b97w), 02.04.2015, opis EN, USA. Pytanie: dlaczego dokumentacja kolekcji ma znaczenie dla dalszych porównań?
4. Delaware Museum of Nature & Science, [Video 1: What are collections?](https://www.youtube.com/watch?v=dcsbQMLNgDs), 05.08.2026, opis EN, USA. Pytanie: dlaczego kolekcje rosną i zmieniają się?

Nie znaleziono odpowiednich filmów PL/CZ/SK/RU/ZH/JA z potwierdzonymi metadanymi. Nie dodajemy przypadkowych materiałów. Wszystkie grafiki pakietu są oryginalnymi diagramami papierowymi.

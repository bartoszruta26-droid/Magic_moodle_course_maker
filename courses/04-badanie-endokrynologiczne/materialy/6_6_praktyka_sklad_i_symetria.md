# 6.6 🧩 Praktyka formująca: skład, połączenia i symetria papierowych modeli

**Powiązanie programowe:** [6.6 Diagnostyka różnicowa zaburzeń metabolicznych](../6_6_diagnostyka_roznicowa_zaburzen_metabolicznych.md). Samodzielne, nieoceniane ćwiczenie podstaw pojęciowych: odróżnianie informacji o składzie od informacji o strukturze, konfiguracji i sposobie ich przedstawienia. Nie jest to opis konkretnych metabolitów ani wskazówka dotycząca procesu diagnostycznego.

Wszystkie obiekty poniżej są wymyślonymi znakami na kartach. Nie oznaczają atomów, substancji, preparatów, wyników laboratoryjnych ani osób. Nie wykonujemy żadnych eksperymentów chemicznych ani badań, nie wnioskujemy o właściwościach biologicznych, rozpoznaniu lub postępowaniu. Wykorzystujemy analogię geometryczną, której założenia są zamknięte i sprawdzalne. Do rzeczywistej terminologii chemicznej wracamy wyłącznie na poziomie definicji.

## Cel i teoria

Zgodnie z terminologią IUPAC izomery mają ten sam skład atomowy, ale różnią się strukturą lub konfiguracją przestrzenną. Stereoizomery zachowują konstytucję, lecz różnią się rozmieszczeniem w przestrzeni. Szczególnym przypadkiem są enancjomery: wzajemne obrazy lustrzane, których nie da się nałożyć bez zmiany orientacji. W chemii występują także układy, w których kilka różnych przedstawień odpowiada tej samej strukturze. Sama liczba symboli nie rozstrzyga zatem o tożsamości opisywanego obiektu. Nie każda zmiana wyglądu jest zmianą struktury.

Papierowy model pozwala uporządkować cztery poziomy informacji, nie symulując żadnej rzeczywistej reakcji. Na pierwszym poziomie odczytujemy multizbiór znaków, czyli liczbę wystąpień każdego rodzaju: przykładowo A,A,B,C. Kolejność zapisu tego multizbioru jest umowna, ponieważ przedstawia on skład. Na kolejnym poziomie odczytujemy krawędzie łączące oznaczone punkty. Każda krawędź jest w naszych zadaniach niekierunkowa i ma typ pojedynczy. Nie przedstawia wiązania chemicznego. Trzeci poziom dotyczy uporządkowania przestrzennego, tu ograniczonego do płaskiej karty z oznaczoną stroną przednią. Czwarty poziom dotyczy kompletności przedstawienia: czy znamy wszystkie położenia, czy jedynie ich rzut lub niepełną listę.

Możemy obracać kartę w jej płaszczyźnie, lecz w ćwiczeniu nie wolno jej odwrócić na drugą stronę, jeśli nie zaznaczono inaczej. Jest to **umowa o dopuszczalnych przekształceniach**, a nie twierdzenie o ruchach rzeczywistych cząsteczek. Obrót o ćwierć koła przesuwa równocześnie cztery pozycje, zachowując ich cykliczną kolejność. Odbicie odwraca kierunek tej kolejności. Różnica ma znaczenie tylko wtedy, kiedy karta nie jest symetryczna względem rozważanego odbicia albo kiedy nie można uzyskać lustrzanego układu innym dozwolonym obrotem. Nie każda para lustrzanych rysunków należy do dwóch odrębnych klas.

W praktyce rozpoznajemy, jakie pola informacji umożliwiają rozróżnienie opisów. Przykładowo lista „A B C D” bez legendy może oznaczać kolejność czytania, zbiór rodzajów lub cztery miejsca na obwodzie. Dopóki autor nie wskazuje konwencji, trudno rozstrzygnąć, co dana lista reprezentuje. Pozorny konflikt dwóch opisów może być wynikiem zmiany punktu startowego, a nie zmiany samego układu.

### Język ćwiczenia

| Pole | Umowa | Czego nie rozstrzyga |
|---|---|---|
| Skład | liczby A, B, C, D | które znaki są połączone |
| Krawędzie | A-B oznacza nieskierowane połączenie | orientacji na kartce |
| Cykl | od góry, zgodnie z ruchem wskazówek zegara | bezwzględnego położenia po obrocie |
| Przekształcenie | dozwolony obrót lub jawnie dopuszczone odbicie | właściwości biologicznych |
| Brak | znak ? | rodzaju znaku, którego nie zapisano |

![Cztery plansze: skład, krawędzie, obrót i odbicie, brak informacji.](6_6_praktyka_sklad_i_symetria.svg)

```mermaid
flowchart TD
    A["🧩 Skład znaków"] --> B["Porównanie połączeń"]
    B --> C["Ustalenie dopuszczalnych przekształceń"]
    C --> D["Porównanie orientacji"]
    D --> E["Zapis równoważności, różnicy albo niepewności"]
```

Alternatywa tekstowa: najpierw ustalamy skład, następnie zachowujemy połączenia podczas porównania, określamy dozwolone przekształcenia, badamy orientację i zapisujemy granice wniosku. Jeżeli któryś krok jest nierozstrzygalny, późniejszy wygląd nie uzupełnia brakującej informacji.

## Rozwiązany przykład W: jedna etykieta, trzy układy

Pracownia dydaktyczna przygotowała anonimowe karty z czterema różnymi znakami. Jest to zbiór rekwizytów edukacyjnych.

| Karta | Skład | Połączenia | Cztery pozycje od góry |
|---|---|---|---|
| W1 | A,B,C,D | A-B, B-C, C-D, D-A | A B C D |
| W2 | D,A,C,B | C-D, A-B, D-A, B-C | C D A B |
| W3 | A,B,C,D | A-B, B-C, C-D, D-A | A D C B |
| W4 | A,B,C,D | A-C, C-B, B-D, D-A | A C B D |

Po uporządkowaniu list wszystkie karty mają po jednym wystąpieniu każdego rodzaju. Zaczynamy od W1 i W2: identyczne krawędzie, choć zapisano je w innej kolejności. Cykl W2 uzyskujemy przez dwa przesunięcia miejsc od W1. Dla tej umowy oznacza to tę samą klasę układów. Nie trzeba przesuwać każdego znaku niezależnie; ta operacja zniszczyłaby sens porównania. Równoczesne przesunięcie wszystkich pozycji wystarcza.

W3 zachowuje krawędzie W1, ale kolejność wokół środka została odwrócona. Lista wszystkich cyklicznych przesunięć W1 brzmi: ABCD, BCDA, CDAB, DABC. ADCB nie występuje na liście. Odbicie układu daje W3, jednak nie jest tutaj dopuszczalnym obrotem. Jeżeli regulamin pracowni zezwoliłby także na odbicie, W1 i W3 należałyby do tej samej klasy. Musimy zapisać zasadę, ponieważ bez niej wynik klasyfikacji jest niepełny.

W4 ma inny zestaw krawędzi. Wśród połączeń W1 spotykamy A-B, ale w W4 A jest połączone z C zamiast B. Żaden obrót karty nie zmieni nazw końców krawędzi. Wniosek: W4 różni się już na poziomie połączeń, więc nie potrzebujemy porównywać orientacji w celu wykazania tej różnicy. W1, W2, W3 i W4 nie są opisami substancji, a nasza klasyfikacja nie jest nazewnictwem chemicznym. Służy wyłącznie rozumieniu zakresu reprezentacji.

W zeszycie przygotuj tabelę z trzema niezależnymi kolumnami: skład zgodny, połączenia zgodne, orientacja zgodna przy obrocie. Nie wpisuj pojedynczego słowa „zgodne” bez wymienienia poziomu. W ostatniej kolumnie dopisz, czy dodatkowa umowa o odbiciu zmieniłaby odpowiedź.

## ✍️ Stacje samodzielne

Zarezerwuj około godziny na zapis odpowiedzi, a później wróć do klucza. Każda stacja zawiera problem pomocniczy oraz pytania o uzasadnienie. Możesz rozwiązać je bez drukowania grafiki, używając list tekstowych. Pracuj kolejno, nie sprawdzaj klucza przed zapisaniem swojego rozumowania. Nie ma punktów, nie ma oceny zaliczającej.

### A. Identyczność składu nie oznacza identyczności połączeń

Na pięciu kartach występują cztery ponumerowane miejsca p,q,r,s. Rodzaj znaku wpisano przy miejscu. W porównaniu krawędzi identyczne znaki A można zamieniać miejscami tylko wtedy, gdy jednocześnie zachowujemy wszystkie połączenia. Puste pole oznacza brak krawędzi, a nie brak wiedzy.

| Karta | p,q,r,s | Lista krawędzi |
|---|---|---|
| A1 | A,A,B,C | p-q, q-r, r-s |
| A2 | A,A,B,C | p-q, p-r, r-s |
| A3 | A,A,B,C | p-r, q-r, r-s |
| A4 | A,B,A,C | p-q, q-r, r-s |
| A5 | A,A,C,C | p-q, q-r, r-s |

1. Zapisz skład każdej karty jako liczbę wystąpień A, B i C. Zaznacz różnicę między A5 i A1 bez patrzenia na krawędzie.
2. Wyjaśnij, czy A1 i A2 są równoważne po wymianie dwóch miejsc z tym samym znakiem A. Podaj konkretne przyporządkowanie wszystkich miejsc, nie opieraj odpowiedzi na ogólnym wyglądzie ścieżki.
3. Porównaj A1 i A3, zapisując liczbę końców krawędzi przypadających na znak B. Czy ta własność musi pozostać taka sama przy dozwolonej zamianie miejsc?
4. Porównaj A1 i A4 poprzez zapis kolejnych rodzajów znaków od jednego końca łańcucha. Zbadaj także odczyt w przeciwnym kierunku. Czy lista liczebności wystarczała?
5. Pracownik sporządził kopię A1 z odwróconą kolejnością wierszy listy krawędzi. Czy powstała nowa klasa modelu? Jak odnotujesz pochodzenie kopii, aby nie pomylić przedstawienia z obiektem?
6. Przygotuj krótką notatkę do organizatora: które karty zebrano w jedną klasę na poziomie składu, które rozdzielono po uwzględnieniu połączeń i co spowodowało zmianę.

### B. Cykliczna kolejność i lustrzane układy

Teraz wszystkie karty mają cztery miejsca na okręgu, połączone z sąsiadami. Nie ma znaczenia długość odcinków. Znaki są unikalne, a przednia strona kart jest oznaczona. Dopuszczalne są tylko obroty w płaszczyźnie. Zapis rozpoczyna się od najwyższego miejsca.

| Karta | Cykl |
|---|---|
| B1 | ABCD |
| B2 | BCDA |
| B3 | ADCB |
| B4 | CBAD |
| B5 | ACBD |
| B6 | BDAC |

1. Wypisz cztery przekształcenia B1 poprzez przesunięcie całego cyklu o zero, jedno, dwa i trzy miejsca. Zachowaj kierunek odczytu.
2. Zidentyfikuj, które karty należą do klasy B1 według umowy o obrocie. Dla każdej pozostałej wykaż brak dopasowania, nie używając intuicji o podobieństwie.
3. Odczytaj odbicie B1, zachowując A na pierwszym miejscu. Następnie wypisz wszystkie jego obroty. Znajdź wśród B1–B6 jego przedstawienia.
4. Sprawdź B5 i B6 bez odnoszenia ich do B1. Czy B6 należy do klasy obrotowej B5, odbicia B5, czy do innej klasy? Pokaż listę sprawdzonych możliwości.
5. Organizator rozszerzył regułę tak, że oprócz obracania wolno odwrócić kolejność całego cyklu. Napisz, które wcześniej rozdzielone klasy teraz się łączą. Zaznacz, że zmieniła się umowa, nie dane.
6. Zaproponuj zapis kanoniczny dla klas obrotowych: wybierz A jako pierwszy znak, zachowaj kierunek zgodny z legendą. Porównaj wyniki dla wszystkich kart. Dlaczego ta metoda jest wygodna, ale wymaga unikalności znaku A?

### C. Powtarzające się znaki i symetria

| Karta | Cykl |
|---|---|
| C1 | AABC |
| C2 | ABCA |
| C3 | ACBA |
| C4 | ABAC |
| C5 | ACAB |
| C6 | BACA |

Wszystkie cykle są połączone z sąsiadami; powtarzające się litery oznaczają nierozróżnialne dla modelu rodzaje, lecz pozycje w zapisie wciąż są oddzielne.

1. Porównaj listy czterech obrotów C1 i C4. Ile różnych napisów występuje w każdej liście? Dlaczego dwa znaki A nie gwarantują powtórzenia całego obrotu?
2. Ustal klasę obrotową każdego z C1–C6. Zapisz wszystkie karty w tabeli klas, nie licząc jednej karty dwa razy.
3. Wyznacz odbicie C1 i sprawdź, czy należy do jego klasy obrotowej. Następnie wykonaj to samo dla C4. Wskaż analogiczną różnicę między przypadkiem symetrycznym a niesymetrycznym.
4. Dodatkowa karta C7 zawiera ABAB, a C8 BABA. Wypisz cztery obroty C7 i policz różne napisy. Jaką rolę pełni okres powtarzania?
5. Wyjaśnij, dlaczego prosta umowa z B6 „rozpocznij od A” jest tutaj niejednoznaczna. Zaproponuj wybór najmniejszego leksykograficznie napisu spośród wszystkich obrotów przy porządku A<B<C.
6. Zastosuj nową zasadę do C1, C3, C4 i C8. Porównaj zapis kanoniczny z tym, co ustaliłeś o odbiciach. Napisz krótką, precyzyjną notatkę o symetrii C4 i C7.

### D. Projekcja i brak pełnego opisu

Wymyślony katalog kart pozwala eksportować tylko część danych. Założenie: karta D1 ma znaki A,B,C,D po jednym razie; wszystkie cztery krawędzie są cykliczne między sąsiadami. W pionowym rzucie zarejestrowano A na górze i C na dole, ale nie odnotowano lewego i prawego znaku. Przywracamy wyłącznie teksty opisujące możliwości, nie rekonstruujemy danych rzeczywistych.

1. Napisz pełne cykle zgodne z tym rzutem. Ilu możliwych układów nie można odróżnić na podstawie samego rzutu?
2. Czy dodatkowe pole „B jest obok A” rozstrzyga między możliwościami? Sprawdź sąsiedztwo w obu cyklach, zamiast przyjmować, że nowa informacja musi być rozstrzygająca.
3. Rozważ pole „B jest po prawej stronie środka w orientacji eksportu”. W której wersji B spełnia warunek? Uzasadnij konieczność zachowania legendy.
4. Katalog D2 wydrukował dokładnie tę samą projekcję bez identyfikatora obiektu. Czy można stwierdzić, że pochodzi z D1? Podaj dwie odrębne przyczyny identycznego rzutu.
5. Autor obrócił kartę przed eksportem o 180 stopni, ale nie przeliczył legendy. Czy różnica położeń na wydruku może być wyłącznie różnicą reprezentacji? Zapisz, co musiałoby być potwierdzone w opisie zmiany.
6. Utwórz dwa warianty notatki: przy pełnej legendzie i prawidłowym prawym znaku oraz przy braku legendy. Każdy wariant ma zawierać tylko zakres tego, co wiemy z modelu, i nazwę pola, którego brak.

## 🎞️ Interaktywny materiał

[Otwórz plik H5P](../h5p/6_6_praktyka_sklad_i_symetria.h5p) po zgodnym imporcie w osobnej sesji dydaktycznej; tutaj dostarczamy wyłącznie plik do repozytorium. Mapa z czterema hotspotami, cztery ręcznie przeglądane plansze, oryginalny GIF czteroklatkowy (1,8 s na klatkę) i trzy pytania z feedbackiem. Dostępny odpowiednik tekstowy opisuje wszystkie cztery fazy, nie zależy od koloru ani animacji. Najpierw porównaj skład, potem krawędzie, następnie cykle, na końcu odróżnij pełny opis od rzutu. Nie sprawdzono renderu Moodle.

## Źródła i materiały uzupełniające

- IUPAC Gold Book, 5. wydanie (2025): [isomer](https://goldbook.iupac.org/terms/view/I03289), [stereoisomerism](https://goldbook.iupac.org/terms/view/S05983), [enantiomer](https://goldbook.iupac.org/terms/view/E02069). Definicje naukowe; powyżej wyłącznie autorska parafraza i fikcyjne analogie.
- OpenStax, John McMurry, *Organic Chemistry*, [5.2 Chirality](https://openstax.org/books/organic-chemistry/pages/5-2-the-reason-for-handedness-in-molecules-chirality) oraz [5.6 Diastereomers](https://openstax.org/books/organic-chemistry/pages/5-6-diastereomers), 2023, angielski. Podręcznik akademicki, użyty do ogólnego rozróżnienia pojęć, nie do generowania instrukcji.
- Khan Academy, USA, [Stereoisomers, enantiomers, and chirality centers](https://www.youtube.com/watch?v=3Ya7I-oDGU0), angielski, około 2014. Metadane publiczne, odtworzenie i licencja konkretnego filmu niepotwierdzone.
- Khan Academy, USA, [Stereoisomers, enantiomers, diastereomers, constitutional isomers and meso compounds](https://www.youtube.com/watch?v=457xnJv80O0), angielski, około 2010. Metadane publiczne, odtworzenie i licencja niepotwierdzone.
- NPTEL-NOC IITM, Indie, [Chirality and Stereochemistry Part 1](https://www.youtube.com/watch?v=HUrwSha2I10), 2019-08-09, angielski; opis wskazuje możliwość napisów regionalnych, których dostępności nie sprawdzono. Odtwarzanie i licencja niepotwierdzone.

Media mają charakter odsyłaczy, nie zostały pobrane ani skopiowane. Grafiki i animacja w pakiecie są autorskimi modelami znaków. Materiały multimedialne nie są potrzebne do wykonania zadania. Nie wyprowadzaj z nich wniosków klinicznych.

Po wykonaniu stacji przejdź do [klucza samosprawdzenia](6_6_praktyka_sklad_i_symetria_klucz.md), a następnie do osobnego [zestawu GIFT](6_6_praktyka_sklad_i_symetria_samosprawdzenie.gift). Nie jest on bankiem oceniania kursu. Materiał wymaga przeglądu merytorycznego i dydaktycznego przed wykorzystaniem w nauczaniu.

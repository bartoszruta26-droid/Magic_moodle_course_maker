# 1.7. 🧩 Praktyka formująca: jeden wygląd, różne źródła i warianty

**Powiązanie z programem:** moduł 1, rozdział 1.7 „Najczęstsze zaburzenia endokrynologiczne – przegląd”. Cel pojęciowy: rozróżnianie niejednorodności źródła i niejednorodności wariantu w obrębie źródła oraz tego, co zmienia poziom szczegółowości opisu.

**Bezpieczeństwo:** wszystkie ćwiczenia dotyczą opisów fikcyjnych papierowych albumów i fikcyjnego katalogu znaków. Nie są modelami danych osób, DNA, choroby ani badania; nie zawierają procedur, kryteriów diagnostycznych, parametrów biologicznych ani zaleceń. Karty opisują z góry zadane relacje; nie przeprowadza się przygotowania próbek, testów czy działania na organizmie. Ćwiczenie nie jest oceniane i nie zastępuje źródeł klinicznych. 

## 🎯 Dlaczego jeden opis nie musi odpowiadać jednemu źródłu?

W języku nauk o życiu niejednorodność etiologiczna oznacza zróżnicowanie przyczyn zjawiska noszącego wspólną nazwę. Szczególnym przykładem, istotnym dla rozumienia słownictwa genetyki, jest heterogeniczność genetyczna: podobny obraz może wiązać się z różnymi mechanizmami genetycznymi. W słownictwie NHGRI odróżnia się sytuację, w której różne warianty dotyczą jednego miejsca, od sytuacji, w której podobny obraz wiąże się z różnymi miejscami. Nie są to synonimy zmienności ekspresji czy penetracji. Te ostatnie pojęcia dotyczą innego kierunku pytania. Nie rozstrzygamy żadnego rzeczywistego przypadku, ale zapamiętujemy, że wspólny opis nie oznacza identycznej przyczyny.

W naszym modelu papierowym **M** oznacza miejsce pochodzenia wpisu w albumie, **W** jego wariant redakcyjny, **O** opis powstałego znaku, **Z** zakres obserwacji, czyli przyjętą szczegółowość opisu. Wariant W1 w miejscu M1 oraz wariant W1 w miejscu M2 są różnymi obiektami, ponieważ oznaczenie wariantu ma sens tylko razem z nazwą miejsca. To tak jak ponumerowane wydania dwóch różnych książek: pierwsze wydanie A i pierwsze wydanie B nie stanowią jednej książki. Z kolei dwa wydania A mogą mieć tę samą ilustrację na okładce.

| Pole | Co oznacza w albumie | Czego nie oznacza |
|---|---|---|
| M | identyfikator miejsca z którego pochodzi znak | rodzaju znaku, który widać |
| W | lokalne oznaczenie wariantu tego miejsca | samodzielnego identyfikatora obiektu |
| O | opis znaku, np. „koło z kropką” | źródła znaku bez innych informacji |
| Z | rozdzielczość opisu: kontur albo kontur i wnętrze | zmiany samego znaku |

Nie należy utożsamiać zmiany nazwy kategorii ze zmianą obiektu. Gdy opisujemy tylko kontur, dwa znaki mogą należeć do jednej kategorii; gdy uwzględnimy wnętrze, można je rozdzielić. Miejsca i warianty nie zmieniają się wskutek samego rozszerzenia opisu. Nie jest to Twój sposób identyfikowania przyczyn choroby, lecz ćwiczenie terminologii na bezpiecznej fikcji.

```mermaid
flowchart TD
 M["M: miejsca A i B"] --> W["W: odrębne lokalne warianty"]
 W --> O["O: przypisane znaki albumu"]
 O --> Z["Z: opis ogólny albo szczegółowy"]
 Z --> R["Porównaj kategorie, nie utożsamiaj źródeł"]
```

Alternatywa: najpierw ustalamy miejsce, następnie lokalny wariant, potem znak i jego zakres opisu. Zmiana zakresu może rozdzielić dotychczasową kategorię bez zmiany źródła.

![Mapa czterech pól: miejsce, wariant, opis, zakres](../assets/1_7_praktyka_mapa_miejsce_wariant.svg)

## 🛠️ Rozwiązany przykład

W fikcyjnym albumie „Fale i gwiazdy” istnieją cztery przypisania. Są to pełne umowne zapisy autora katalogu, a nie mechanizmy do odgadywania.

| Wpis | Miejsce | Wariant | Kontur | Wnętrze |
|---|---|---|---|---|
| A1 | A | 1 | koło | kropka |
| A2 | A | 2 | koło | kreska |
| B1 | B | 1 | koło | kropka |
| B2 | B | 2 | trójkąt | kropka |

W opisie ogólnym A1, A2 i B1 należą do kategorii „koło”. Różnią się miejscem oraz wariantem lokalnym. W porównaniu A1 z A2 nie zmieniło się miejsce, lecz wariant. W porównaniu A1 z B1 zmieniło się miejsce, nawet jeżeli lokalny numer wariantu pozostaje równy 1. Gdy przechodzimy do opisu szczegółowego, A1 i B1 nadal mają identyczny znak, lecz A2 otrzymuje odrębną kategorię „koło z kreską”. B2 nie należy do żadnej z nich, ponieważ ma inny kontur.

Oto trzy wnioski, które można wyciągnąć z tabeli: jeden ogólny opis obejmuje różne miejsca; to samo miejsce posiada różne warianty dające taki sam ogólny opis; zmiana poziomu szczegółowości rozdziela część kategorii, ale nie musi rozwiązać każdej niejednorodności. Błędne byłoby stwierdzenie, że szczegółowy znak „koło z kropką” wskazuje wyłącznie na A1. Równie błędne jest twierdzenie, że skoro A1 i B1 wyglądają identycznie, w katalogu nie ma różnicy między źródłami. Dwa miejsca są jawnie wymienione w pełnej tabeli, a ich rzeczywiste oznaczenie nie zależy od tego, jak sklasyfikujemy znak.

## 📝 Stacje papierowe do samodzielnego wykonania

Nie wykonuj żadnych czynności na osobie lub materiale biologicznym. Odpowiedzi można zapisać w języku naturalnym lub w tabeli. Zachowuj identyfikatory, żeby odróżnić konkretny wpis od grupy.

### Stacja A. Ta sama okładka w dwóch wydaniach albumu

| Wpis | M | W | O |
|---|---|---|---|
| K1 | K | 1 | gwiazda pusta |
| K2 | K | 2 | gwiazda pusta |
| L1 | L | 1 | gwiazda pusta |
| L3 | L | 3 | gwiazda z kreską |
| N1 | N | 1 | romb pusty |

Przeczytaj opis ogólny, w którym uwzględnia się tylko kształt, i opis szczegółowy zawierający również wnętrze. W obu zakresach wyszukaj kategorię zawierającą K1. Przy każdej wersji opisu zapisz, które porównania są przykładem różnicy wariantów w tym samym miejscu, a które różnicą miejsca. Wyjaśnij, dlaczego nie wolno połączyć K1, L1 i N1 w jeden obiekt na podstawie numeru W1. Następnie przygotuj podpis do dwuwarstwowego katalogu, w którym czytelnik widzi najpierw kształt, a potem wnętrze. Podpis powinien wyjaśnić, co zmienia się w klasyfikacji, a co pozostaje identyczne. Nie zamieniaj wzoru okładki w znak jednoznacznego pochodzenia.

### Stacja B. Wygląd szczegółowy i zmiana kategorii

Album „Wiosna” zawiera następujące wpisy:

| Wpis | M | W | Kontur | Wnętrze | Ramka |
|---|---|---|---|---|---|
| P1 | P | 1 | kwadrat | kreska | jasna |
| P2 | P | 2 | kwadrat | kreska | ciemna |
| Q1 | Q | 1 | kwadrat | kreska | jasna |
| Q2 | Q | 2 | koło | kreska | jasna |
| R1 | R | 1 | kwadrat | kropka | jasna |

Redaktor przyjął kolejno trzy jawne konwencje: Z1 sam kontur; Z2 kontur i wnętrze; Z3 kontur, wnętrze i ramka. Dla każdej konwencji określ kategorię P1 i pozostałe kategorie. Zaznacz, na jakim etapie rozdzielają się P1 oraz P2 i na jakim P1 oraz R1. Czy w Z3 można rozdzielić P1 i Q1 wyłącznie na podstawie opisu wyglądu? Uzasadnij odpowiedź. Zwróć uwagę, że ramka nie służy obliczaniu wagi ani prawdopodobieństwa miejsca; to umowna cecha wyglądu określona przez autora modelu. Na koniec naszkicuj układ trzech kolumn katalogu, pozwalający porównać zmiany grupy P1 i zachować oddzielną informację o miejscu każdego wpisu.

### Stacja C. Niepełny opis i różne możliwości

Trzecia kolekcja ma pełne oznaczenia w archiwum, lecz redaktor przygotowujący wydruk dysponuje tylko fragmentem karty T. Znamy: kontur trójkątny, wnętrze nieopisane, jasna ramka. Pełny katalog hipotetycznych wpisów zawiera:

| Wpis | M | W | Kontur | Wnętrze | Ramka |
|---|---|---|---|---|---|
| A1 | A | 1 | trójkąt | kropka | jasna |
| A2 | A | 2 | trójkąt | puste | jasna |
| B1 | B | 1 | trójkąt | kropka | jasna |
| C1 | C | 1 | trójkąt | kropka | ciemna |
| C2 | C | 2 | kwadrat | puste | jasna |

Katalog w zadaniu jest kompletny i zamknięty. Ustal wszystkie wpisy zgodne z fragmentem T, a potem zapisz oddzielnie możliwe miejsca i warianty lokalne. Przepisz opis po hipotetycznym dodaniu pewnej, jawnie przekazanej informacji „wnętrze puste”. Co się zmienia? Gdyby zamiast tego dopisano „wnętrze z kropką”, jaki zbiór pozostałby zgodny? Nie wybieraj wpisu o najniższym numerze ani najczęstszym miejscu. Przygotuj zdanie dla redaktora pierwszej wersji wydruku, odróżniające informację niepełną od informacji sprzecznej z katalogiem. Następnie wyjaśnij, dlaczego w innej kolekcji z otwartym katalogiem nawet kompletna lista dwóch nazw nie musi wyczerpywać wszystkich opcji.

### Stacja D. Zmiana oznaczenia bez zmiany pochodzenia

| Wersja | Wpis | M | W | O |
|---|---|---|---|---|
| V1 | X1 | X | 1 | koło |
| V1 | X2 | X | 2 | koło |
| V1 | Y1 | Y | 1 | koło |
| V2 | X1 | X | a | koło |
| V2 | X2 | X | b | koło |
| V2 | Y1 | Y | a | koło |

W V2 redakcja zamieniła numery lokalne na litery: 1 na a, 2 na b. Nie dokonano żadnej zmiany przypisania obiektu do miejsca ani wyglądu. Fikcyjna ulotka twierdzi, że w nowej wersji powstały trzy nowe źródła znaku i że X1 oraz Y1 są teraz tym samym obiektem.

Porównaj V1 i V2 przy pomocy stałych identyfikatorów oraz jawnej tablicy zamiany. Wskaż, które pola są zmienione, a które nie. Co oznacza wspólna litera a? Napisz poprawkę do ulotki. Następnie wyobraź sobie osobną wersję V3, której autor nie podał tabeli zamiany, a jedynie listę nowych liter i wyglądów. Czy można wtedy bezwarunkowo przypisać wszystkie litery do starych numerów? W odpowiedzi rozróżnij zmianę oznaczeń od braku informacji o relacji między oznaczeniami. Nie zakładaj, że każda zgodna nazwa ma wspólną historię.

### Stacja E. Dwie tezy o tym samym katalogu

W ostatnim albumie osoba czytająca V1 napisała: „W obrębie kategorii gwiazdy występują różne lokalne warianty jednego miejsca”; inna napisała: „Kategoria gwiazdy obejmuje także różne miejsca”. Obie osoby twierdzą, że zdania wzajemnie się wykluczają. Weź ponownie tabelę ze stacji A. Sformułuj dwa konkretne porównania stanowiące uzasadnienie każdego zdania. Następnie sprawdź, czy każde zdanie nadal jest prawdą dla szczegółowej kategorii „gwiazda pusta”. 

Zaproponuj również prosty fikcyjny katalog czterech znaków, w którym zachodzi pierwsze zjawisko, lecz nie drugie. W drugim katalogu powinno zachodzić drugie zjawisko, lecz nie pierwsze, przy jawnie ustalonym zakresie kategorii. Zapisz przykłady w postaci tabeli M / W / O, unikając zamiany oznaczeń lokalnych w globalne identyfikatory. Przeczytaj koleżance lub koledze wniosek w neutralnym języku, bez przypisywania osobie przekonań, zdolności czy stanu zdrowia. Jeśli pracujesz samodzielnie, przygotuj dwa zdania i porównaj je z oddzielnym kluczem.

## 🎞️ Mapa interaktywna

[H5P: mapa miejsca i wariantu](../h5p/1_7_praktyka_mapa_miejsce_wariant.h5p) — otwórz cztery pola, porównaj przykłady w czterech slajdach, sprawdź trzy odpowiedzi. Opcjonalny GIF pokazuje kolejne cztery pola przez 1 sekundę każde i nie zapętla się; pełna alternatywa tekstowa jest w tej lekcji i samym pakiecie. Nie przeprowadzano testu renderowania w Moodle.

[Klucz](1_7_praktyka_miejsce_wariant_zakres_klucz.md) | [Samotest 12 pytań](1_7_praktyka_miejsce_wariant_zakres_samotest.md)

## 📚 Źródła pojęć (bez przenoszenia procedur)

- NHGRI, [Genetic Testing Report – Glossary](https://www.genome.gov/10002399/genetic-testing-reportglossary), EN, publikacja archiwalna; definicje locus heterogeneity i allelic diversity. Nie jest aktualną wytyczną kliniczną.
- NCBI, [MeSH – Genetic Heterogeneity](https://ncbi.nlm.nih.gov/mesh/68018740), EN, hasło terminologiczne; odnosi się do zróżnicowania mechanizmów przy podobnych cechach.
- NHGRI, [Understanding the Fundamentals: The Language of Genetics](https://www.genome.gov/Multimedia/Slides/WGT/Wildin.pdf), 2015, EN, slajdy edukacyjne; tylko terminologia, nie zastosowanie medyczne.

Multimedia, odsyłacze publiczne sprawdzone w metadanych; nie oceniano odtwarzania i licencji na reprodukcję, nie kopiujemy:
- NHGRI, [Bob Wildin – Understanding the Fundamentals, transkrypcja wykładu](https://www.genome.gov/Multimedia/Transcripts/WGT/Wildin_transcript.pdf), czerwiec 2015, EN, USA, dostępna transkrypcja do porównania nazw pojęć.
- [Genetic Heterogeneity of Loci – In-Depth Study – Prof. Sanabria](https://www.youtube.com/watch?v=tT_W9Y75u8w), 2024 według indeksu, materiał edukacyjny kierowany do brazylijskich uczniów (PT, języka dźwięku nie sprawdzono); porównaj wyłącznie tytuł i termin, nie stosuj treści do przypadków.
- [Genetic heterogeneity (locus and allelic)](https://www.youtube.com/watch?v=UTla-hsd82M), 2014 według indeksu, tytuł EN; autor i język nagrania niepotwierdzone. Pomocniczy odsyłacz do terminologii, nie źródło rozstrzygnięć.

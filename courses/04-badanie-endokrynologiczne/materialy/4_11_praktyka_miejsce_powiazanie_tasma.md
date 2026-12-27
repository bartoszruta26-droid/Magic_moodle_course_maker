# 4.11. Praktyka formująca: zawartość miejsc a powiązanie na jednej taśmie

🧭 Temat programowy: diagnostyka onkologiczna w endokrynologii, ogólny kontekst terminologii genetycznej. Wyłącznie samodzielny, **nieoceniany** warsztat logiczny na fikcyjnych papierowych taśmach z figurami. Nie ma materiału biologicznego, rzeczywistych sekwencji DNA, genów, wariantów, danych rodzinnych, oceny ryzyka ani badań klinicznych. Model nie jest algorytmem do analizy genomu i nie daje podstaw do wnioskowania o osobie. Nie wykonujemy żadnych czynności laboratoryjnych. Przygotuj zeszyt; po rozwiązaniu pięciu stacji otwórz [klucz](4_11_praktyka_miejsce_powiazanie_tasma_klucz.md) i [samotest](4_11_praktyka_miejsce_powiazanie_tasma_samotest.md).

## Kontekst pojęciowy

W genetyce odróżnia się lokalizację, wariant pola informacji oraz powiązanie elementów znajdujących się na jednej kopii. Słownik NHGRI wyjaśnia między innymi pojęcia allelu, genotypu i haplotypu. Allel wiąże alternatywną wersję informacji z odpowiednim miejscem. Genotyp w obrębie danego locus opisuje występujące tam warianty. Haplotyp nawiązuje do układu wariantów na jednym chromosomie. Zatem nie zawsze wystarcza wiedza o zawartości poszczególnych miejsc, by wiedzieć, które warianty występują razem na jednej fizycznej kopii. Rozróżnienie jest związane z terminem faza w analizie informacji genetycznej. W tym warsztacie uczymy się tylko różnicy logicznej pomiędzy zapisem zawartości a zapisem powiązań. Nie wyjaśniamy metod ustalania fazy w biologii ani interpretacji rzeczywistych wariantów.

Stworzyliśmy fikcyjny katalog „Sowa”. Każdy zestaw zawiera dokładnie dwie papierowe taśmy o jednakowej liczbie oznaczonych miejsc. W każdym miejscu taśmy znajduje się jeden symbol wybrany z pary określonej przez autora. Zamiast liter używamy słów Góra, Most, Sowa, Liść, Fala, Gwiazda, aby model nie mógł zostać pomylony z rzeczywistą sekwencją. Wszelkie symetryczne rozpisania dwóch taśm opisują ten sam zestaw, jeśli zamieniono wyłącznie ich kolejność w wykazie, a nie zawartość poszczególnych taśm. To ważne założenie modelu. Jeżeli w zadaniu podano identyfikatory taśm T1 i T2, odróżniamy natomiast ich konkretną tożsamość w katalogu. Zmiana kolejności prezentacji nie zmienia tożsamości, ale przypisanie znaku do innej taśmy to zmiana danych.

| Kod | Pytanie logiczne | Znaczenie |
|---|---|---|
| M | Co znajduje się w danym miejscu obu taśm? | Zawartość miejsca, bez informacji o rozdziale na taśmy. |
| T | Jakie znaki występują razem na konkretnej taśmie? | Powiązanie pomiędzy miejscami. |
| I | Czy mamy identyfikator taśmy i zgodną kolejność miejsc? | Rozróżnienie tożsamości od kolejności prezentacji. |
| G | Czego nie rozstrzyga podsumowanie? | Granica wnioskowania, bez zgadywania. |

Można zapisać osobno zawartość miejsca 1 jako Góra oraz Most, a zawartość miejsca 2 jako Liść oraz Sowa. To prawdziwe informacje o dwóch miejscach. Nie wynika z nich, czy Góra jest połączona z Liściem na jednej taśmie, czy z Sową. Są dostępne co najmniej dwa różne pełne układy, a podsumowania miejsc mogą być identyczne. Przygotowanie czytelnej tabeli nie usuwa tej niejednoznaczności. Aby rozróżnić układy, potrzebna jest dodatkowa informacja o powiązaniu.

Inny przypadek występuje wtedy, gdy oba symbole w danym miejscu są takie same. Na przykład w miejscu 2 są dwa Liście. Wówczas każda taśma ma Liść jako znak z miejsca 2, niezależnie od przypisania symboli w innym miejscu. Nadal możemy nie mieć identyfikatorów źródłowych taśm lub informacji o dalszych miejscach. Nie należy rozciągać jednej rozstrzygniętej więzi na cały układ. W szczególności nie obliczamy prawdopodobieństw prawdziwego dziedziczenia ani nie oceniamy cech biologicznych. Nie ma tu odpowiednika dominacji, choroby ani skutku zdrowotnego.

## Mapa pojęć

![Mapa M, T, I i G: miejsca, taśmy, identyfikatory i nieznane powiązanie](../assets/4_11_praktyka_mapa_miejsce_tasma.svg)

*Diagram własny – czysto papierowe figury. Dwie kolumny zawartości oraz możliwe dwa różne grupowania poziome. Żadna taśma nie przedstawia rzeczywistej cząsteczki.*

```mermaid
flowchart TD
 M["M: zawartość miejsc"] --> A["Układ papierowy 1"]
 M --> B["Układ papierowy 2"]
 I["I: stabilne identyfikatory"] --> T["T: informacja o powiązaniu"]
 T --> G["G: co jest rozstrzygnięte"]
 A --> G
 B --> G
```

Alternatywa tekstowa: z zawartości każdego miejsca można odczytać znaki, ale z samego zestawienia nie wynika ich przydział do taśm. Dodatkowy zapis wspólnej taśmy może rozstrzygnąć konkretną relację. Stabilne identyfikatory są potrzebne, jeśli opisujemy tożsamość pojedynczej taśmy. Nieznana relacja pozostaje nieznana.

## Rozwiązany przykład 📝

Narrator podał: miejsce 1 zawiera Górę i Most, miejsce 2 zawiera Liść i Sowę. Możliwe są następujące dwa układy nienumerowanych taśm:

| Układ | Taśma pierwsza | Taśma druga |
|---|---|---|
| U | Góra, Liść | Most, Sowa |
| V | Góra, Sowa | Most, Liść |

W U zapis „Góra i Liść występują razem” jest zgodny z pierwszą taśmą. W V Góra i Liść znajdują się na różnych taśmach. Podsumowania M obu miejsc są takie same. Jeśli zamienimy miejscami całe taśmy w U, np. najpierw pokażemy Most i Sowę, nadal pozostanie układ U. Przeniesienie samego Liścia z pierwszej na drugą taśmę i odwrotny ruch Sowy zmienia jednak pełny układ na V. Należy odróżnić zmianę porządku czytania od zmiany powiązania. 

Jeśli dodatkowa karta źródłowa potwierdzi „Góra występuje razem z Sową”, eliminuje U w tym zamkniętym modelu dwóch taśm i dwóch miejsc. Nie oznacza to, że wiadomo wszystko o reszcie dłuższego katalogu. Wniosek dotyczy dokładnie tych dwóch miejsc i tych figur. Bez dodatkowej karty nie ma podstawy do wybrania V. Nie przydzielamy prawdopodobieństwa U i V po połowie, ponieważ zadanie nie podaje mechanizmu tworzenia zestawów. Sam fakt, że istnieją dwie możliwości, nie ustala ich równych szans. 

## Stacja 1. Podsumowania miejsc i pełne układy

Wszystkie taśmy mają po dwa miejsca, zawsze kolejno 1, 2.

| Zestaw | Taśma A | Taśma B |
|---|---|---|
| K | Góra, Sowa | Most, Liść |
| L | Góra, Liść | Most, Sowa |
| R | Most, Liść | Góra, Sowa |
| S | Góra, Liść | Most, Liść |

Sporządź podsumowania M każdego miejsca, z zachowaniem obu wystąpień nawet wtedy, gdy znaki są jednakowe. Porównaj K i L, następnie K i R. Które zestawy zawierają te same pełne, nienumerowane taśmy? Które zawierają identyczne podsumowania miejsc, ale odmienne powiązania? Dla S ustal, czy Góra występuje razem z Liściem oraz czy Most występuje razem z Liściem. Wyjaśnij, dlaczego dwukrotne wystąpienie Liścia nie oznacza jednego papierowego znaku należącego do dwóch taśm jednocześnie.

W drugiej części przyjmij, że oznaczenia A i B są trwałymi identyfikatorami, a nie miejscami na ekranie. Czy K i R opisują wtedy identyczne przypisanie znaków do konkretnych identyfikatorów? Ułóż dwa zdania: jedno o pełnych nienumerowanych układach, drugie o przypisaniu do taśm A/B. Nie zamieniaj ich na jedno ogólne stwierdzenie „te same dane”. 

## Stacja 2. Trzy miejsca i nieznane połączenie

W zestawie P narrator podał podsumowanie trzech miejsc: M1 = Góra, Most; M2 = Sowa, Liść; M3 = Fala, Gwiazda. Nie podano żadnego powiązania. Zapisz możliwe pełne układy, przyjmując tylko dla uporządkowania wypowiedzi, że pierwszą taśmą na liście zawsze jest ta zawierająca Górę. Nie jest to identyfikacja źródłowa, lecz wygodny sposób niepowtarzania układów po zamianie kolejności listy.

Wypisz cztery możliwości przypisania znaków z miejsc 2 i 3 do taśmy z Górą, a potem uzupełnij drugą taśmę znakami pozostałymi w każdym miejscu. Nie zmieniaj kolejności miejsc na taśmach. Teraz dodatkowa fikcyjna notatka brzmi „Góra i Sowa są razem”. Skreśl układy sprzeczne z tym opisem. Czy relacja Góra–Fala jest już ustalona? Dopiero następna niezależna karta mówi „Góra i Gwiazda są razem”. Jakie układy pozostają dopuszczalne?

Zamiast przypisywać prawdopodobieństwo, wyjaśnij, które informacje zostały rozstrzygnięte, a które pozostawały nieznane w kolejnych etapach. Gdyby dodatkowa notatka była tylko przypuszczeniem redaktora, czy wolno skreślić układy jako sprzeczne ze stwierdzonymi danymi? W zadaniu obowiązuje rozróżnienie między informacją potwierdzoną a roboczym przypuszczeniem.

## Stacja 3. Jedno miejsce wspólne, inne nieustalone

W zestawie Q miejsce 1 ma Górę i Most, miejsce 2 dwa Liście, miejsce 3 Falę i Gwiazdę. Narrator nie podaje identyfikatora żadnej taśmy. Zapisz możliwe nienumerowane pełne układy, utrzymując taśmę z Górą na pierwszym miejscu wykazu. Wskaż relacje, które zachodzą w obu układach i relacje, które nie są rozstrzygnięte. Czy pewna więź Góra–Liść ustala automatycznie więź Góra–Fala? Czy Liść może występować równocześnie razem z Górą oraz razem z Mostem? Wyjaśnij to, odwołując się do dwóch osobnych wystąpień znaku.

Kolega twierdzi, że w Q istnieje tylko jeden układ, bo miejsce 2 nie ma różnicy między taśmami. Przygotuj kontrprzykład. Podaj jedną dodatkową potwierdzoną relację, która odróżniłaby oba warianty w tej grze. Następnie zauważ, że nawet po takim doprecyzowaniu nadal nie znamy trwałych identyfikatorów taśm. Wniosek o zawartości zestawu bez etykiet nie staje się automatycznie wnioskiem o tożsamości źródła. Nie interpretujemy układu jako biologicznej informacji o człowieku ani nie formułujemy żadnych skutków zdrowotnych.

## Stacja 4. Fragmenty i brak wspólnego identyfikatora

Katalog zapisuje dwa osobne fragmenty. Fragment F1 obejmuje miejsca 1,2 i zawiera taśmę (Góra, Sowa) oraz taśmę (Most, Liść). Fragment F2 obejmuje miejsca 2,3 i zawiera (Sowa, Fala) oraz (Liść, Gwiazda). Narrator gwarantuje specjalną regułę tego zadania: oba fragmenty pochodzą z dokładnie tego samego zestawu i tych samych dwóch taśm, a symbol w miejscu 2 jest rozróżnialny. Podaj pełne połączenie dla miejsc 1,2,3 i uzasadnij, dlaczego w tym zamkniętym modelu można połączyć fragmenty jednoznacznie.

Następnie wariant G1 zawiera (Góra, Liść), (Most, Liść); wariant G2 zawiera (Liść, Fala), (Liść, Gwiazda). Gwarancja tej samej pary taśm pozostaje, ale oba wystąpienia Liścia są nierozróżnialne, a trwałych identyfikatorów brak. Rozpisz dwa możliwe pełne połączenia. Wyjaśnij, dlaczego samo wspólne słowo Liść nie wystarcza do ustalenia relacji Góra–Fala.

Na koniec rozważ wariant, w którym narrator usuwa gwarancję, że fragmenty F1 i F2 pochodzą z tego samego zestawu. Czy pomimo różnic w symbolach w miejscu 2 wolno je bezwarunkowo połączyć? Zapisz, które założenia są potrzebne do każdej konkluzji. Nie proponujemy żadnych rzeczywistych metod łączenia danych genomowych. Wszystkie relacje w tej grze są podane wprost jako reguły narratora, a gra służy wyłącznie uzasadnianiu logicznego wniosku.

## Stacja 5. Recenzja komunikatu

Redaktor sporządza streszczenie: „Posiadamy wszystkie trzy miejsca, więc znamy pełne taśmy; przypisanie do źródła jest oczywiste; w miejscu zawierającym dwa Liście nie ma żadnej niepewności co do całego zestawu; znalezienie jednego wspólnego znaku pozwala połączyć wszystkie fragmenty”. Dysponujesz wyłącznie zapisami P przed doprecyzowaniem, Q, F i G oraz założeniami podanymi w poprzednich stacjach. Nie wolno dodawać niezapisanych identyfikatorów.

Zredaguj każde zdanie z rozdzieleniem M, T, I i G. Podaj konkretną alternatywę z P, która podważa pierwsze stwierdzenie, porównaj Q i jego możliwe układy, wyjaśnij, która informacja pozwalała na połączenie F, ale nie wystarczyła w G. Zamiast ogólnego hasła „wszystko niepewne”, wskaż, co jest już wiadomo, czego nie wiadomo, oraz jakiej określonej informacji brakuje. Przedstaw oddzielnie niepewność o połączeniu symboli i brak trwałego identyfikatora źródła; czy rozwiązanie pierwszej usuwa automatycznie drugi brak? Na zakończenie podaj zdanie stanowiące granicę stosowania analogii: modele nie opisują osób ani rzeczywistych sekwencji, nie dowodzą żadnych własności medycznych.

## Interaktywna powtórka i źródła

[H5P](../h5p/4_11_praktyka_mapa_miejsce_tasma.h5p) przewiduje cztery odkrywane pola, cztery fazy, własną krótką animację i trzy pytania z feedbackiem. Pełny odpowiednik tekstowy to tabela M/T/I/G i rozwiązany przykład. Nie testowano renderu w Moodle.

- NHGRI, [Genotype](https://www.genome.gov/genetics-glossary/genotype) i [Haplotype](https://www.genome.gov/genetics-glossary/haplotype), EN, definicje terminów i narracje edukacyjne, USA, wersje sprawdzono 27.12.2026.
- EMBL-EBI, [What are variants, alleles and haplotypes?](https://www.ebi.ac.uk/training/online/courses/human-genetic-variation-introduction/what-is-genetic-variation/what-are-variants-alleles-and-haplotypes/), EN, Europa, słownictwo.
- Joseph Ross, [Genotypes](https://www.youtube.com/watch?v=Lt1VNnrl84U), 24.01.2017, EN, opis zawiera rozdziały o genotypie i haplotypie.
- MIT, [Compbio Lecture 13 – Population Genetics (Fall 2019)](https://www.youtube.com/watch?v=GCE9VHuLyAw), EN, USA, wyłącznie kontekst słownictwa o haplotypach, bez wykorzystania metod i rzeczywistych przykładów.
- Brian Browning, University of Washington, [Haplotype phasing: methods and accuracy, CGSI 2022](https://www.youtube.com/watch?v=qscz5kM4b3A), EN, USA, informacja o problemie ustalania fazy; nie korzystamy z opisanych metod.

Metadane sprawdzono 27.12.2026, nagrań oraz narracji nie odtwarzano. Tematyka źródeł może wykraczać poza zakres ćwiczenia, do którego stosujemy wyłącznie pojęcia, bez wykonywania omówionych metod. Licencji swobodnej reprodukcji całości nie potwierdzono; nie kopiujemy grafiki, audio, slajdów ani danych. Materiały są anglojęzyczne; nie dodajemy przypadkowych niezweryfikowanych linków tylko dla różnorodności.

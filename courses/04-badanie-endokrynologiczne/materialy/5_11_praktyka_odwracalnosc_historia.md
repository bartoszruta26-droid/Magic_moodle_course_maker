# 5.11. Praktyka formująca: odwracalność zapisu, uproszczenie i historia kopii

**Powiązanie programowe:** moduł 5.11 „Zasady interpretacji wyników badań obrazowych”, część dotycząca kompletności, dokumentacji i archiwizacji. Ten dodatek jest wyłącznie samodzielnym ćwiczeniem papierowym, dotyczącym rozumienia zapisu symbolicznego. Nie przedstawia rzeczywistych obrazów, urządzeń, danych medycznych, plików DICOM ani sposobów przygotowania lub oceniania badań. Nie jest instrukcją obsługi aparatury, diagnostyki, terapii, programowania ani zmiany dokumentacji. Wszystkie ciągi liter i identyfikatory są wymyślonymi kartami archiwum bibliotecznego. Bez punktów, bez oceny i bez zbierania danych uczestników.

## 🎯 Cztery pojęcia: Ź / R / U / H

Wyobraź sobie katalog, w którym oryginalną kartę wydrukowano kilkoma sposobami. Jedna kopia ma inne odstępy, ale zachowuje treść i pozwala dokładnie odtworzyć znaki. Druga zamienia kilka rozróżnialnych liter na jedną wspólną kategorię. Trzecia powstaje z drugiej przez przepisanie tekstu w dłuższej formie. Czy trzecia ma teraz tę samą zawartość, co pierwsza? Nie, jeśli wcześniejsze uproszczenie usunęło rozróżnienia, których nie przekazano żadnym dodatkowym źródłem.

W archiwizacji zarówno sposób reprezentacji, jak i historia obiektu mają znaczenie. W udokumentowanym standardzie DICOM PS3.3, wydaniu 2023a, istnieje odrębna informacja o tym, czy obiekt był poddany kiedyś kompresji stratnej. Zapis ten dotyczy historii, a nie wyłącznie bieżącego opakowania danych. Przytoczony przykład służy wyłącznie uzasadnieniu ćwiczenia z historii reprezentacji. Nie opisujemy reguł technicznych ani nie modyfikujemy żadnych rzeczywistych plików; z samego faktu użycia kompresji nie wyciągamy wniosków o przydatności badania lub jakości rozpoznania. Rozważania o rzeczywistych obiektach wymagają odpowiednich specjalistów, aktualnej dokumentacji i reguł organizacyjnych.

**Ź — źródło.** W modelu jest to dokładnie określony ciąg liter w kolejności od lewej do prawej. Liczba liter, ich kolejność, wielokrotność i rozróżnienie między literami są częścią treści. Litery nie oznaczają narządów, natężeń, klas wyniku ani żadnych cech medycznych. Karta może też zawierać własny identyfikator niezależny od ciągu; dwie karty o jednakowej treści mogą być odrębnymi obiektami.

**R — reprezentacja odwracalna.** Można umówić się, że kilka identycznych liter obok siebie zapisuje się jako litera i liczebność. Jeżeli umowa jest jednoznaczna, odtworzenie przywraca dokładnie wszystkie znaki i ich kolejność. Zapis A4 oznacza cztery kolejne A, a nie numer karty. Nie stosujemy tutaj żadnego rzeczywistego kodu kompresji ani programu; uczestnik tylko przepisuje znaki na kartce, zgodnie ze zrozumiałym słownikiem. Istotna jest możliwość odtworzenia źródła, nie sam fakt skrócenia zapisu.

**U — uproszczenie.** Jeśli A i B zamieniamy na X, znika informacja o tym, która z tych liter znajdowała się w danej pozycji. Kiedy ponownie rozpiszemy X na bieżące znaki, nie otrzymamy dawnej informacji o A i B. Potrzebowalibyśmy dodatkowej, odrębnie zachowanej wiadomości. Uproszczony zapis może być użyteczny do odrębnego pytania, na przykład dotyczącego łącznej liczby znaków, ale nie może zastępować źródła w zadaniu wymagającym rozróżnienia A i B. Tego nie naprawia nowa nazwa karty, dłuższy wydruk ani przekonujące brzmienie komentarza.

**H — historia.** Zapisujemy w modelowym rejestrze, z jakiej karty pochodzi kopia, jaką umowę zastosowano oraz czego brakuje. Historia znanego uproszczenia nie znika, kiedy bieżąca reprezentacja jest odwracalna względem uproszczonej już karty. Odwracalność należy zawsze odnosić do określonej pary obiektów: czy można odtworzyć bez zmian to, co było bezpośrednim wejściem, czy całą treść oryginalnego źródła? Są to różne pytania. Nie zakładamy też, że braku historii można przypisać znaczenie „nigdy nie zmieniano”.

Wszystkie czynności poniżej wykonasz z pomocą wydrukowanej tabeli. Nie potrzeba komputera, programu edycji obrazu ani dostępu do plików zdrowotnych. Uczestnik może wykonać zadania samym opisem słownym; kolor i animacja są jedynie uzupełnieniem.

![Mapa czterech pól: źródło, odwracalność, uproszczenie i historia](../assets/5_11_praktyka_mapa_odwracalnosci.svg)

[H5P: mapa odwracalności](../h5p/5_11_praktyka_mapa_odwracalnosci.h5p) — cztery pola odkrywane samodzielnie, przewijane fazy, krótka jednorazowa animacja i trzy pytania z informacją zwrotną. Alternatywa dostępna bez animacji: tekst Ź/R/U/H i rozwiązany przykład niżej. Pakiet nie był uruchamiany ani importowany do Moodle, wymaga odrębnej kontroli dostępności i zgodności.

```mermaid
flowchart TD
  A["Ź: oryginalne litery"] --> R["R: inny zapis bez utraty"]
  R --> B["Odtworzona treść źródła"]
  A --> U["U: połączenie odmiennych klas"]
  U --> C["Nowa karta uproszczona"]
  C --> D["R względem nowej karty"]
  D --> E["Nie odzyskuje wcześniejszych rozróżnień"]
  A --> H["H: historia źródła i kopii"]
  U --> H
  R --> H
```

Alternatywa: za pomocą odwracalnej zmiany zapisu źródło może zostać odtworzone. Po nieodwracalnym uproszczeniu odwracalny zapis zachowuje już tylko uproszczoną treść. W obydwu gałęziach należy zachować informację o pochodzeniu.

## 📝 Przykład rozwiązany — kartoteka fikcyjnych liter

Karta K1 ma treść AAABBC. Każda litera jest jednym znakiem w uzgodnionym alfabecie; znaczenie znaku wynika wyłącznie z reguł gry. Zapis odwracalny K2 to A3 B2 C1. Odtworzenie daje AAABBC, dokładnie sześć znaków we właściwej kolejności. Gdy liczymy tylko liczbę par litera–liczebność, mamy trzy pary. Jeśli para zajmuje dwa umowne pola, potrzeba łącznie sześciu pól. W tym prostym przypadku zysk liczby pól wynosi zero. Nie zmienia to odwracalności reprezentacji.

Karta K3 powstaje przez zamianę każdej litery A lub B na X, przy pozostawieniu C. Jej treść to XXXXXC. Źródłowa kolejność rozróżniająca A i B zniknęła, chociaż długość ciągu wynosi nadal sześć. W gruncie rzeczy zarówno AAABBC, BBBAAC, jak i ABABAC mogą dać ten sam uproszczony ciąg. Jeżeli zastosujemy zapis X5 C1, a następnie przepiszemy go na XXXXXC, zachowamy K3, lecz nie odtworzymy K1. Te dwa etapy są odwracalne tylko względem bezpośredniego wejścia, nie całej historii.

| Karta | Bezpośrednie źródło | Treść | Rozróżnienie A/B |
|---|---|---|---|
| K1 | brak wcześniejszej karty w modelu | AAABBC | zachowane |
| K2 | K1 | A3 B2 C1 | odtwarzalne |
| K3 | K1 | XXXXXC | utracone w tej kopii |
| K4 | K3 | X5 C1 | nadal nieodtwarzalne ze znanego ciągu |

Gdyby ktoś zapytał o liczbę znaków C, wszystkie cztery wersje umożliwiają poprawną odpowiedź: jest jeden. Gdy pytanie dotyczy liczby znaków A w oryginalnej karcie, K1 i K2 zawierają wystarczającą informację, ale K3 i K4 same jej nie zawierają. Nie oceniamy ogólnie „lepszej” i „gorszej” karty; sprawdzamy, czy zachowała informację wymaganą do jawnego pytania. W praktyce zawsze nazywaj obiekt i cel odczytu, zamiast wnioskować z etykiety, wielkości pliku lub wyglądu.

## ✍️ Pięć niezależnych stacji

Do każdego zadania potrzebujesz wyłącznie tekstu i ołówka albo własnego opisu słownego. Po wykonaniu stacji porównaj z [kluczem samokształceniowym](5_11_praktyka_odwracalnosc_historia_klucz.md), a potem wykonaj [samotest](5_11_praktyka_odwracalnosc_historia_samotest.md). Nie wprawiamy w ruch żadnej aparatury ani programów.

### Stacja 1. Kiedy skrócony zapis jest odwracalny?

Na kartach A1–A4 znajdują się ciągi:

| ID | Ciąg |
|---|---|
| A1 | AAAAAABB |
| A2 | ABABABAB |
| A3 | AAABBBCC |
| A4 | AABBAABB |

W umowie każda kolejna grupa jednakowych sąsiadujących liter jest zapisywana jako jedna para: litera i liczebność. Nie można łączyć dwóch grup tej samej litery rozdzielonych przez inną literę, bo zmieniłaby się kolejność. Każdy ciąg ma długość osiem. W naszym modelu para zajmuje dwa umowne pola bez liczenia odstępów, liczebności są jednocyfrowe.

1. Zapisz każdą kartę jako ciąg par, następnie odtwórz każdą literę w kolejności.
2. Policz, ile par i umownych pól wymaga każda reprezentacja. Porównaj z ośmioma polami oryginału, nie z liczbą odrębnych liter alfabetu.
3. Wskaż karty, dla których zapis jest krótszy, jednakowy lub dłuższy. Czy karta o najdłuższej reprezentacji straciła jakąkolwiek informację?
4. Zaproponuj dodatkowy ośmioznakowy ciąg trzech grup sąsiadujących znaków. Sprawdź odwrócenie zapisu.
5. Wyjaśnij różnicę między grupowaniem według kolejności a spisem liczby wystąpień poszczególnych liter.

Celem jest dostrzeżenie, że sprawność skracania zapisu nie jest tym samym co jego odwracalność. Odwracalne przedstawienie może być nawet dłuższe. Nie przenosimy tej prostej rachuby umownych pól na rzeczywiste formaty.

### Stacja 2. Informacja po połączeniu kategorii

Archiwum szkolne ma trzy karty B1 = AABCCB, B2 = BBA CCA (bez spacji: BBACCA), B3 = ABACCB. W każdej A i B są dwoma odrębnymi literami. Zasada uproszczenia zastępuje obie przez X, a C zachowuje.

Dla każdej karty zapisz uproszczoną treść. Wydaje się, że po uproszczeniu wyglądają podobnie: sprawdź, czy rzeczywiście wszystkie ciągi są identyczne. Ustal liczbę X i C, a następnie spróbuj odpowiedzieć, która karta miała więcej A od B — najpierw z bezpośredniego źródła, potem z samej uproszczonej treści. Jeśli odpowiedź wymaga źródła, nie wpisuj zera.

Przygotuj trzy pytania do wydrukowanej karty uproszczonej: o długość, o liczbę C i o liczbę A. Dla każdego wyjaśnij, czy istnieje jednoznaczna odpowiedź. Ktoś sugeruje, aby każdy X zamienić na A, ponieważ tak „odzyskamy” początkowe znaki. Zapisz, dlaczego byłaby to jedynie nowa umowa tworzenia kolejnej karty, a nie rekonstrukcja źródła.

Na dodatkowej kartce zapisz dwa różne ciągi sześciu liter A/B/C, które dają XXXCCX. Policz, ile różnych źródeł może odpowiadać tej postaci, jeżeli każda z czterech pozycji X może niezależnie pochodzić od A albo od B. Wyprowadź liczbę przez mnożenie możliwości; potem wyjaśnij, dlaczego ta liczba nie jest dowodem na istnienie tylu faktycznych kart w archiwum.

### Stacja 3. Historia zachowana i historia nieudokumentowana

Drukarnia szkolna prowadzi modelowy rejestr czterech kart:

| ID | Bezpośrednia podstawa | Działanie | Treść |
|---|---|---|---|
| C1 | źródłowa karta | brak zmiany | AABBCC |
| C2 | C1 | zapis grupowy R | A2 B2 C2 |
| C3 | C2 | odtworzenie, następnie A/B → X | XXXXCC |
| C4 | C3 | zapis grupowy R | X4 C2 |
| C5 | brak udokumentowanej podstawy | nieznane | X4 C2 |

Opisz dla każdej karty, czy można odtworzyć bezpośrednie wejście wyłącznie z bieżącego tekstu i podanej umowy. Dla C2 odpowiedź dotyczy C1, dla C4 odpowiedź dotyczy C3. Dla C3 nie trzeba przytaczać sposobu odtwarzania K1, lecz wyjaśnić, co nie jest już zapisane. Dla C5 zaznacz brak udokumentowanego pochodzenia zamiast przypisywać tej karcie automatycznie historię C4.

Teraz opisz dwie różne sytuacje: odtworzenie C1 przy dostępie do zachowanego C1 lub C2 oraz próbę odtworzenia C1 z samego C4. Pierwsze jest możliwe w naszym modelu, drugie nie zawiera wystarczającej informacji. Rozróżnienie dotyczy dostępności źródła, nie opinii o jakości wydruku.

Ułóż krótkie notatki dla archiwisty. Przy C4 zapisz, jaka informacja została utracona wcześniej i co obecnie można odtworzyć. Przy C5 poproś o ustalenie podstawy kopii. Nie zmieniaj poprzednich wpisów, nie twórz dodatkowej fikcyjnej historii dla C5.

### Stacja 4. Zachowana liczba znaków, zmieniona kolejność

Dostajesz trzy ciągi D1 = AABBCD, D2 = ABCABD, D3 = DCBBAA. Wszystkie mają sześć znaków. Na odrębnej karcie widnieje spis wystąpień: A2, B2, C1, D1. Zespół próbuje odtworzyć oryginalny ciąg, korzystając tylko ze spisu. Nie ma dostępu do trzech źródeł.

Sprawdź, czy spis zgadza się ze wszystkimi trzema ciągami. Następnie ustal, czy pozwala odtworzyć ich kolejność. Czy spis można utożsamić z zapisem grup sąsiadujących liter? Uzasadnij różnicę przez przykład D2. Spis sortowany alfabetycznie nie jest tym samym co kolejność występowania grup.

Odpowiedz na pytania: ile razy występuje B? Jaki jest pierwszy znak? Czy w danym źródle istnieją dwa B obok siebie? Każde pytanie określ jako rozstrzygalne lub nierozstrzygalne ze spisu. Przedstaw odpowiedzi po otrzymaniu dostępu do D1, D2 i D3. Nie zgaduj, jaka była wybrana karta, tylko napisz, od jakiej informacji zależy odpowiedź.

### Stacja 5. Rejestr pełny czy częściowy?

W katalogu E znajduje się sześć kart. Ich pola M (znana podstawa), R (udokumentowany sposób zapisu) i T (dostępna treść) oznaczono słowami tak/nie. „Nie” oznacza brak danej informacji w katalogu, nie faktyczne nieistnienie obiektu.

| Karta | M | R | T |
|---|---|---|---|
| E1 | tak | tak | tak |
| E2 | tak | tak | tak |
| E3 | tak | nie | tak |
| E4 | nie | tak | tak |
| E5 | tak | tak | nie |
| E6 | nie | nie | nie |

Policz pokrycie każdego pola i odsetek kart z wszystkimi trzema polami. W drugim raporcie archiwista uzupełnia R dla E3 i M dla E4, a przy E5 nadal brakuje treści. Oblicz nowe liczby. Czy poprawa kompletności metadanych gwarantuje odtworzenie oryginału w każdym przypadku? Uzasadnij, biorąc pod uwagę wcześniejszą stację C.

Poproś o odrębne wyjaśnienie E5 i E6. Dla E5 potrzebna jest treść, mimo znanego pochodzenia i metody; dla E6 trzeba dopiero ustalić status dokumentacji. Na koniec ułóż krótki komunikat, który nie sugeruje, że nowe metadane przekształciły treść lub że karta bez metadanych jest na pewno niezmieniona.

## 📚 Źródła i multimedia

- DICOM PS3.3, 2023a, [C.7.6 Common Image IE Modules](https://dicom.nema.org/medical/dicom/2023a/output/chtml/part03/sect_C.7.6.html), EN, dokument normalizacyjny, przywołany wyłącznie jako kontekst pojęć historii reprezentacji, nie instrukcja pracy z plikami ani oceny badań.
- University of Canterbury, Computer Science Field Guide, [Run length encoding](https://www.csfieldguide.org.nz/en/chapters/coding-compression/run-length-encoding/), EN, projekt edukacyjny, strona z osadzonym filmem CS Unplugged; data nie podana w opisie. Uczymy się z idei umów symbolicznych, nie korzystamy z rzeczywistych obrazów.
- Kansas State University, [Compression — Run Length Encoding](https://textbooks.cs.ksu.edu/cs-zero/iii-topics/15-compression-error-checking/01-rle/index.print.html), EN, rozdział z materiałem wideo; data filmu nie podana. Tylko kontekst teoretyczny.
- [Kompresja RLE w Pythonie — Run Length Encoding](https://www.youtube.com/watch?v=SppIJIKSbcs), PL, publiczny opis z 2021 r. według metadanych; autor nie potwierdzony w dostępnym opisie. Opcjonalny link do pojęcia reprezentacji, nie wykonujemy kodu.
- CodeHS, [Run Length Encoding — Python](https://www.youtube.com/watch?v=i2u_Z9mQcOc), EN, 2020 według publicznej metadanej. Nie wykonujemy instrukcji programowych; link ilustracyjny.

Adresy i publiczne opisy sprawdzono 27.12.2026. Nie potwierdzono odtwarzania ani licencji poszczególnych nagrań. Podano jedynie linki; niczego z nagrań nie kopiowano. Autorskie karty, SVG i animacja składają się z abstrakcyjnych znaków. Nie zastępują odrębnego przeglądu merytorycznego kursu.

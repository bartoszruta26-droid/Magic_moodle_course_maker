# 🗂️ Zadanie oceniane 1.7: nakładanie się dwóch oznaczeń kontrolnych na kartach

**Kurs:** badanie pulmonologiczne, [1.7 Bezpieczeństwo, higiena i kontrola zakażeń](../../1_7_bezpieczenstwo_higiena_i_kontrola_zakazen.md) — efekt dotyczący rozumienia odrębnych warstw kontroli oraz granic wnioskowania z dokumentacji. W poniższym zadaniu kontrola oznacza wyłącznie fikcyjne etykietowanie kart w papierowym archiwum szkoleniowym. Nie ma związku liczbowego z bezpieczeństwem rzeczywistych procedur, działaniem wyposażenia, ochroną człowieka, zakażeniami ani ich prawdopodobieństwem. Nie ma tu danych osób, decyzji klinicznych, badań, działań lub zaleceń medycznych. Materiał do recenzji dydaktycznej przed wykorzystaniem w kursie.

## 1. Cel kompetencyjny i sposób pracy

Po zadaniu potrafisz rozpoznać, kiedy dwie deklaracje odnoszą się do tej samej populacji kart, rozdzielić ich udziały marginalne i wspólną część, odczytać wynik warunkowy, a także ustalić granice wiedzy przy niepełnym zapisie. W szczególności nie będziesz mnożyć dwóch udziałów tylko dlatego, że istnieją dwie oddzielne nazwy oznaczeń.

Przeznacz 50–60 minut na cztery stacje. W każdej jest sześć podzadań; każde warte jest jeden punkt, razem 24 punkty. Podaj wyniki jako liczby kart oraz proporcje tam, gdzie polecenie tego wymaga. Krótkie uzasadnienie ma przywoływać konkretny zbiór, warunek lub komplet informacji. Stacja D bada także umiejętność przedstawienia granicy wiedzy i komunikowania wyniku. Nie stosujemy progu zaliczenia w niniejszym materiale, ponieważ wymagałby on osobnego uzgodnienia z prowadzącym. Oddzielny bank 12 pytań GIFT służy powtórzeniu po rozwiązaniu zadania; nie jest automatycznie doliczany do 24 punktów. Klucz przeznaczony jest dla prowadzącego.

Wszystkie wartości pochodzą z modeli wymyślonych na potrzeby zadania. Możesz używać kartki, liczydła lub kalkulatora. Nie potrzebujesz dostępu do realnego archiwum, danych medycznych ani urządzeń. Rysunki są opcjonalne: wszystkie dane znajdują się w tekście.

## 2. Teoria w neutralnym modelu

Zbiór N zawiera różne kartonowe karty z indywidualnymi numerami. Każda może otrzymać oznaczenie A, oznaczenie B, oba oznaczenia lub pozostać bez nich. Konwencja ćwiczenia mówi jedynie, że A i B są dwoma symbolicznymi wynikami fikcyjnej kontroli graficznej. Znak nie stanowi rzeczywistej oceny bezpieczeństwa i nie opisuje żadnej procedury. Pracujemy na kompletnym spisie kart, o ile nie zaznaczono inaczej.

Liczba kart z A zawiera również te, które mają A i B. Podobnie liczba kart z B zawiera wspólną część. Dodając obie liczby, liczymy jednak wspólną część dwukrotnie. Z tego względu liczba kart mających przynajmniej jedno oznaczenie to liczba A plus liczba B pomniejszona o liczbę kart oznaczonych oboma znakami. Liczbę kart bez znaków otrzymamy, odejmując ten wynik od całej liczby kart. Jest to sposób liczenia zbiorów, a nie oszacowanie efektu ochronnego.

Wybierając równomiernie jedną kartę z kompletnego zbioru, można opisać proporcję A i B. Proporcja wspólna nie jest na ogół iloczynem dwóch marginalnych proporcji. Tak jest dopiero w modelu spełniającym warunek niezależności zdarzeń. Wtedy znajomość informacji o B nie zmienia proporcji A w rozważanym rozkładzie. Niezależność nie wynika z różnicy nazw, faktu istnienia dwóch kolumn ani dwóch oddzielnych wydruków z tą samą liczbą wpisów. Zdarzenia rozłączne, które nie mogą wystąpić równocześnie, również nie są automatycznie niezależne, jeśli każde występuje z dodatnią częstością.

Przy znanych wyłącznie liczbach marginalnych można wyznaczyć granice wspólnej części, ale nie jej dokładną wartość. Dolna granica to większa z liczb: zero lub suma liczebności A i B minus N. Górna granica to mniejsza z liczebności A i B. Obie zależą od założenia, że oba marginesy dotyczą tych samych N różnych kart i każdego rodzaju znaku nie liczymy wielokrotnie przy jednej karcie. Gdy raport zawiera powtórzone wydruki lub dotyczy różnych partii, ta reprezentacja wymaga najpierw ustalenia zgodności zakresów.

Wspólna etykieta partii może powodować, że wyniki A i B są częstsze w jednym zakresie, a rzadsze w drugim. Nawet przy lokalnej zgodności z regułą iloczynu w każdej partii wynik po połączeniu partii może nie być zgodny z regułą iloczynu globalnych proporcji. Nie świadczy to samo w sobie o przyczynie zależności. Model nie ustala żadnego mechanizmu rzeczywistego; pokazuje jedynie, jak różni się opis po uwzględnieniu kontekstu grupowego.

## 3. Rozwiązany przykład W

Dwanaście fikcyjnych kart ma następującą strukturę: 4 karty oznaczono oboma znakami, 3 wyłącznie A, 2 wyłącznie B, 3 żadnym.

| W | B obecny | B nieobecny | Razem |
|---|---:|---:|---:|
| A obecny | 4 | 3 | 7 |
| A nieobecny | 2 | 3 | 5 |
| Razem | 6 | 6 | 12 |

Najpierw liczymy margines A: 4+3=7. Margines B: 4+2=6. Wspólna część wynosi 4. Przynajmniej jeden znak ma 7+6−4=9 kart, a bez znaków pozostają 3. Jeżeli pytanie dotyczy wyłącznie A, odpowiedź wynosi 3, nie 7. Natomiast udział A wśród kart oznaczonych B to 4/6, a udział A w całym zbiorze 7/12. Te proporcje nie są jednakowe. Iloczyn marginalnych udziałów daje 7/12 × 6/12 = 7/24, co odpowiada 3,5 karty w hipotetycznym rozkładzie liczebności. Nie zaokrąglamy tego wyniku do 4 w celu uznania niezależności. Znamy faktyczną liczbę 4 kart; iloczyn jest innym wynikiem z dodatkową modelową przesłanką.

Jeżeli nie znamy liczby kart oznaczonych wspólnie, przy N=12, A=7 i B=6 możliwa część wspólna wynosi od 1 do 6 kart. Przykład W ma wartość 4 mieszczącą się w tym zakresie. W miarę zwiększania wspólnej części liczba kart z przynajmniej jednym znakiem się zmniejsza, mimo stałych marginesów.

```mermaid
flowchart TD
 N["🗂️ 12 kart"] --> A["7 z A"]
 N --> B["6 z B"]
 A --> I["4 wspólne"]
 B --> I
 I --> U["7 + 6 - 4 = 9 z co najmniej jednym"]
 N --> R["3 bez znaków"]
```

**Tekstowy odpowiednik:** siedem kart ma A, sześć B, cztery oba znaki; dziewięć ma przynajmniej jeden, trzy nie mają żadnego. Dwie wartości 7 i 6 nie opisują samodzielnie nakładania. Wniosek dotyczy kart.

![Mapa fikcyjnych tablic: same marginesy, różne wspólne części, odrębne grupy i brak wpisów](../../materialy/1_7_dwa_oznaczenia_i_nakladanie.svg)

## 4. Zadania oceniane

### A. Pełny spis kart: marginesy i część wspólna (6 pkt)

Partia A zawiera 20 kart o unikalnych numerach 01–20. Oznaczenie A mają karty 01–12. Oznaczenie B mają karty 09–18. Zakładamy kompletny spis obu oznaczeń.

1. Wypisz numery kart mających jednocześnie A i B oraz ich liczbę.
2. Ustal liczebności kart tylko z A, tylko z B i bez znaków. Sprawdź, czy trzy liczby z częścią wspólną sumują się do całej partii.
3. Zbuduj tabelę 2×2 z marginesami dla oznaczeń A i B.
4. Oblicz liczbę oraz udział kart z co najmniej jednym znakiem i z dokładnie jednym znakiem. Zapisz oba wyniki odrębnie.
5. Oblicz udział A wśród kart B, a następnie udział A w całej partii. Oceń zgodność tych dwóch proporcji w tej konkretnej tabeli.
6. Zapisz krótką informację dla archiwum: czym różni się zdanie „12 z A i 10 z B” od zdania „18 co najmniej z jednym znakiem”. Nie przypisuj wynikom znaczenia ochronnego ani klinicznego.

### B. Te same marginesy, inne nakładanie (6 pkt)

Trzy wymyślone zestawy po 20 różnych kart każdy mają A=12 i B=10. W partii B1 oboma znakami oznaczono 2 karty, w B2 sześć, w B3 dziesięć. Nie są to powtórzenia tej samej partii ani obserwacje osób.

1. Zrekonstruuj tabelę 2×2 dla każdej z trzech partii.
2. Dla każdej oblicz liczbę kart z przynajmniej jednym znakiem oraz liczbę bez znaków.
3. Dla każdej oblicz proporcję wspólną i porównaj ją z iloczynem marginalnych proporcji. Wskaż, która z tabel spełnia arytmetyczny warunek niezależności w tym rozkładzie.
4. Wyznacz dolną i górną granicę liczebności wspólnej przy samym N=20, A=12, B=10. Wyjaśnij, czemu założenie o całkowitej rozłączności jest niemożliwe.
5. Nie znając rzeczywistego nakładania w czwartej takiej partii B4, podaj przedział liczby kart bez żadnego znaku. Dlaczego odpowiedź przedziałowa jest uczciwsza od jednej liczby?
6. Wyjaśnij, dlaczego stwierdzenie „dwa niezależne wydruki” nie powinno być tłumaczone jako „niezależne zdarzenia A i B”. Napisz, jaka dodatkowa informacja pozwala ocenić relację arytmetyczną.

### C. Dwie partie, wspólny kontekst (6 pkt)

Dwie partie C1 oraz C2 liczą po 25 kart. C1: 16 ma oba znaki, 4 tylko A, 4 tylko B, 1 żadnego. C2: 1 ma oba, 4 tylko A, 4 tylko B, 16 żadnego. Zestawy są rozłączne jako obiekty archiwum, nie oznacza to rozłączności zdarzeń w ich obrębie.

1. Oblicz w C1 i C2 osobno proporcje A, B i części wspólnej.
2. Dla każdej partii porównaj proporcję wspólną z iloczynem marginalnych proporcji. Podaj wynik jako ułamek i liczbę dziesiętną.
3. Połącz obie partie, dodając odpowiednie komórki tabeli. Oblicz nowe proporcje marginalne i wspólną proporcję.
4. Porównaj globalną proporcję wspólną z globalnym iloczynem. Dlaczego różnią się, chociaż w każdej partii osobno warunek arytmetyczny był spełniony?
5. Oblicz po połączeniu udział A wśród kart z B oraz udział A wśród wszystkich kart. Zaznacz różne mianowniki.
6. Zapisz komentarz do anonimowego raportu: „lokalnie..., po połączeniu..., informacja o tym, co spowodowało różnicę...”. Nie wnioskuj o faktycznych źródłach ani skuteczności jakichkolwiek organizacyjnych lub medycznych działań.

### D. Nieznana komórka, kopia i selekcja (6 pkt)

Fikcyjna partia D liczy 16 unikalnych kart. Wśród 12 z kompletnym zapisem jest: 3 z oboma znakami, 4 tylko A, 2 tylko B, 3 żadnego. W czterech pozostałych D13,D14,D15,D16 znany jest zapis A w D13 i D14, a w D15,D16 znany jest brak A. Zapis B dla tych czterech nie jest dostępny. Dodatkowo wydruk X zawiera ponownie D13 i D14 z tymi samymi oznaczeniami A i nadal bez zapisu B.

1. Policz unikalne karty oraz liczbę kart z niekompletnym zapisem. Wyjaśnij, dlaczego wydruk X nie zwiększa liczby kart z nieznanym B.
2. Oblicz całkowitą liczebność A w partii D, mimo niekompletnego zapisu B. Określ przedział możliwej liczebności B.
3. Ustal dolną i górną granicę liczby kart z oboma znakami. Wyjaśnij, które pozycje nieznanego B mogą zwiększyć część wspólną.
4. Ustal przedział liczby kart z przynajmniej jednym znakiem oraz kart bez znaków. Przedstaw jedną konfigurację czterech brakujących pól dającą każdą skrajną wartość liczby kart bez znaków.
5. Oblicz proporcję obu znaków wśród 12 kompletnych zapisów. Czy można traktować ten wynik jako dokładny udział w całej partii D? Podaj możliwy zakres udziału w 16 kartach.
6. Zapisz dwuzdaniowy raport opisujący jawnie, które wartości są znane, a które pozostają w przedziale z powodu braku B. Oddziel brak zapisu od faktycznego braku oznaczenia.

## 5. Materiały uzupełniające

[Interaktywna mapa H5P](../../h5p/1_7_dwa_oznaczenia_i_nakladanie.h5p): cztery hotspoty, cztery plansze, oryginalny GIF czterech klatek 1,8 s każda bez zapętlenia, trzy pytania i feedback. Zawsze dostępny jest odpowiednik tekstowy. Jest to zweryfikowany statycznie pakiet, nie test renderu konkretnego Moodle. [Bank 12 pytań GIFT](../../question-bank/1_7.gift) stanowi odrębne powtórzenie.

### Źródła

[OpenStax Statistics, 3.2 Independent and Mutually Exclusive Events](https://openstax.org/books/statistics/pages/3-2-independent-and-mutually-exclusive-events), [3.3 Two Basic Rules of Probability](https://openstax.org/books/statistics/pages/3-3-two-basic-rules-of-probability) — podstawy rachunku zdarzeń i reguły dodawania oraz mnożenia. Źródła merytoryczne dla matematyki, nie procedury medyczne.

Publiczne multimedia pomocnicze:
- [Probabilidad compuesta de eventos independientes](https://www.youtube.com/watch?v=jn-qNXytMd0), KhanAcademyEspañol, ES, 27.10.2013.
- [Compound probability of independent events](https://www.youtube.com/watch?v=xSc4oLA9e8o), Khan Academy, EN, 09.08.2011.
- [#11 Independence Conditional Independence Chain Rule Of Probability](https://www.youtube.com/watch?v=XtniA_N63z4), NPTEL-NOC IITM, Indie, EN, 06.05.2019.

Publiczne metadane sprawdzono 27.12.2026, bez pełnego odtworzenia wideo ani weryfikacji napisów. Nie potwierdzono licencji reprodukcyjnych; wykorzystujemy wyłącznie odsyłacze, nie pobieramy nagrań, muzyki ani grafik. Diagram i zadania są autorskie.

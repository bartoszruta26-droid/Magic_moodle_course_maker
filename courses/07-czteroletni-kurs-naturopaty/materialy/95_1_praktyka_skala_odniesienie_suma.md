# 95.1. 🔊 Pracownia formująca: skala liniowa, poziom logarytmiczny i punkt odniesienia

**Powiązanie programowe:** semestr VIII, temat 95.1 „Podstawy audiologii, protetyki słuchu i medycyny narządów zmysłów”. Kompetencja: rozumienie języka fizyki, odczyt symboli jednostek i porównywanie liczb na papierowych modelach. Materiał niezależny, nieoceniany, bez progu zaliczenia. Nie jest badaniem słuchu, instrukcją użytkowania urządzeń, oceną ekspozycji, interpretacją wyników ludzi ani wskazaniem terapeutycznym. Wszystkie dane to fikcyjne jednostki żetonowe; żaden model nie reprezentuje rzeczywistego dźwięku, poziomów słyszenia ani parametrów aparatów. Nie odtwarzaj dźwięków, muzyki ani nagrań w trakcie ćwiczeń.

**Czas:** 155 minut, w tym 115 minut samodzielnych zadań. Potrzebujesz kartki, ołówka i opcjonalnie kalkulatora do logarytmów dziesiętnych. Odpowiedzi i rubryka: [klucz](95_1_praktyka_skala_odniesienie_suma_klucz.md). Samosprawdzenie: [12 pytań](95_1_praktyka_skala_odniesienie_suma.gift).

## 🎯 Dlaczego poziom nie jest ilością?

Akustyka korzysta z wielu opisów: wielkości energopodobnych, natężenia, mocy, ciśnienia, częstotliwości, a także opisów percepcji. Są to różne pojęcia. Sam zapis liczby nie identyfikuje, co opisano. Literatura fizyczna przedstawia logarytmiczne poziomy ilorazowe; NIST podkreśla potrzebę wskazania natury wielkości i odniesienia. W naszej pracowni uczymy się tylko struktury matematycznej takich poziomów. Nie używamy odniesień fizycznych do słuchu ani rzeczywistych jednostek dźwięku.

Wprowadzamy umowną dodatnią ilość X (liczba żetonów) i dodatnie odniesienie X0. Definiujemy papierową etykietę L(X; X0)=10·log10(X/X0). Liczby L nazywamy punktami L, nie dB wyników pomiaru. Jeśli X=X0, L wynosi zero; nie oznacza to braku żetonów. Przy X mniejszym od odniesienia L może być ujemne, choć ilość X pozostaje dodatnia. Zerowa ilość X nie ma skończonego poziomu w tym modelu, ponieważ logarytm zera nie jest zdefiniowany w liczbach rzeczywistych.

Gdy znamy L i X0, możemy odzyskać X z równania X=X0·10^(L/10). Poziom logarytmiczny zachowuje kolejność dodatnich ilości przy wspólnym odniesieniu, natomiast nie zachowuje różnic arytmetycznych. Dwa dodatki tej samej wielkości do X nie muszą zmieniać L o tyle samo. Taki sam przyrost L we wspólnym modelu odpowiada takiemu samemu ilorazowi ilości. Bez podanego odniesienia absolutna ilość pozostaje nieokreślona.

| Iloraz X/X0 | przybliżony L | uzasadnienie |
|---|---:|---|
| 0,1 | -10 | dziesięć razy mniej od odniesienia |
| 0,5 | -3,01 | połowa odniesienia |
| 1 | 0 | równość z odniesieniem |
| 2 | 3,01 | dwa razy więcej |
| 4 | 6,02 | cztery razy więcej |
| 10 | 10 | dziesięć razy więcej |
| 100 | 20 | sto razy więcej |

W fizyce poziomy różnych rodzajów wielkości nie zawsze mają ten sam wzór liczbowy: przy wielkości pola, której kwadrat jest proporcjonalny do analizowanej wielkości energopodobnej, stosunek kwadratów prowadzi algebraicznie do współczynnika 20 przy logarytmie stosunku wielkości pola. Jest to relacja matematyczna pod określonym założeniem, nie upoważnia do zamiany każdej wielkości na dowolną inną. Przykład niżej używa wyłącznie X, X0 i umownej długości boku.

### 🧮 Rozwiązany przykład

Katalog żetonów ma dwa zamknięte, rozłączne pojemniki A i B, odpowiednio po 10 i 20 umownych żetonów; wspólne odniesienie X0=10. Karta A ma L=0, karta B L≈3,01. Gdy pojemniki rozliczamy razem, rzeczywista suma żetonów w modelu wynosi 30, a etykieta sumy L=10·log10(3)≈4,77. Dodanie etykiet 0+3,01 daje 3,01, czyli inną wartość. Ten wynik odpowiada logarytmowi iloczynu ilorazów, a nie logarytmowi sumy ilości. Nie jest to fizyczna reguła łączenia rzeczywistych fal, których relacja może zależeć od innych zmiennych; liczymy jedynie rozłączne żetony z zadanym prawem sumowania.

W innym katalogu odniesienie X0=20; pojemnik B ma teraz L=0, choć posiada te same 20 żetonów. Pojemnik A ma L≈−3,01. Różnica L(B)−L(A) pozostaje ≈3,01, gdyż obie karty obliczono ze wspólnym odniesieniem. Jeśli A odczytamy z pierwszej wersji, a B z drugiej, otrzymamy dwa zera; błędem byłoby przypisanie obu identycznej ilości. Zanim porównasz, odtwórz wersje i odniesienia.

![Cztery warstwy: ilość, odniesienie, poziom, suma](../assets/95_1_praktyka_skala_odniesienie_suma.svg)

Autorska infografika; bez zdjęć, audio i materiałów chronionych. Wariant interaktywny [H5P: cztery warstwy skali](../h5p/95_1_praktyka_cztery_warstwy_skali.h5p), statycznie zweryfikowany plik treści, bez importu do Moodle.

```mermaid
flowchart TD
 A[Odczytaj X i odniesienie X0] --> B[Oblicz dodatni iloraz]
 B --> C[Zastosuj logarytm do ilorazu]
 C --> D[Zapisz poziom wraz z odniesieniem]
 D --> E{Czy potrzebna suma ilości?}
 E -->|Tak| F[Odtwórz ilości i zsumuj rozłączne składniki]
 F --> G[Przelicz sumę na wspólny poziom]
 E -->|Nie| H[Porównaj przy wspólnej skali]
```

Alternatywa: najpierw ustalamy obie wielkości, dzielimy, następnie przeliczamy wynik na poziom. Dla sumy wracamy do ilości i obliczamy wspólny poziom; przy porównaniu zachowujemy wspólne odniesienie.

## 📝 Pracownia 1. Ta sama zmiana ilości, różne zmiany poziomu (20 min)

Odniesienie katalogu R1 wynosi 10 żetonów. Przepisz poniższą tabelę i oblicz wartości L z około dwoma miejscami po przecinku.

| karta | X |
|---|---:|
| A | 5 |
| B | 10 |
| C | 20 |
| D | 40 |
| E | 100 |
| F | 110 |
| G | 0 |

A. Wyjaśnij różnicę między A, B i G: jedna ilość jest mniejsza od odniesienia, jedna równa, jedna zerowa. Dlaczego żadna z dwóch pierwszych nie powinna zostać oznaczona jako brak danych? Na G nie wpisuj zera poziomu: uzasadnij, dlaczego występuje brak skończonej wartości matematycznej.

B. Porównaj zmianę B→C z E→F. Obie dodają 10 żetonów. Oblicz oba ilorazy i obie różnice L. Wskaż, która zmiana jest większa względnie, a która bezwzględnie. Następnie porównaj B→C i C→D: choć drugi przyrost ilości jest dwa razy większy, co dzieje się z przyrostem L?

C. Ułóż zdanie, które poprawnie wyjaśnia skalę osobie bez znajomości logarytmów. Nie używaj pojęcia „głośniej” ani nie wyciągaj wniosków o percepcji. Użyj wyłącznie opisu relacji żetonów, odniesienia oraz wzrostu względnego. Po wykonaniu zera, wielkości ujemnej i dodatniego przyrostu spróbuj przedstawić porównanie w tabeli lub za pomocą prostego słupka.

## 📝 Pracownia 2. Zmiana odniesienia przy niezmienionej ilości (25 min)

Archiwum zawiera trzy zestawy kart katalogu. R1 ma X0=10, R2 ma X0=20, R3 ma X0=5. Wszystkie przedstawiają te same trzy pojemniki P, Q, R o ilościach 10,20,40. Na wydruku zabrakło kilku etykiet.

| pojemnik | R1 | R2 | R3 |
|---|---:|---:|---:|
| P | 0 | ? | ? |
| Q | ? | 0 | ? |
| R | ? | ? | 9,03 |

1. Uzupełnij tabelę, korzystając z ilorazu, a następnie z definicji L. Nie myl oznaczenia katalogu R3 z identyfikatorem pojemnika R.
2. Zapisz sposób przejścia od etykiety L w R1 do R2 bez ponownego odczytywania ilości. Wyprowadź stałą zmianę dla wszystkich pojemników, pokaż znak tej zmiany i sprawdź na Q. Tak samo wyznacz przejście od R1 do R3.
3. Porównaj P/R1 i Q/R2. Wyjaśnij, dlaczego identyczna etykieta L nie oznacza identycznej ilości. Porównaj R/R1 oraz Q/R3. Czy identyczne etykiety mogą wynikać z różnych ilości i odniesień także wtedy, gdy ich wartość nie jest zerem?
4. Otrzymujesz pojedynczą papierową etykietę Z z L=3,01, ale brak informacji, z którego katalogu pochodzi. Podaj możliwe ilości przy dokładnym założeniu, że wartość przedstawia zaokrąglony iloraz dwa i istnieją tylko trzy katalogi. Nazwij to wynikiem warunkowym, nie pomiarem. Co zmieniłoby się, gdyby istniał czwarty nieznany katalog?
5. Zaprojektuj cztery rubryki etykiety: wielkość, ilość lub iloraz, odniesienie i wersja. Pokaż, której rubryki brakuje na Z. Określ, czego nie uda się odzyskać z samej liczby.

## 📝 Pracownia 3. Suma a iloczyn (25 min)

Każda karta przedstawia rozłączny woreczek żetonów w przyjętym modelu sumowania, wspólne X0=10.

| zestaw | woreczek A | woreczek B | woreczek C |
|---|---:|---:|---:|
| J | 10 | 10 | 0 |
| K | 20 | 20 | 0 |
| M | 10 | 20 | 40 |
| N | 40 | 40 | 40 |

A. Oblicz sumę żetonów każdego zestawu i poziom sumy. Woreczek z zerową ilością wnosi zero żetonów, ale jego indywidualny poziom nie jest skończony. Dlaczego jest to różne od woreczka z L=0? Zaznacz różnicę graficznie za pomocą pustego woreczka i woreczka z dziesięcioma żetonami.

B. Dla J i K porównaj L jednego woreczka z L dwu łącznie. Zlokalizuj powtarzającą się różnicę. Powiedz, jak zmienia się suma liniowa, a jak etykieta logarytmiczna, gdy wszystkie ilości w zestawie pomnożysz przez dwa.

C. Dla M rozwiąż trzy działania: dodaj L(A)+L(B)+L(C); oblicz L sumy liniowej; odtwórz iloraz odpowiadający sumie indywidualnych poziomów. Które działanie wiąże się z iloczynem ilorazów, a które z sumą? Wyjaśnij, dlaczego otrzymanie podobnego wyniku po zaokrągleniu byłoby przypadkowe, a nie dowodem poprawnej metody.

D. Porównaj dwa różne zestawy dodatnich ilości, których suma wynosi 60. Zapisz ich indywidualne etykiety i wspólną etykietę sumy. Zaznacz, że wspólny wynik nie pozwala odzyskać każdego składnika. Podaj trzy różne rozkłady tej ilości na dwa woreczki. To ważne rozróżnienie między informacją o łącznym zasobie a informacją o jego strukturze.

E. Zapisz w notatce do kolegi założenie o rozłączności i sumowaniu woreczków. Jeśli nie wiemy, czy dwie karty opisują te same żetony, co należy dopisać do wyniku? Bez powtarzania audytów źródeł skup się na jedynej istotnej kwestii: kiedy wolno przyjąć model sumy.

## 📝 Pracownia 4. Bok kwadratu i pole (25 min)

W modelu rysunkowym bok kwadratu wynosi a, jego pole X=a². Odniesienie dla boku wynosi a0=2, dla pola X0=a0²=4. Nie istnieje tu żaden układ akustyczny ani rzeczywista aparatura; jest wyłącznie geometryczna analogia kwadratowej zależności.

| kwadrat | a | X |
|---|---:|---:|
| S | 1 | ? |
| T | 2 | ? |
| U | 4 | ? |
| W | 6 | ? |

A. Uzupełnij X geometrycznie. Oblicz dla każdego kwadratu poziom L=10·log10(X/X0) i alternatywny zapis B=20·log10(a/a0). Porównaj oba poziomy. Dlaczego są równe przy zadanej zależności kwadratowej?
B. Uczeń zastosował 10·log10(a/a0), ponieważ pamiętał współczynnik 10 z poprzednich zadań. Oblicz jego wynik dla U. Pokaż, w którym miejscu zgubiono kwadrat zależności i jak można wykryć błąd bez zapamiętywania wzorów.
C. Przyjmij teraz inną zabawkową relację X=3a², X0=3a0². Oblicz iloraz dla U; co stało się z czynnikiem trzy? Następnie rozważ X=a² i X0=10. Czy wcześniejsza równość formuł nadal zachodzi przy niezależnym X0? Wyjaśnij warunek zgodności odniesień.
D. Pokaż, jak przy dwukrotnym zwiększeniu a zmieniło się X i L. Następnie przy dwukrotnym zwiększeniu X oblicz zmianę a w tym modelu. Uzasadnij, że „podwojenie” nie ma identycznego znaczenia na obu osiach.

## 📝 Pracownia 5. Od etykiety do ilości i uczciwe objaśnienie (20 min)

Pojemniki w archiwum mają zapisy L=0, L=10, L=20 przy jednym X0=5. Inna karta ma L=10 przy X0=20. Odtwórz ich ilości, a następnie przygotuj trzy opisy: wzrost bezwzględny, iloraz i zmianę poziomu dla pierwszych dwóch przejść. Zapisz, dlaczego porównanie L=10 z dwóch katalogów wymaga uwzględnienia X0. Jeżeli etykieta została zaokrąglona do całkowitej liczby, to dla L wyświetlonego jako 10 przyjmij umowną regułę zaokrąglania: 9,5 ≤ prawdziwy L < 10,5. Wyprowadź zakres X/X0 i przy X0=5 podaj przedział przybliżony. Nie traktuj go jako niepewności urządzenia ani fizycznego pomiaru. Jest to czysto arytmetyczna utrata precyzji po zapisie liczby.

Na końcu opracuj czterozdaniową notatkę edukacyjną: co opisuje ilość, co poziom, czym jest odniesienie i czemu nie zliczamy poziomów jako ilości. Uwzględnij poziom zerowy przy dodatniej ilości i odróżnienie fizycznej wielkości od percepcji. Jeżeli rozmówca chce użyć przeliczników jako porady dotyczącej słuchu, wskaż, że model nie zawiera danych, norm ani efektów klinicznych; odpowiedź nie stanowi podstawy decyzji o zdrowiu. Wszystkie zadania pozostają papierowe.

## 📚 Źródła i materiały multimedialne

- NIST, [SP 330 §4](https://www.nist.gov/pml/special-publication-330/sp-330-section-4), EN, 2019, urzędowy opis jednostek ilorazowych i odniesień; źródło formalnego nazewnictwa.
- OpenStax, [17.3 Natężenie dźwięku](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-1/pages/17-3-natezenie-dzwieku), PL, ok. 2022, otwarty podręcznik akademicki: stosunek i logarytm; wykorzystano tylko pojęcia matematyczne, żadnych progów czy przykładów klinicznych.
- NPTEL, Indian Institute of Science Bengaluru, [Lec 49 Measures of sound](https://www.youtube.com/watch?v=z4rwvnUpMQE), Indie, 2.09.2024, EN według tytułu/opisu, film: rozróżnienie terminów.
- Khan Academy / David SantoPietro, [Decibel Scale](https://www.youtube.com/watch?v=_p-WyPg1sbU), USA, 1.07.2014, EN według metadanych: wykład o logarytmicznej reprezentacji.
- Khan Academy, [Escala de decibeles](https://es.khanacademy.org/science/physics/mechanical-waves-and-sound/sound-topic/v/decibel-scale), ES, data nieustalona, film: terminologia po hiszpańsku.
- Česká televize, [Mrtvá komora](https://edu.ceskatelevize.cz/video/9824-mrtva-komora), CZ, data nieustalona, reportaż edukacyjny o kontekście wielkości fizycznych (bez wykonywania prezentowanych doświadczeń).

Metadane sprawdzone 26.12.2026. Nagrania nie zostały odtworzone, są wyłącznie odsyłaczami, licencje wykorzystania i dostęp regionalny niepotwierdzone. Nie przytaczamy wartości dotyczących słyszenia, ekspozycji ani przykładów klinicznych z materiałów zewnętrznych. Wszystkie ćwiczenia i ilustracje są autorskie; bez audio, muzyki, kopii cudzych nagrań. 

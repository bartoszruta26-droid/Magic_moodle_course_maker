# 5.5 — Praktyka formująca: kierunki i normalna na papierowej planszy

**Cel:** rozróżnić kierunek pojedynczego znaku, lokalną oś symetrii i zbiór znaków opisujących różne części planszy. Materiał niezależny do [tematu 5.5](../5_5_ultrasonografia_pluc_i_oplucnej.md), bez oceny i bez zaleceń klinicznych. Wszystkie dane są wymyślonymi oznaczeniami papierowymi. Nie jest to instrukcja badania, ćwiczenie z urządzeniem ani odtworzenie warunków rzeczywistego odbicia w tkankach. Nie stosujemy rzeczywistych materiałów, parametrów aparatury, ekspozycji, pomiarów ani osób.

## 🎯 Co właściwie rozróżniamy

Linia na papierze ma orientację, ale sama w sobie nie ma wybranego zwrotu. Strzałka ma natomiast wskazany początek i koniec. Jeśli wybieramy punkt na linii i kreślimy prostopadłą przez ten punkt, otrzymujemy normalną do tej linii. Normalna jest osią odniesienia, nie dodatkową odnotowaną strzałką. Celem jest odróżnienie opisu względem tej osi od opisu względem krawędzi kartki.

Źródła fizyki geometrycznej przedstawiają prawo odbicia jako relację symetrii kierunków względem normalnej. Odbicie zwierciadlane i rozproszone różnią się uporządkowaniem kierunków; na nierównym modelu lokalne osie mogą być różne. W naszej pracy nie przenosimy tej zależności na żaden konkretny układ medyczny. Budujemy wyłącznie skończony model graficzny, oparty na cyfrach oznaczających miejsca na narysowanej tarczy. Tarcza dzieli pełny obrót na osiem równych sektorów, numerowanych od 0 do 7 zgodnie z ruchem wskazówek zegara. Zero umieszczono u góry. Dwie wartości różniące się o 8 wskazują ten sam sektor. Wartości polecenia są jedynie kodami, nie jednostkami fizycznymi. Nie ma związku z wartościami pomiarowymi.

Niech I oznacza promień papierowy od centralnego punktu ku miejscu podpisanemu „wejście”. To kierunek wskazywany od środka, a nie zwrot ruchu do środka. Niech R oznacza promień skierowany od środka ku miejscu podpisanemu „wyjście”. Oznaczenia I i R są symetrycznie zdefiniowane właśnie dlatego, że oba liczymy od środka. Gdy ktoś narysuje strzałkę wejściową zwróconą do środka, jej grot będzie przeciwny do promienia I, czyli wskazuje kod I+4 modulo 8. Jeśli pomyli się te dwa sposoby opisu, działa się na innym obiekcie niż zadeklarowany.

Normalna N jest kodem jednej z dwu przeciwnych półosi. Druga ma kod N+4. Zapis osi przyjmujemy bez zwrotu, więc normalna opisana kodem 1 lub 5 przedstawia tę samą prostą. Symetryczny partner I ma kod R dany równaniem

**R ≡ 2N − I (mod 8).**

Działanie w nawiasie oznacza redukcję wyniku do zakresu 0…7 przez dodawanie albo odejmowanie wielokrotności ośmiu. Reguła nie podaje, którędy coś realnie biegnie, ani czy rzeczywiste zjawisko zaszło. To algebraiczny przepis na symetrię dwóch umownych promieni narysowanych na tarczy. Nawet przy znajomości obu promieni mogą istnieć dwa rozwiązania dla N różniące się o cztery; są jednak tą samą osią. Jeżeli I+R jest nieparzyste, żaden z ośmiu kodów N nie spełnia równania; oś symetrii wypada pomiędzy dostępnymi kodami. Nie oznacza to braku symetrii w geometrii ciągłej, jedynie niewystarczającą rozdzielczość przyjętego alfabetu.

Zbiór wyjść może mieć kilka elementów z powodów różnych od samej osi. Jeden formularz może podawać I dla wszystkich części ilustracji, lecz dla każdej części osobne N. Innym razem różne I mogą towarzyszyć jednej osi. Dla tej samej wartości I rozkład wielu lokalnych osi zmienia rozkład R. Jeśli jednak agregat pomija przypisanie wyjścia do części, badamy tylko zbiór, a nie komplet lokalnych zależności. Rozproszenie geometryczne w naszym schemacie oznacza wielość różnych kierunków, nie wartość energii. W szczególności liczba znaków połączonych z jednym kodem R nie mówi o sile ani znaczeniu jakiegokolwiek rzeczywistego sygnału.

## 🧩 Przykład rozwiązany W: karta z dwiema osiami

Przygotowano trzy prostokąty A, B i C na papierze. Każdy nosi osobny kod ilustracji. Dla wszystkich wskazano I=1. A ma N=0, B ma N=1, C ma N=2. Stosujemy zadeklarowany przepis. W A otrzymujemy minus jeden, czyli R=7. W B otrzymujemy R=1. W C otrzymujemy R=3. Nie jest poprawne nazwanie trzech wyjść trzema kolejnymi obrazami tej samej części; legenda mówi, że są to trzy niezależne części planszy. Kolejność zapisu liter nie jest historią zmian. Jeżeli kartę C przedrukowano, zestaw obserwowanych kodów pozostaje 7,1,3; spis papierów rośnie o jeden, ale model nadal ma trzy części.

Wersja W2 udostępnia tylko I=1 oraz uporządkowany katalog wyjść 1,3,7 bez podpisów A, B, C. Wiemy, że każdy z tych kodów można uzyskać przez jedną z osi, ale nie wiemy, któremu prostokątowi przypisać który kod. Nawet przy założeniu dokładnie jednej wartości na każdą część występuje sześć permutacji przypisań. Rekonstrukcja jednej z nich bez dodatkowej legendy byłaby dopisaniem informacji, nie wynikiem reguły. Można za to obliczyć zbiór dopuszczalnych osi bez wskazywania ich pozycji: dla R=1 mamy N=1 lub 5, dla R=3 N=2 lub 6, dla R=7 N=0 lub 4. W każdej parze jest jedna prosta bez zwrotu.

Na tym przykładzie pokaż różnicę między zmianą osi i obrotem całej kartki: jeśli wszystkie kody zwiększamy o jeden w nowym układzie opisu, to I'=2, N'=1,2,3 i R'=0,2,4. Relacja symetrii nie zmieniła się. To nie jest obrót wyłącznie osi N przy niezmienionym I; wtedy R zwiększyłoby się o dwa. Uczymy się oddzielać zmianę reprezentacji od zmiany wewnętrznej reguły.

![Cztery karty: A wspólna oś, B inna oś, C katalog lokalnych osi, D brak przypisania](5_5_praktyka_kierunki_i_normalna.svg)

**Alternatywa tekstowa ilustracji:** A pokazuje na tarczy I=1, N=0, R=7. B zachowuje I=1 i zmienia N na 1, więc R=1. C zestawia trzy osie 0,1,2 i wyjścia 7,1,3. D usuwa litery części i zachowuje tylko listę wyjść: nie wystarcza ona do wskazania normalnej określonej części.

```mermaid
flowchart TD
    A["🧭 Ustal sposób zapisu I i N"] --> B["Zastosuj symetrię 2N minus I modulo osiem"]
    B --> C["Oblicz R dla jednej części"]
    C --> D["Porównaj z katalogiem wielu części"]
    D --> E{"Zachowano przypisanie?"}
    E -->|Tak| F["Wyjaśnij różne lokalne osie"]
    E -->|Nie| G["Zapisz zbiór możliwości bez przypisywania części"]
```

Alternatywa diagramu: odczytujemy legendę wejścia i normalnej, wyznaczamy partnera symetrii w jednej części, porównujemy lokalne wyniki z katalogiem; przy braku przypisania ograniczamy odpowiedź do możliwych wartości.

## ✍️ Cztery stacje papierowe

Na każdej stacji przygotuj dwa artefakty: tabelę obliczeń oraz krótką notatkę określającą, co można i czego nie można wywnioskować. Odpowiedź uzasadnij zarówno regułą, jak i konkretnym przypadkiem. Zapis „nie wiem” jest wystarczający tylko po wskazaniu brakującej informacji i przynajmniej dwóch dopuszczalnych modeli, o ile takie modele istnieją. Wszystkie pozycje są niezależnymi łamigłówkami. Nie stosuj żadnych narzędzi innych niż kartka i ołówek.

### Stacja A — geometria pojedynczego znaku

| Karta | I | N | R do uzupełnienia |
|---|---:|---:|---|
| A1 | 2 | 0 | ? |
| A2 | 2 | 1 | ? |
| A3 | 2 | 5 | ? |
| A4 | 7 | 3 | ? |
| A5 | 7 | 7 | ? |

A.1. Wyznacz R w każdym wierszu, zapisując wynik surowy i wynik po sprowadzeniu do kodu. Wskaż parę przedstawiającą tę samą oś, a nie jedynie dwie osie o zbliżonym kierunku. Wytłumacz, czy dwa różne kody N zawsze zmieniają wyjście.

A.2. Narysuj tarczę dla A1 i A2. Dla obu połóż kreskę łączącą przeciwne znaczniki normalnej oraz dwie półproste od środka. Użyj różnych wzorów linii i etykiet, by rysunek pozostawał czytelny bez koloru. Opisz słowami, dlaczego przesunięcie kodu normalnej o jeden przy tym samym I zmienia kod partnera o dwa.

A.3. Kopista A1 oznaczył grot wejściowej strzałki skierowanej do środka cyfrą 6. Czy to to samo co I=6? Porównaj wynik omyłkowego podstawienia 6 z poprawnym wynikiem. Nie przypisuj błędu normalnej, jeśli pomylona została definicja wejścia.

A.4. Na karcie A4 wszystkie cyfry w nowym słowniku zwiększono o 2, redukując modulo osiem. Wyznacz nową trójkę I,N,R. Następnie dla oryginalnego I zwiększ wyłącznie N o 2. Porównaj otrzymane R i nazwij oba działania.

A.5. Z kart A2 i A3 wykonano dwie identyczne ilustracje różniące się podpisem półosi normalnej. Jaką informację można scalić bez utraty zależności, a jaką należy zachować, jeśli archiwista analizuje wybrany zwrot półosi w podpisie?

A.6. Sformułuj krótką zasadę kontroli zgodności dowolnego wiersza. Nie używaj oceny na podstawie wyglądu; wskaż arytmetyczny warunek i sposób obsługi kodu brakującego.

### Stacja B — od pary do osi

| Karta | I | R | N |
|---|---:|---:|---|
| B1 | 0 | 4 | ? |
| B2 | 3 | 1 | ? |
| B3 | 3 | 2 | ? |
| B4 | 7 | 7 | ? |
| B5 | ? | 5 | 3 |

B.1. Znajdź wszystkie możliwe kody N dla B1, B2, B4 w alfabecie ośmiu sektorów. Podaj także liczbę różnych osi bez zwrotu. Nie wybieraj automatycznie mniejszego kąta jako jedynego dopuszczalnego kodu półosi.

B.2. Sprawdź równanie dla B3. Wyjaśnij, dlaczego nie wolno zaokrąglić N do najbliższego sektora i zachować twierdzenia o dokładnej zgodności reguły. Co można powiedzieć o osi leżącej pomiędzy sektorami w modelu ciągłym?

B.3. Wyznacz jedyne I dla B5. Pokaż, że po wycofaniu założenia N=3 pojawiają się inne możliwości. Podaj drugą parę I,N zgodną z R=5, różną od pierwszej pod względem osi.

B.4. Autor B2 zachował tylko R=1; wiadomo również, że I jest nieparzyste, ale nie dokładnie które. Wylicz dopuszczalne kombinacje I i osi N. Jeśli dwie kombinacje używają tej samej osi, zaznacz to jawnie.

B.5. Dla I=2 i R=2 porównaj osie N=2 i N=6 z proponowaną N=4. Wytłumacz pojęcie osi równoległej do promienia oraz brak konieczności trzeciej strzałki na kartce.

B.6. Napisz dwa zdania do katalogu: jedno o pełnej parze wejście–wyjście, a drugie tylko o kodzie wyjścia. Wyjaśnij, dlaczego oba nie uprawniają do tego samego twierdzenia o osi.

### Stacja C — wiele lokalnych osi, wiele wejść

| Część | I w wersji P | N w wersji P | I w wersji Q | N w wersji Q |
|---|---:|---:|---:|---:|
| A | 1 | 0 | 1 | 0 |
| B | 1 | 1 | 7 | 0 |
| C | 1 | 2 | 5 | 0 |
| D | 1 | 2 | 5 | 0 |

C.1. Oblicz komplet wyjść wersji P i Q w kolejności A–D. Porównaj sam katalog kierunków oraz liczebność oznaczeń. Dlaczego identyczny katalog nie rozstrzyga, czy zmienia się wejście, czy lokalna oś?

C.2. W P skreśl wiersz D jako brak kartki. W Q zastąp D dosłowną kopią wiersza C. Porównaj liczbę widocznych wierszy, niepowtarzających się kodów R i odrębnych części o potwierdzonej tożsamości. Nie utożsamiaj kopii z nowym fragmentem planszy.

C.3. Wersja T zawiera cztery części z ustalonym I=1. Podano tylko R w postaci listy 7,1,3,3, bez lokalnych podpisów. Ile różnych przypisań katalogu do A–D jest możliwych? Uzasadnij, w jaki sposób powtarzające się wartości zmieniają liczbę przypisań.

C.4. Zaproponuj dwie wersje T z różnym położeniem normalnej N=2 na planszy, lecz takim samym katalogiem R. Napisz dla obu pełne wiersze A–D. Sprawdź, czy podmiana kolejności podpisów jest równoważna usunięciu jednego wiersza.

C.5. Podpis „rozproszone” dodano wyłącznie na podstawie występowania trzech różnych kodów wyjścia. Wskaż, jakiego dodatkowego warunku potrzeba, by w naszym modelu przypisać tę wielość zmianie lokalnych osi przy wspólnym wejściu. Odróżnij wielość kierunków od ilości energii, której model nie reprezentuje.

C.6. Przygotuj tabelę kontrolną z dwiema kolumnami: informacja zachowana w katalogu i informacja utracona. Uwzględnij obecność powtórzeń, kolejność części, wiązanie z I oraz N i nieobserwowaną część D.

### Stacja D — zakres wnioskowania i korekta legendy

Na jednej planszy znaleziono zapis I=5, N=1, R=7. Na drugiej karcie R opisano jako 3, lecz I zapisano grotem skierowanym do środka z kodem 1. Trzeci arkusz zawiera tylko R=7 i dopisek „ta sama oś co pierwsza”. Czwarty zapis pokazuje I=0, N=0, R=0, ale nie wiadomo, czy to karta źródłowa, czy kopia.

D.1. Oceń zgodność pierwszej karty z regułą. Wyznacz równocześnie proponowaną alternatywną oś, gdy pozostawiamy I=5 i R=7 bez zmiany. Wskaż, co konkretnie należałoby porównać, a nie automatycznie zmienić.

D.2. Dla drugiej karty przelicz kod grotu do właściwego zapisu I. Oblicz wszystkie N, które spełniają regułę przy podanym R. Porównaj z obliczeniem, które przypadkowo potraktowałoby grot jako I.

D.3. Oblicz I na trzeciej karcie przy założeniu, że oś N=1 z pierwszego podpisu jest prawidłowa. Następnie oblicz je przy alternatywnej osi wyznaczonej w D.1. Wyjaśnij, jak rozstrzygnięcie zależy od tego, który zapis pierwszej planszy traktujemy jako definicję osi.

D.4. Dla czwartego arkusza odróżnij poprawność równania od potwierdzenia jego tożsamości. Podaj dwa spójne warianty katalogu, jeden z kopią wcześniejszego arkusza i drugi z osobną częścią. Czy obliczenie R umożliwia ich rozróżnienie?

D.5. Zredaguj korektę: opisz zachowane dane źródłowe, hipotezę o pomylonej osi, alternatywną hipotezę o błędnym wyjściu i brak przesłanki do wyboru. Nie kasuj oryginalnego wpisu. Dołącz wersję słownikową kodów i określ, które hipotezy dotyczą pierwszego wiersza, a które propagują się do trzeciego.

D.6. Postaw własny kontrprzykład dla twierdzenia „takie samo wyjście oznacza tę samą oś”. Wybierz dwie trójki I,N,R z nieparzystym I, identycznym R i dwiema różnymi osiami. Zaproponuj też dwa równoważne opisy jednej osi. Uzasadnij różnicę.

## 📱 Interaktywny odpowiednik

[Pakiet H5P](../h5p/5_5_praktyka_kierunki_i_normalna.h5p) przewiduje odkrywanie czterech punktów na mapie, cztery kolejne plansze z przykładem, oryginalny czteroklatkowy GIF (po 1,8 sekundy, bez pętli) oraz trzy pytania z feedbackiem. Dostępny jest pełny odpowiednik tekstowy powyżej i w osobnym kluczu. Nie trzeba oglądać animacji. Jest to pakiet treści w zweryfikowanym lokalnym formacie, nie potwierdzono renderu w Moodle ani faktycznego zachowania na wszystkich urządzeniach.

## 📚 Źródła i materiały uzupełniające

- OpenStax, [University Physics vol. 3, 1.2 The Law of Reflection](https://openstax.org/books/university-physics-volume-3/pages/1-2-the-law-of-reflection), EN, 2016, podręcznik; podstawowe rozróżnienie odbicia i normalnej, nie medyczny protokół.
- Zintegrowana Platforma Edukacyjna, [Prawo odbicia światła, powstawanie obrazu pozornego i rozproszenie](https://zpe.gov.pl/a/prawo-odbicia-swiatla-powstawanie-obrazu-pozornego-w-zwierciadle-plaskim-rozproszenie-swiatla/D1DVhc9NF), PL, data publikacji niepotwierdzona; materiał dydaktyczny dostępny publicznie.
- Khan Academy / Sal Khan, [Specular and diffuse reflection](https://www.youtube.com/watch?v=sd0BOnN6aNY), 2010-12-08, EN, USA.
- The Physics Classroom, [Specular vs. Diffuse Reflection](https://www.youtube.com/watch?v=OtwdEacLck0), 2021-03-26, EN, USA.
- Pi-stacja / Katalyst Education, [Odbicie i rozproszenie światła #3](https://www.youtube.com/watch?v=0jgAln_jut8), 2021-12-15, PL; opis podaje CC BY-NC-SA 4.0 i ograniczenie wykorzystywania elementów filmu. Wyłącznie odesłanie, bez wykorzystania obrazu, dźwięku lub fragmentów.

Publiczne wyniki i metadane odsyłaczy sprawdzono 27.12.2026; nie potwierdzono odtwarzania, dostępności regionalnej, tłumaczeń ani praw do ponownego użycia. Nie pobrano żadnych multimediów. Ilustracje i animację opracowano samodzielnie.

Przejdź do [klucza](5_5_praktyka_kierunki_i_normalna_klucz.md) i [samosprawdzenia GIFT](5_5_praktyka_kierunki_i_normalna_samosprawdzenie.gift) dopiero po własnej próbie.

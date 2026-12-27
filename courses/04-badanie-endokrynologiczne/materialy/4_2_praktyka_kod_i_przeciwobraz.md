# 4.2 – Praktyka formująca: odczyt kodu, wieloznaczność i dziedzina odwrotności

🎯 **Cel:** rozpoznawać, czy liczbowy opis przypisany do fikcyjnej karty jednoznacznie odtwarza jej wartość wejściową, czy wskazuje kilka możliwych wejść. Ustalać, kiedy różne papierowe reguły mogą prowadzić do tego samego kodu i dlaczego sam kod nie wystarcza do wybrania jednej wartości. Powiązanie z tematem 4.2 wyłącznie na poziomie pojęcia interpretacji liczbowej relacji. To samodzielny materiał formujący, nieoceniany, nie zmienia istniejącej lekcji lub banku.

⚠️ Wszystkie liczby, oznaczenia, wartości i reguły są wymyślonymi elementami gry z papierowymi kartami, nie są wynikami biologicznymi, oznaczeniami substancji, krwi, odczynników, próbek, aparatury lub danych osób. Nie wykonujemy żadnych badań, nie stosujemy modelu do metod laboratoryjnych, nie tworzymy procedur wzorcowania ani progów. Nie wolno używać reguł z tej lekcji do diagnozowania, leczenia, interpretowania faktycznego wyniku medycznego lub podejmowania decyzji klinicznych. Rzeczywiste znaczenie oznaczenia wymaga odrębnej dokumentacji, niepewności i kompetentnej interpretacji.

## 1. Orientacja teoretyczna

W codziennych formularzach liczba może oznaczać wartość, wynik transformacji, kod umownej kategorii albo numer obiektu. Nie są to równoważne role. Wyobraźmy sobie pracownię matematyczną, w której każda karta wejściowa posiada liczbę x, a alfabet kodów wyjściowych został ustalony umownie. Funkcja F przypisuje każdej dopuszczalnej liczbie dokładnie jeden wynik y. Łatwo wyznaczyć wynik, jeżeli znamy wejście i regułę. Zadanie odwrotne polega na zadaniu innego pytania: jakie wejście mogło dać już znane wyjście? 

Funkcja jest różnowartościowa w dziedzinie D, jeśli odmienne wartości wejściowe otrzymują odmienne wyniki. Tylko wtedy jej odwrócenie na obrazie tej dziedziny przypisuje każdemu uzyskiwanemu kodowi jedno wejście. W papierowej tabeli możemy odczytać wszystkie wiersze z określonym kodem. To zbiór przeciwobrazów. Jeśli nie ma wiersza, kod jest poza obrazem tabeli. Jeżeli jest jeden, rozwiązanie jest jednoznaczne w ustalonym modelu. Jeśli są dwa lub więcej, nie można wybrać jednego bez dodatkowej informacji. Niepełna tabela ogranicza powyższy wniosek: jeden wiersz w zachowanym fragmencie nie dowodzi, że nie istnieje inny w brakującej części.

W metrologii słownik JCGM VIM rozróżnia między wskazaniem, relacją wielkości a wynikiem z określoną niepewnością (m.in. hasła 2.39 i 4.31). W tym pakiecie nie opisujemy wykonywania realnych czynności metrologicznych. Uczymy się tylko różnicy logicznej pomiędzy liczbą zapisaną w jednym polu a ustaleniem jej znaczenia w relacji. Matematyczna jednoznaczność fikcyjnego przeciwobrazu nie jest potwierdzeniem jakości, dokładności, niepewności ani klinicznego znaczenia pomiaru. Nie przedstawiamy jako równoważnych dwóch modeli tylko dlatego, że czasem generują ten sam wynik.

Przydatne są trzy odrębne informacje: identyfikator reguły, deklarowana dziedzina oraz kod. Bez pierwszej nie wiemy, jaki sposób przyporządkowania został zastosowany. Bez drugiej możemy użyć reguły w obszarze, do którego model jej nie przypisuje. Bez kodu nie wiadomo, który zbiór wejść rozważyć. Pamiętaj, że dziedzina kolejnej wersji nie usuwa automatycznie wierszy poprawnych w wersji poprzedniej. Kontekst modelu jest częścią znaczenia zapisu.

| Element | Pytanie |
|---|---|
| Dziedzina | Jakie wejścia dopuszcza gra? |
| Reguła | Jaki kod otrzymuje każde dopuszczone wejście? |
| Obraz | Jakie kody mogą się pojawić? |
| Przeciwobraz | Które wejścia dają wskazany kod? |
| Ograniczenie | Co nie wynika z papierowej tabeli? |

![Przeciwobrazy jednego kodu w różnych modelach papierowych](4_2_praktyka_kod_i_przeciwobraz.svg)

Alt: pierwsze pole pokazuje trzy wejścia i różne kody; drugie dwa wejścia kierujące się do jednego kodu; trzecie ograniczenie dziedziny, które pozostawia jeden z nich; czwarte kod, którego nie ma w obrazie tabeli. Tabela i tekst w ćwiczeniach są równoważną alternatywą.

```mermaid
flowchart TD
 A[Jawna reguła oraz dziedzina] --> B[Znany kod]
 B --> C[Zbiór pasujących wejść]
 C --> D{Rozmiar przeciwobrazu}
 D -->|Zero| E[Poza obrazem modelu]
 D -->|Jeden| F[Jednoznaczność w modelu]
 D -->|Kilka| G[Niejednoznaczność]
 G --> H[Dodatkowe dane lub jawne ograniczenie]
```

🧩 [H5P: kod i przeciwobraz](../h5p/4_2_praktyka_kod_i_przeciwobraz.h5p) zawiera oryginalną infografikę, cztery fazy odkrywania, autorski GIF bez dźwięku oraz trzy pytania z feedbackiem. Pełny odpowiednik tekstowy znajduje się w kluczu. Pakiet sprawdzono statycznie, nie zaimportowano ani nie uruchamiano w Moodle.

## 2. Rozwiązany przykład

W grze A ustalono następujące wartości kart oraz przypisano im kody:

| Wejście x | F(x), kod |
|---:|---:|
| 0 | 1 |
| 1 | 3 |
| 2 | 5 |
| 3 | 5 |
| 4 | 5 |

Dokładnie jeden kod przypisano każdej karcie. F jest więc funkcją na przedstawionej pięcioelementowej dziedzinie. Nie jest różnowartościowa: wejścia 2, 3 i 4 mają wspólny kod 5. Obraz składa się z kodów 1, 3 oraz 5. Jeżeli otrzymamy kartę z kodem 3, jedyne pasujące wejście wynosi 1. Dla kodu 5 zbiór pasujących wejść to {2, 3, 4}. Jeżeli otrzymamy kod 4, żadna karta w grze A go nie generuje.

Wersja B wykorzystuje identyczny zapis F, jednak jej jawnie określona dziedzina to {0, 1, 2}. Teraz każdy dopuszczalny kod pojawia się raz. Odwrócenie relacji na tej dziedzinie jest jednoznaczne. Kod 5 oznacza jedyne dopuszczalne wejście 2. Uwaga: nie jest to dowód, że starsza karta kodu 5 pochodząca z A miała wejście 2. Ograniczona dziedzina B nie zmienia historii A. Informację o tym, że konkretna karta została utworzona według B, trzeba posiadać odrębnie. 

Nie posługujemy się przypuszczeniem, że „najbardziej prawdopodobne” wejście to najmniejsza albo największa wartość. W modelu nie podano żadnego rozkładu ani preferencji. Poprawne podsumowanie wskazuje kilka rozwiązań zamiast udawać wybór jednego. Jeżeli nie znamy wersji, możemy zapisać osobne odpowiedzi dla A i B, a następnie wskazać brak informacji o wersji. 

## 3. 📝 Praca samodzielna – sześć stacji

Do każdej stacji przygotuj krótkie uzasadnienie i porównaj je z oddzielnym kluczem. Wszystkie liczby są symbolami w fikcyjnej grze, bez jednostek fizycznych i bez związku z wartościami laboratoryjnymi.

### A. Odwrócenie skończonej tablicy

| x | F(x) | G(x) |
|---:|---:|---:|
| 1 | 4 | 4 |
| 2 | 6 | 7 |
| 3 | 8 | 7 |
| 4 | 10 | 9 |

Ustal obraz F i G, przeciwobrazy kodów 4, 7 i 8 dla obu reguł. W której z nich odwrotność jest określona jednoznacznie na całym obrazie? Wyjaśnij różnicę między kodem 7, którego brakuje dla F, a kodem 7, który pojawia się dwukrotnie w G. Zapisz odrębne komunikaty dla tych dwóch stanów. Nie należy ich oba zastępować etykietą „błąd”.

### B. Różne dziedziny, ten sam wzór

Karty X mają wejścia {-3, -2, -1, 0, 1, 2, 3}. Gra S przypisuje x kod x². Wersja T dopuszcza wyłącznie nieujemne wejścia; wersja U wyłącznie niedodatnie. Ustal wszystkie przeciwobrazy kodów 0, 1, 4, 9 oraz 5 dla S, T i U. Jeśli karta ma zapis „kod 4” ale nie podano wersji, jakie odpowiedzi pozostają zgodne z grą? Dlaczego wybranie dodatniej liczby bez wskazania wersji jest nieuprawnione? Napisz zakres, w którym każda z dwóch ograniczonych wersji jednoznacznie odwraca przypisanie.

### C. Zaokrąglony kod i utrata rozróżnienia

Fikcyjna tabela J przechowuje wejścia 10, 11, 12, 13, 14, 15. Reguła R daje kolejno kody 21, 22, 23, 24, 25, 26. Druga reguła Q zapisuje kategorie: 21 i 22 jako A, 23 i 24 jako B, 25 i 26 jako C. Rozpisz złożenie R i Q. Dla zachowanych kart A, B i C podaj po dwa możliwe wejścia. Czy znajomość obu reguł pozwala odzyskać każdą dokładną liczbę x? Jak zmieniłaby się odpowiedź, gdyby dodatkowa rubryka zawierała nieprzekształcony kod liczbowy z R? Uzasadnij różnicę pomiędzy odczytem kategorii i przywróceniem pierwotnego zapisu.

### D. Różne reguły o pokrywających się kodach

Wersja V przypisuje kod F(x)=3x+1, wersja W używa G(x)=2x+1. Obie dotyczą wejść {0, 1, 2, 3, 4}. Stwórz dwie kompletne tabele. Rozważ kod 7, 9 i 10. Ustal, czy są możliwe w jednej wersji, w obydwu, czy w żadnej, a następnie określ przeciwobrazy. Dla każdego kodu sporządź dwa wiersze raportu, nawet gdy podano tylko jeden wspólny napis „gra liczbowa”. Wskaż sytuację, kiedy nawet jednoznaczna odwrotność obu funkcji oddzielnie nie daje jednoznaczności bez identyfikatora wersji.

### E. Fragment tabeli a pełna relacja

W archiwum osobna karta nagłówka mówi, że pełna dziedzina zawiera sześć kart od 1 do 6. Zachował się fragment:
| x | kod |
|---:|---:|
| 1 | 2 |
| 2 | 4 |
| 3 | 6 |
| 4 | ? |
| 5 | ? |
| 6 | ? |

Dwa możliwe uzupełnienia: P: 4→8, 5→10, 6→12; Q: 4→6, 5→4, 6→2. Wyjaśnij, dlaczego na podstawie zachowanego fragmentu nie da się ustalić, czy pełna funkcja jest różnowartościowa. Wskaż jedną sytuację, w której kod 4 ma pojedynczy przeciwobraz, i drugą, w której ma ich kilka. Co można napisać o kodzie 8 na podstawie wyłącznie zachowanego fragmentu? Nie wybieraj uzupełnienia na podstawie estetyki ciągu.

### F. Raport z granicami

Zachowano jedynie trzy karty wyjściowe: K ma kod 5 i wersję A z przykładu rozwiązania; L ma kod 5 i wersję B; M ma kod 5, lecz brak wersji. W nowym projekcie autor chce przedstawić wszystkie trzy karty jako „wejścia 2”, a następnie zsumować wpisy. Zaproponuj tabelę zachowującą wersję i zbiór dopuszczalnych wejść. Oblicz w granicach fikcyjnego modelu możliwe wartości sumy, jeśli M pochodzi wyłącznie z A lub B, a wszystkie trzy wybory wejść są niezależne. Wyjaśnij, kiedy takiej sumy nie wolno w ogóle ustalić bez jawnego założenia o wspólnej skali. Zakończ raportem odróżniającym obliczenie matematyczne od twierdzenia o faktycznej wartości kart.

## Źródła i materiały audiowizualne

- [OpenStax: Calculus, 1.4 Inverse Functions](https://openstax.org/books/calculus-volume-1/pages/1-4-inverse-functions), EN, podręcznik akademicki, pojęcia funkcji odwrotnej.
- [JCGM/BIPM VIM 2.39](https://jcgm.bipm.org/vim/en/2.39.html) i [4.31](https://jcgm.bipm.org/vim/en/4.31.html), EN, oficjalne źródła terminologiczne, wykorzystanie jedynie rozróżnienia relacji i wyniku.
- [MIT Calculus Revisited: Inverse Functions](https://www.youtube.com/watch?v=elputTS7tAA), MIT OpenCourseWare, Herb Gross, USA, EN, 05.05.2011; opis licencji CC BY-NC-SA, bez kopiowania.
- [Inverse Functions and the Logarithm](https://www.youtube.com/watch?v=I_ril7ToAi4), MIT OpenCourseWare, Gilbert Strang, USA, EN, 15.09.2010; opis licencji CC BY-NC-SA.
- [Matematica I: Funcion inversa de funciones uno a uno](https://www.youtube.com/watch?v=d_Givoti18E), eduweb20, ES, 19.01.2017; region i licencja niepotwierdzone; uzupełniająca matematyka.

Publiczne opisy sprawdzono 27.12.2026. Pełne nagrania, prawa do osadzania i odtwarzanie nie zostały potwierdzone. Nie skopiowano żadnych materiałów, w tym dźwięku i grafik. Wykorzystano własną makietę i oryginalne ćwiczenia. Materiał wymaga niezależnego przeglądu przed włączeniem do kursu; nie dotyczy rzeczywistych badań.

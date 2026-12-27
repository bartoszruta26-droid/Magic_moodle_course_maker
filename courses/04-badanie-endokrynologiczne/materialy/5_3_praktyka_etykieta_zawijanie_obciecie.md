# 5.3 · Pracownia formująca: zawijany zapis znaku i wieloznaczność etykiety

🧩 **Samodzielna praktyka, bez oceny i progu.** Przewidywane 155 minut, w tym 115 minut pięciu pracowni, 25 minut lektury i przykładu, 15 minut samosprawdzenia. Powiązanie z tematem 5.3 kursu: ograniczenia informacji zawartej w zapisie kierunku i sposobie reprezentacji. Wszystkie dane to fikcyjne etykiety wystawowe i całkowite liczby na kartach, nie odczyty ultrasonograficzne, obrazy, rzeczywiste parametry fizyczne bądź biologiczne. Nie symulujemy aparatu Dopplera, nie dobieramy ustawień, nie mierzymy przepływu ani nie wykonujemy oceny czy decyzji klinicznych. Ćwiczenie uczy wyłącznie czytania umownej reprezentacji papierowej.

## Cel i teoria

Zapis liczbowy nie musi być jednoznacznym przedstawieniem wartości wejściowej. W matematyce liczby całkowite można grupować według reszty z dzielenia przez wybraną dodatnią liczbę całkowitą. Podręcznik OpenStax *Contemporary Mathematics*, rozdział 3.7, wykorzystuje arytmetykę zegarową do przedstawienia cykliczności. Materiały MIT OpenCourseWare dotyczące próbkowania pokazują w ogólnej teorii sygnałów, że niektóre odrębne przebiegi mogą mieć taki sam zapis dyskretny. Niniejsze ćwiczenie nie jest modelem rzeczywistych sygnałów ani procedur obrazowania. Stosujemy wyłącznie prostą kartonową regułę, którą pozwala samodzielnie sprawdzić każda tabela.

Zespół przygotowuje katalog kart. Każda ma całkowity numer X, który może być dodatni, ujemny lub równy zero. Numery są wyłącznie symbolami; znak minus nie oznacza kierunku rzeczywistego ruchu. Katalog R8 przechowuje tylko jeden z ośmiu napisów: −4, −3, −2, −1, 0, 1, 2, 3. Aby określić napis Y, wybiera się dokładnie jedną liczbę z tej listy różniącą się od X o całkowitą wielokrotność ośmiu. Jeśli X należy do listy, pozostaje bez zmian. Jeśli X to 4, wpisuje się −4; jeśli X wynosi −5, wpisuje się 3. To **umowa etykietowania fikcyjnych kartek**, nie parametry techniczne lub kryteria oceny.

| X | −10 | −9 | −8 | −5 | −4 | 0 | 3 | 4 | 8 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Y R8 | −2 | −1 | 0 | 3 | −4 | 0 | 3 | −4 | 0 | 3 |

Zwróć uwagę, że napis zero występuje dla X równego zero, lecz również dla −8 i 8; opis Y sam tego nie rozstrzyga. Podobnie napis dodatni nie gwarantuje dodatniego X. Klasa liczb o jednej etykiecie to wszystkie liczby powstałe z etykiety przez dodanie lub odjęcie wielokrotności ośmiu. Jeśli dodatkowo znamy skończony zakres dozwolonych papierowych numerów, możemy wypisać możliwe X. Bez takiego niezależnego ograniczenia nie należy wybierać jednej liczby tylko dlatego, że ma małą wartość bezwzględną.

Redakcja wprowadza też katalog S8. Ma te same osiem napisów, ale odmienną regułę: wszystkie liczby poniżej −4 otrzymują etykietę −4, wszystkie powyżej 3 otrzymują 3, a pozostałe zachowują swój numer. To umowne **obcięcie zamiast zawinięcia**. Dwa katalogi mają identyczny wykaz etykiet, nie są jednak równoważne. Karta X równą 4 w R8 otrzyma −4, w S8 otrzyma 3. Zgodność zakresu drukowanych etykiet lub pojedynczych przykładów nie dowodzi zgodności reguł. Różne mechanizmy utraty informacji mogą wymagać odmiennych wyjaśnień w notatce.

| Pole | Co przechowuje | Pytanie |
|---|---|---|
| X | rzeczywisty numer papierowej karty | Czy jest dostępny niezależnie od etykiety? |
| R | identyfikator reguły | Czy redakcja zawija, czy obcina? |
| Y | wydrukowana etykieta | Które numery mogły ją dać? |
| W | dodatkowy zakres numerów | Czy jest wiarygodny i dotyczy tej samej wersji? |

Przy każdym porównaniu odczytujemy regułę i jej zmianę, potem etykietę, na końcu warunki dotyczące X. Nie wolno traktować napisu −4 jako samodzielnego dowodu tego, co zapisano na karcie źródłowej. Uczymy się rozpoznawać granicę informacji, a nie odtwarzać ukryte wartości za pomocą nieuzasadnionych przypuszczeń.

![Cztery warstwy papierowego zapisu liczbowego: numer, reguła, napis i możliwe numery](../assets/5_3_praktyka_etykieta_zawijanie_obciecie.svg)

*Rysunek 1. Autorska infografika katalogu, nie obraz medyczny ani skala urządzenia. Równoważny opis w tabeli i przykładach.*

```mermaid
flowchart LR
 X[Numer karty X] --> R[Umowna reguła]
 R --> Y[Napis Y]
 W[Dodatkowy zakres] --> M[Możliwe X]
 Y --> M
```

Alternatywa tekstowa: numer karty i znana reguła wyznaczają jej napis; z napisu oraz niezależnego zakresu można dopiero ustalić zbiór możliwości. Schemat nie przedstawia procesu akwizycji ani przetwarzania rzeczywistych pomiarów.

## Rozwiązany przykład

W katalogu R8 zachowała się etykieta −3. Archiwum potwierdza, że karta źródłowa należała do papierowych numerów od −10 do 10, obie granice włącznie. Aby poznać możliwe X, rozważ −3, −3−8 = −11, −3+8 = 5, −3+16 = 13. Po odrzuceniu wartości spoza zakresu pozostają −3 i 5. Obie są zgodne z etykietą. Nie określono jednak, która była faktycznie wybrana przez autora. Zmiana sformułowania „napis ujemny” na „numer ujemny” byłaby błędem.

| Napis | R8, X od −10 do 10 | S8, X od −10 do 10 |
|---|---|---|
| 0 | −8, 0, 8 | tylko 0 |
| −4 | −4, 4 | −10 do −4 |
| 3 | −5, 3 | 3 do 10 |
| −3 | −3, 5 | tylko −3 |

Przykład uzasadnienia kolejnego wiersza: w R8 wartości −4 i 4 różnią się o 8, więc należą do tej samej klasy. W S8 każdy numer mniejszy od −4 jest obcięty do −4 oraz sam −4 jest zachowany. Dodatkowy zakres od −10 do 10 określa skończoną liczbę możliwości. Gdyby go nie podano, oba katalogi mogłyby mieć w tym przypadku nieskończenie wiele numerów źródłowych.

Katalog może zawierać etykietę Y=−3 oraz adnotację „X było dodatnie”. Wtedy przy R8 i wcześniej potwierdzonym zakresie −10 do 10 jedyną z wymienionych możliwości jest 5. Przy S8 taka kombinacja jest sprzeczna: Y=−3 może wynikać wyłącznie z X=−3. Nie zgadujemy, która informacja jest błędna ani nie poprawiamy jej na własną rękę. Opisujemy niespójność w archiwalnym materiale.

## 📝 Pracownia 1. Ten sam napis, inny numer (22 minuty)

Odczytaj 12 fikcyjnych kart z numerami. Każda ma swoją etykietę R8 i S8, choć nie wszystkie napisy pokazano.

| Karta | X |
|---|---:|
| A | −12 |
| B | −11 |
| C | −8 |
| D | −7 |
| E | −5 |
| F | −4 |
| G | −1 |
| H | 0 |
| I | 3 |
| J | 4 |
| K | 8 |
| L | 11 |

1. Uzupełnij tabelę R8 i S8. Nie zmieniaj numerów źródłowych; dodaj własne kolumny. Dla każdej wartości spoza zakresu wypisz, o jaką wielokrotność ośmiu różni się ona od etykiety R8.
2. Wypisz wszystkie karty mające etykietę R8 równą −4, 0 oraz 3. Oddziel przypadki, w których etykiety mają taki sam znak jak X, od tych, w których znak różni się. Zero trzymaj w oddzielnej kategorii.
3. Porównaj E i I. Czy ich etykiety R8 są zgodne? Czy także ich etykiety S8? Uzasadnij na konkretnych wartościach.
4. Redaktor pokazuje kartę L, zasłaniając X, lecz zostawiając napis R8=3. Wiesz, że pochodzi z powyższej tabeli. Czy możesz odtworzyć X tylko na podstawie napisu? Wymień kandydatów.
5. Przygotuj jednozdaniowy podpis do katalogu wyjaśniający, dlaczego równość napisów nie jest dowodem równości numerów. Uwzględnij nazwę reguły, by odbiorca nie uznał tego za zdanie o każdym możliwym kodzie.

Oddaj tabelę i krótkie uzasadnienie. Konstrukcja listy ma umożliwić drugiemu uczestnikowi odtworzenie rozumowania bez dostępu do Twojego rysunku. Nie porównuj znaków w różnych warstwach tak, jakby zawsze reprezentowały to samo.

## 📝 Pracownia 2. Granice wiedzy przy znanym zakresie (23 minuty)

W odrębnym archiwum potwierdzono, że papierowe X należy do liczb całkowitych od −9 do 11. Zachowało się sześć napisów z katalogu R8:

| Karta | Y | Dodatkowa informacja |
|---|---:|---|
| P | 0 | brak |
| Q | −4 | X dodatnie |
| R | 3 | X ujemne |
| S | −1 | X od −2 do 2 |
| T | 2 | X ujemne |
| U | −3 | X równe zero |

1. Wypisz dla każdej etykiety wszystkie X w zakresie −9 do 11, zanim uwzględnisz informację dodatkową. Nie usuwaj kandydatów na podstawie znaku napisu.
2. W drugim kroku uwzględnij dodatkowe warunki i zaznacz karty o jednej możliwości, kilku możliwościach lub żadnej możliwości.
3. Dla P wypisz różnicę pomiędzy stwierdzeniem „X może być zerem” a „X jest zerem”. Dla U opisz sprzeczność, nie poprawiając samowolnie znaku lub wartości wpisu.
4. Rozważ, że archiwum zawęża zakres dla P do −3 do 3. Podaj nowy zbiór możliwości i wyjaśnij dlaczego nowa informacja pomaga. Gdyby zakres dotyczył innej wersji katalogu, czego należałoby jeszcze dowiedzieć się przed jego zastosowaniem?
5. Przygotuj opis do sprawozdania: jedna możliwość wynika z połączenia kilku niezależnie podanych warunków, natomiast więcej możliwości nie pozwala wybrać jednej bez dodatkowego uzasadnienia.

Zwróć uwagę, że warunki te są wyłącznie częścią łamigłówki. Żadna z granic nie przedstawia normy klinicznej ani urządzenia. Wybór dopuszczalnych numerów został sztucznie określony do nauki identyfikowalności.

## 📝 Pracownia 3. Odmienna reguła, identyczny przedział napisów (24 minuty)

Wystawa drukuje kartki w R8 i S8. W trzech przypadkach zaginęły nazwy reguł, ale niezależnie zachowały się pary X i Y na kartach testowych. Zakładamy na razie, że dokładnie jedna z dwóch zadanych reguł została zastosowana do każdej serii.

| Seria | Pary X → Y |
|---|---|
| V1 | −2 → −2, 0 → 0, 3 → 3 |
| V2 | 4 → −4, −5 → 3, 8 → 0 |
| V3 | 4 → 3, −5 → −4, 8 → 3 |
| V4 | 4 → −4, 8 → 3 |
| V5 | 11 → 3, −4 → −4 |

1. Dla każdej serii określ zbiór zgodnych reguł. W przypadku gdy obie mają takie same przewidywania, wpisz „R8 lub S8”, nie wybieraj po nazwie.
2. Dla V4 sprawdź, czy jakakolwiek jedna reguła zachowuje wszystkie wpisy. Opisz sprzeczność z założeniem wspólnej reguły, nie z człowiekiem odpowiedzialnym za dane.
3. Dla V5 podaj jedną dodatkową kartę X z zakresu −9 do 11, dla której obie reguły mają odmienne napisy. Potem uzasadnij, dlaczego istniejące dwie karty nie wystarczają do rozstrzygnięcia.
4. W hipotetycznej serii V6 zachowano tylko napisy −4, 3, 0, bez X. Czy taki zestaw może wystąpić w obu katalogach? Podaj niezależny komplet papierowych numerów dla każdej reguły.
5. Przygotuj krótką notatkę o ograniczeniu: tabela porównawcza nie świadczy o jakości żadnej rzeczywistej metody obrazowania; rozróżnia jedynie reguły sztucznego katalogu przez analizę zgodności wpisów.

## 📝 Pracownia 4. Zmiana legendy bez zmiany klasy (22 minuty)

Redakcja przy zachowaniu tego samego grupowania ośmiu klas wprowadza katalog U8. Zamiast napisów −4,−3,−2,−1,0,1,2,3 stosuje odpowiednio 4,5,6,7,0,1,2,3. Numery źródłowe pozostają takie same. Dla wersji U8 zakres etykiety wynosi od 0 do 7.

| Numer X | R8 | U8 |
|---|---:|---:|
| −5 | ? | ? |
| −3 | ? | ? |
| 0 | ? | ? |
| 4 | ? | ? |
| 7 | ? | ? |
| 8 | ? | ? |
| 11 | ? | ? |

1. Uzupełnij tabelę na podstawie słownika. Wypisz wszystkie pary wierszy mające tę samą klasę w R8 i U8. Sprawdź, czy zmiana znaku etykiety rozdzieliła dawniej zgodne klasy.
2. Wyjaśnij różnicę między faktem, że U8 używa tylko nieujemnych napisów, a faktem, że X mogło być ujemne. Podaj przykład z tabeli.
3. W R8 wpis −3 zmienia się po przeniesieniu do U8 w 5. Jeżeli dodatkowo nie znamy X, czy wolno stwierdzić, że X zwiększyło się o 8? Odpowiedz na podstawie definicji zmiany legendy.
4. Zespół przypadkiem dopisuje do starej tabeli nowy napis 7 bez wskazania wersji. Co można powiedzieć o zgodności tego wpisu ze starą listą napisów? Czy to dowód, że źródłowa karta miała X=7?
5. Zaproponuj dwa równoważne opisy alt dla czytelnika, który nie widzi kolorów graficznych. Jeden używa znaków R8, drugi cyfr U8; oba podają pełną regułę zmiany legendy. Wspólna informacja dotyczy klas, a nie znaku etykiety.

## 📝 Pracownia 5. Skok widocznego napisu i nieznana historia (24 minuty)

Fikcyjna redakcja przechowuje trzy zestawy kart uporządkowanych według pozycji 1–5. Są to osobne papierowe serie; nie jest to czas rzeczywisty, pomiar sygnału, obraz ani wykres biologiczny.

| Pozycja | N1: X | N2: X | N3: Y R8 |
|---|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 2 | 2 | 2 |
| 3 | 3 | 3 | 3 |
| 4 | 4 | −4 | −4 |
| 5 | 5 | −3 | −3 |

1. Oblicz etykiety R8 dla N1 i N2. Porównaj je z N3. Czy możliwe jest, że N3 opisuje wyłącznie jedną z dwóch historii? Czy dane podane w zadaniu rozstrzygają, którą?
2. Oblicz różnice kolejnych X w N1 i N2 oraz różnice kolejnych etykiet N3. Wskaż pozycję zmiany znaku etykiety. Pokaż, że identyczna zmiana napisu może odpowiadać różnym zmianom papierowego numeru.
3. Dla N3 załóż odrębnie, że wszystkie X należą do zakresu 0–7. Jakie X odpowiadają pięciu etykietom? Co zmieni się przy zakresie −4 do 3? To dwa osobne fikcyjne warunki, których nie należy łączyć bez podstawy.
4. Redakcja dopisuje o N3 „numer zmienił się z 3 na −4”. Zredaguj poprawioną wersję dotyczącą tego, co faktycznie wiadomo o zmianie napisu. Uwzględnij, że dodatkowy zakres nie został podany w pierwotnej tabeli.
5. Przywołaj przykłady R8 i S8 z wcześniejszych pracowni. Wytłumacz krótko odbiorcy, dlaczego sposób opisu skoku zależy od zastosowanej reguły. Nie dobieraj ustawień ani nie opisuj rzeczywistych metod przetwarzania obrazów. Pozostań przy papierowym kodzie.

## 🖥️ Materiały i źródła

[H5P: cztery warstwy zapisu](../h5p/5_3_praktyka_cztery_warstwy_etykiety.h5p) · [12 pytań samosprawdzenia](5_3_praktyka_etykieta_zawijanie_obciecie.gift) · [Klucz i samoocena](5_3_praktyka_etykieta_zawijanie_obciecie_klucz.md).

Pakiet: cztery hotspoty, cztery ręcznie wybierane fazy, trzy pytania i opcjonalny jednorazowy GIF; tekstowy odpowiednik pozwala rozwiązać zadania bez animacji i myszy. Weryfikacja statyczna pakietu, bez testu Moodle.

- OpenStax, [Contemporary Mathematics 3.7 Clock Arithmetic](https://openstax.org/books/contemporary-mathematics/pages/3-7-clock-arithmetic), EN, ogólna arytmetyka cykliczna.
- MIT OpenCourseWare, [Lecture 21 Sampling](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/lecture-21-sampling/), USA, EN, Dennis Freeman, jesień 2011; kontekst utraty informacji w teorii sygnałów, nie instrukcja pracy z aparatem.
- [W4_L4.3: Modular arithmetic](https://www.youtube.com/watch?v=S0i3luMv8QA), IIT Madras, Indie, EN, 30.12.2024.
- [Lecture 10: Modular Arithmetic](https://www.youtube.com/watch?v=wkmDtvO222A), MIT OCW, USA, EN, 17.12.2025; deklarowana w metadanych licencja CC BY-NC-SA, tylko link.
- [21. Sampling](https://www.youtube.com/watch?v=1El4znkRH0g), MIT OCW, USA, EN, 15.03.2013; deklarowana w metadanych licencja CC BY-NC-SA, tylko link.

- [AMD T03 - Aritmética Modular](https://www.youtube.com/watch?v=PFXWULTmk44), Leandro Marin, Universidad de Murcia, Hiszpania, ES, 01.09.2020; licencja niepotwierdzona.

Metadane sprawdzono 27.12.2026. Nagrania to opcjonalne odsyłacze, nie odtwarzano ich, nie wykorzystano grafik ani nagrań. Licencje materiałów nie zostały niezależnie sprawdzone pod kątem ponownego użycia. Wszystkie przykłady kartonowe, diagram i animacja w tym pakiecie są autorskie.

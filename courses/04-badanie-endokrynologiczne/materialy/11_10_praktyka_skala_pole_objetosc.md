# 11.10. Praktyka formująca: powierzchnia, objętość i granice modelu nanoskalowego 📐

**Powiązanie:** kurs badania endokrynologicznego, moduł 11, temat 11.10 „Nanotechnologia w diagnostyce hormonalnej”. **Czas:** 155 minut, w tym 115 minut praktyki. To samodzielny materiał dodatkowy do nauki, nie zaliczenie ani egzamin. Przedmiotem jest geometryczny model skali i krytyczna interpretacja twierdzeń o technologii. Wszystkie liczby oraz karty są fikcyjne. Nie stosujemy rzeczywistych materiałów, nanocząstek, odczynników, próbek, urządzeń, procedur ani danych medycznych. Nie projektujemy czujnika, nie dobieramy parametrów diagnostycznych, nie przewidujemy działania klinicznego i nie dokonujemy oceny pacjenta.

## 1. Cele i pojęcia

Po pracy z papierowymi modelami uczestnik potrafi:
- Rozróżnić długość krawędzi, pole powierzchni i objętość idealnej bryły.
- Obliczyć, która cecha zmienia się przy skalowaniu długości, a która przy podziale objętości na mniejsze elementy.
- Odróżnić sumę pól wszystkich osobnych powierzchni od pola rzeczywiście widocznego w umownym ułożeniu modeli.
- Rozpoznać, kiedy podpis diagramu opisuje geometryczny fakt, a kiedy bez uzasadnienia przechodzi do twierdzenia o właściwości materiału.
- Przedstawić własny diagram oraz alternatywny opis bez twierdzeń o klinicznej skuteczności.

National Nanotechnology Coordination Office wyjaśnia, że wraz ze zmianą rozmiarów materiałów mogą ujawniać się inne właściwości fizyczne, chemiczne, mechaniczne lub optyczne. Nie można jednak z samej geometrii przewidzieć ich wielkości ani przenosić wyniku z jednego materiału na inny. Liczba jednostek powierzchni jest jedną z cech geometrycznych, nie automatycznym dowodem konkretnej funkcji w rzeczywistym układzie. „Nano” w SI to przedrostek oznaczający 10 do potęgi minus dziewiątej. W ćwiczeniu nie wykorzystujemy realnych wartości w skali nano. Symbol u oznacza umowną długość na kartce, u² jednostkę powierzchni, u³ jednostkę objętości. Nie utożsamiamy pola narysowanego na kartce z jakąkolwiek właściwością rzeczywistych cząstek.

Dla idealnego sześcianu o krawędzi a: pole całkowite S=6a², objętość V=a³, iloraz S/V=6/a. Wartość S/V ma wymiar odwrotności długości; nie jest bezwymiarowym procentem. Jeśli wszystkie krawędzie zostaną pomnożone przez k, pole mnoży się przez k², a objętość przez k³. Te zależności są prawdziwe dla modelu idealnej bryły, ale założenie o kształcie wymaga odrębnego uzasadnienia w każdym rzeczywistym opisie. W szczególności nie należy utożsamiać średniego wymiaru obiektu z jego dokładną geometrią.

## 2. Rozwiązany przykład: jeden duży model i osiem mniejszych

W fikcyjnej galerii modeli mamy sześcian o krawędzi 4u. Jego objętość to 4³=64u³, a pole 6×4²=96u². Dzielimy bryłę w sposób wyłącznie matematyczny na osiem rozłącznych sześcianów o krawędzi 2u. Każdy ma objętość 8u³ i pole 24u². Suma objętości wynosi 8×8=64u³, tak samo jak początkowo. Suma pól wszystkich całkowicie osobnych modeli to 8×24=192u², dwa razy więcej niż początkowo. Nie powstała dodatkowa objętość.

Gdy osiem mniejszych modeli narysowano jako zwartą bryłę 2×2×2, pole jej zewnętrznej obwiedni to nadal 96u². Nie jest ono równe sumie 192u², ponieważ w modelu zwartego ułożenia pojawiają się wspólne ściany. Dwa sąsiednie sześciany stykają się całą kwadratową ścianą, więc każdą taką parę liczymy jako dwie ściany niedostępne z zewnątrz. Dla małych modeli o krawędzi 2u każda ściana ma pole 4u², a para stykających się ścian 8u². W szerokich trzech kierunkach zwartej kostki istnieje po cztery takie pary, łącznie dwanaście par. Odejmujemy 12×8=96u², co daje 96u² zewnętrznej obwiedni. Jest to druga metoda sprawdzenia tego samego wyniku.

**Wniosek:** liczba elementów wzrosła ośmiokrotnie, pole sumaryczne rozłącznych modeli dwukrotnie, objętość pozostała niezmienna. W zwartej bryle zewnętrzna obwiednia pozostaje identyczna. Wniosek nie mówi niczego o właściwości materiału, reakcji, bezpieczeństwie ani użyteczności klinicznej. Wszystkie jednostki są umowne.

## 3. 🧩 Pracownia A: hierarchia skali (20 min)

Otrzymujesz karty sześcianów A, B, C o krawędziach 1u, 2u, 3u. Oblicz dla każdego pole całkowite, objętość oraz S/V. Ustaw kolejno od największej do najmniejszej wartości dla każdego z trzech parametrów. Czy porządek według pola jest taki sam jak porządek według ilorazu? Wyjaśnij różnicę w jednym zdaniu.

Następnie na planszy D wydrukowano sylwetkę modelu B dwukrotnie większą niż w poprzedniej wersji. Podpis informuje, że nadal przedstawia obiekt B o krawędzi 2u. Wyjaśnij, czy zmieniła się rzeczywista wartość umowna, jej rysunkowa prezentacja czy obie. Przygotuj podpis pod grafiką z informacją o skali. Rozważ drugi przypadek: jeśli D oznacza nowy fikcyjny model o krawędzi 4u, oblicz stosunki S i V względem B. W obu przypadkach narysowane linie mogą mieć tę samą długość, lecz znaczenie jest inne. Podaj dokładnie, którego założenia wymaga każde obliczenie.

## 4. 🧩 Pracownia B: zachowana objętość, nowa liczba elementów (25 min)

Model galerii E ma krawędź 6u. Rozważ trzy hipotetyczne wersje matematyczne:
- E1: jeden sześcian o krawędzi 6u.
- E2: osiem całkowicie oddzielnych sześcianów o krawędzi 3u.
- E3: dwadzieścia siedem całkowicie oddzielnych sześcianów o krawędzi 2u.

Wypełnij tabelę dla liczby elementów, pola jednego, objętości jednego, sumy pól, sumy objętości oraz łącznego S/V. Sprawdź, czy każda wersja zachowuje objętość E1. Zaproponuj dwie poprawne wypowiedzi o porównaniu E1 i E3 oraz dwie wypowiedzi błędne. Jedna błędna powinna wynikać z pomylenia liczby elementów z polem, druga z pomylenia powierzchni jednego elementu z powierzchnią sumaryczną.

W wariancie dodatkowym chcemy przy tej samej objętości uzyskać sześćdziesiąt cztery modele sześcienne o identycznych wymiarach. Ustal krawędź jednego modelu wyłącznie z warunku matematycznego. Oblicz sumę pól i iloraz w tej wersji, sprawdź stosunek do E1. Nie proponuj sposobu wykonania rzeczywistych obiektów ani zastosowania wyniku poza modelem geometrycznym.

## 5. 🧩 Pracownia C: kontakt ścian zmienia widoczny zakres (25 min)

Mamy osiem identycznych modeli o krawędzi 1u. W trzech fikcyjnych widokach każdy kontakt dotyczy pełnej kwadratowej ściany, modele się nie nakładają. Dla ułożenia P wszystkie są oddzielne. Dla Q ustawiono je w jednym łańcuchu, w którym sąsiednie modele mają siedem wspólnych par ścian. Dla R ułożono zwartą kostkę 2×2×2 z dwunastoma wspólnymi parami. W każdym widoku oznacz oddzielnie S_total – sumę powierzchni osobnych modeli, S_hidden – sumę pól ścian ukrytych w parach, oraz S_ext – zewnętrzną powierzchnię widoczną w idealnym modelu, a nie w pojedynczej fotografii.

Oblicz wszystkie trzy pola dla P, Q, R oraz sprawdź równanie S_total=S_hidden+S_ext. Porównaj S_ext/V dla każdego ułożenia. Czy można powiedzieć, że w R zmniejszyła się liczba modeli? Czy można powiedzieć, że mniejszy S_ext jest równocześnie mniejszą objętością? Wytłumacz różnicę między „niewidoczne z zewnątrz bryły” a „nie istniejące”. Prowadzący może pokazać tylko jedną stronę diagramu; pole widoczne na dwuwymiarowym wydruku nie wystarcza do wyznaczenia całej obwiedni bez innych informacji.

W czwartym schemacie U podano osiem modeli i dokładnie dziewięć wspólnych par. Narysowanie ułożenia nie jest wymagane, ponieważ analizujemy jedynie podane cechy modelu. Oblicz warunkową powierzchnię zewnętrzną zgodnie z regułą kontaktu całych ścian. Zaznacz, że obliczenie nie potwierdza geometrii, jeżeli opis par okaże się błędny. Jeśli dowiesz się, że niektóre kontakty nie obejmują całej ściany, wskaż, dlaczego samej liczby par nie wystarcza. Nie zamieniaj brakującej informacji o polu styku na wartość domyślną.

## 6. 🧩 Pracownia D: średnia krawędź i różne rozkłady (25 min)

Dwa zestawy zawierają po cztery oddzielne fikcyjne sześciany. Zestaw X ma krawędzie 2u,2u,2u,2u. Zestaw Y ma krawędzie 1u,1u,3u,3u. Oblicz średnią długość krawędzi w obu zestawach. Następnie oblicz sumę pól i objętości w każdej grupie, używając każdej krawędzi osobno. Wyznacz łączny iloraz S_total/V_total. Czy średnia długość wystarcza do odtworzenia tych sum?

Porównaj także średnią z czterech indywidualnych ilorazów S/V z ilorazem sumarycznym. Który wynik odpowiada pytaniu o jedną jednakowo ważoną jednostkę modelu, a który odpowiada stosunkowi całej powierzchni do całej objętości? Oblicz oba, nie zamieniając średniej ilorazów na iloraz średnich przez domysł. Napisz jedno zdanie o tym, czego nie można wywnioskować, jeśli otrzymaliśmy tylko średnią krawędź 2u i liczebność cztery.

Dodatkowo rozważ zestaw Z, w którym trzy krawędzie wynoszą 1u,2u,3u, a czwarta nie została odnotowana. Nie możesz obliczyć ostatecznych sum pól i objętości ani ustalić średniej. Podaj znane części i warunkowy zapis symboliczny z brakującą krawędzią t, bez przypisywania t wartości. Jakie założenie musi pojawić się w opisie tego wyniku?

## 7. 🧩 Pracownia E: redakcja twierdzenia (20 min)

W fikcyjnym katalogu popularyzatorskim pojawiły się cztery podpisy. Żaden nie jest cytatem z rzeczywistego producenta ani publikacji.

1. „Po podziale E1 na E3 powierzchnia wzrosła 27 razy, więc wszystkie własności muszą wzrosnąć 27 razy”.
2. „Ułożenie R ma mniej zewnętrznych powierzchni niż P, zatem ma mniej elementów”.
3. „Oba zbiory X i Y mają średnią krawędź 2u, dlatego ich geometria jest identyczna”.
4. „Na rysunku widzę cztery prostokąty, więc znam całe pole trójwymiarowego obiektu”.

Dla każdego podpisu wskaż prawidłowy fragment, jeśli istnieje, błąd logiczny oraz bezpieczniejszą wersję. Dodaj ograniczenie dotyczące modelu idealnych brył i umownej jednostki. Następnie ułóż własny piąty podpis zawierający poprawne obliczenie, lecz błędne wnioskowanie, i zamień go na zdanie odpowiadające wyłącznie udokumentowanym danym. Nie proponuj zastosowania diagnostycznego i nie formułuj przewidywań skuteczności rzeczywistego urządzenia.

![Cztery geometryczne warstwy: długość, pole, objętość, kontakt ścian.](../assets/11_10_praktyka_skala_pole_objetosc_kontakt.svg)

*Diagram autorski, statyczny; wartości dotyczą wyłącznie papierowego modelu.* Alternatywa: długość skaluje się liniowo, pole kwadratowo, objętość sześciennie; kontakt ścian zmienia zewnętrzny zakres przy niezmienionej sumie objętości.

```mermaid
flowchart LR
 A["📏 Krawędź a"] --> B["Pole 6a²"]
 A --> C["Objętość a³"]
 B --> D["Suma pól osobnych"]
 D --> E["Odejmij pary styków w modelu"]
 E --> F["Zakres zewnętrzny"]
 C --> G["Niezależna suma objętości"]
```

Alternatywa tekstowa: z krawędzi obliczamy oddzielnie pole i objętość. Pole sumaryczne osobnych brył różni się od zewnętrznego pola ułożenia. Suma objętości pozostaje oddzielną informacją.

## 8. Samodzielna nauka i źródła 🌍

Pakiet [Skala i kontakt – cztery warstwy](../h5p/11_10_praktyka_cztery_warstwy_skali.h5p) przewiduje mapę z punktami odkrywania, cztery ręcznie przełączalne plansze, trzy pytania i opcjonalną jednokrotną animację. Korzystanie z grafiki nie jest obowiązkowe: pracownie i oddzielny klucz zawierają pełny odpowiednik tekstowy. [Odrębny klucz z rozwiązaniami i rubryką samooceny](11_10_praktyka_skala_pole_objetosc_klucz.md). Oddzielny [samosprawdzian GIFT](../question-bank/11_10_praktyka_skala_pole_objetosc.gift) zawiera dwanaście pytań z feedbackiem. Jest materiałem formującym, bez oceny i niezależnym od banków zaliczeniowych. Nie dokonano importu ani uruchomienia w Moodle.

Źródła pojęciowe: [NNCO – What Is So Special about Nano?](https://www.nano.gov/about-nanotechnology/what-is-so-special-about-nano/), [NNCO – Just How Small Is Nano?](https://www.nano.gov/about-nanotechnology/just-how-small-is-nano/). Ćwiczenia są własnymi idealnymi modelami, nie powtórzeniem danych tych instytucji. 

| Publiczne multimedia | Autor, region, język, data | Cel dydaktyczny |
|---|---|---|
| [The Large Surface Area of Nanomaterials – Your Future in Nano](https://www.youtube.com/watch?v=XqLTQPrxvt8) | MNT-EC, UC San Diego i Omni Nano, USA, EN, 15.03.2023 | Rozróżnij jednostki powierzchni i objętości. |
| [Nanotechnologie](https://edu.ceskatelevize.cz/video/9586-nanotechnologie) | ČT edu, CZ, data niepotwierdzona | Wskaż różnicę między opisem dziedziny a konkretnym dowodem właściwości. |
| [Mise Špuntix: nanotechnologie](https://edu.ceskatelevize.cz/video/12870-mise-spuntix-nanotechnologie) | ČT edu, CZ, data niepotwierdzona | Porównaj sposoby wyjaśniania skali odbiorcom. |
| [Česko jako nanovelmoc](https://edu.ceskatelevize.cz/video/12335-cesko-jako-nanovelmoc) | ČT edu, CZ, data niepotwierdzona | Odróżnij historię rozwoju technologii od dowodu jej funkcji. |

Publiczne opisy i adresy zweryfikowano 26.12.2026; nie odtwarzano materiałów. Licencje ponownego użycia nagrań niepotwierdzone, tylko linki. Nie są instruktażem laboratoryjnym, nie są konieczne do wykonania zadania. Materiał do recenzji dydaktycznej.

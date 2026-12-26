# 4.12. Praktyka formująca: przekształcenie skali a znaczenie różnicy i ilorazu 📏

**Powiązanie:** kurs badania endokrynologicznego, moduł 4, temat 4.12 „Dokumentacja i interpretacja wyników badań laboratoryjnych”. **Czas:** 155 minut, w tym 115 minut praktyki. Samodzielny materiał formujący, bez zaliczenia, niezależny od banków oceniania. Uczymy się rozpoznawać, czy liczby porównano w tej samej skali i które relacje zachowuje zmiana początku skali. Wszystkie dane, jednostki i reguły poniżej dotyczą fikcyjnego katalogu papierowych plansz. Nie są danymi laboratoryjnymi, wartościami hormonów, normami, kryteriami klinicznymi, pomiarami temperatury ludzi ani instrukcjami przeliczania rzeczywistych wyników badań. Nie wykorzystujemy osób, urządzeń, próbek, odczynników ani procedur; nie wnioskujemy o stanie zdrowia. 

## 1. Cele i pojęcia

Po wykonaniu pracowni potrafisz:
- odróżnić przekształcenie proporcjonalne od przekształcenia z przesunięciem punktu zerowego;
- obliczyć, które relacje liczb zachowuje rosnąca funkcja afiniczna;
- odróżnić przekształcenie wartości od przekształcenia różnicy wartości;
- wykazać na kontrprzykładzie, dlaczego iloraz liczb i procentowa zmiana nie są ogólnie zachowane przy przesunięciu skali;
- rozpoznawać, kiedy przed obliczeniem brakuje wersji skali, jednostki lub reguły odwrotnej;
- przygotować czytelny zapis źródłowy, przeliczony i porównawczy bez usuwania zapisu oryginalnego.

Źródła metrologiczne rozróżniają wartość wyrażoną w określonej skali od interwału, czyli różnicy dwóch wartości. NIST objaśnia to m.in. na przykładzie zależności między skalami temperatury. Tutaj celowo nie wykorzystujemy realnych wartości temperatury ani przeliczników klinicznych. Przyjmujemy trzy całkowicie wymyślone skale liczbowego indeksu wystawy A, B i C. Nie są to jednostki żadnej substancji ani urządzenia. 

| Symbol | Znaczenie |
|---|---|
| x | Wartość na fikcyjnej karcie zapisanej w skali A |
| B(x) | 2x+10, umowna skala B w edycji V1 |
| C(x) | 3x, umowna skala C |
| Δx | x2−x1, różnica dwóch wartości w A |
| ΔB | B(x2)−B(x1), różnica wartości w B |
| U | Brak wartości lub nieustalona wersja, zgodnie z podpisem |

Funkcja B jest afiniczna: posiada współczynnik mnożący 2 i przesunięcie +10. C jest proporcjonalna: jej wykres przechodzi przez zero początku układu A. Obie są rosnące. Gdy przekształcenie jest identyczne dla dwóch wartości, zachowujemy ich kolejność, ale różnica i iloraz mogą zachowywać się odmiennie. Różnica B(x2)−B(x1) jest równa 2(x2−x1), ponieważ składnik +10 odejmuje się. Iloraz (2x2+10)/(2x1+10) nie musi być równy x2/x1. Nie wolno więc traktować reguły stosowanej do wartości bezpośrednio jako reguły stosowanej do różnic.

## 2. Rozwiązany przykład

Dwie karty K1 i K2 zawierają odpowiednio A1=5, A2=8. W skali B pierwsza wartość to 2×5+10=20, druga 2×8+10=26, różnica wynosi 26−20=6. W skali A różnica wynosi 3, zatem przekształcenie różnicy wymaga tylko mnożenia przez dwa. Nie wolno obliczać ΔB jako 2×3+10=16. Takie działanie wprowadza przesunięcie, które powinno skasować się przy odjęciu dwóch wartości. 

Iloraz A2/A1 wynosi 8/5=1,6; iloraz B2/B1=26/20=1,3. Relacje różnią się, chociaż obie pary opisują ten sam model katalogu w dwóch umownych skalach. W C otrzymujemy 15 i 24, różnica 9, iloraz 24/15=1,6. Skala C nie posiada przesunięcia, dlatego iloraz jest w tym przykładzie niezmienny. 

Powstają trzy różne zapisy: źródłowy A, przekształcony B i obliczona różnica ΔB. Każdy zachowaj oddzielnie. Prawidłowy podpis brzmi „6 punktów skali B różnicy pomiędzy B(K2) i B(K1), obie wartości przeliczone według B=2A+10 V1”. Nie pisz „wzrost o 6 punktów A” ani „wzrost o 60% w każdej skali”. Procenty dotyczą określonego punktu odniesienia; przy przesunięciu początku skali ten punkt się zmienia. 

## 3. 🧩 Pracownia A: oblicz wartości, różnice i kolejność (20 min)

Otrzymujesz karty z pięcioma wartościami w A: 0, 3, 5, 8, 12. Dla każdej oblicz B V1 oraz C. Zapisz tabelę trzech kolumn. Porównaj kolejność kart w każdej skali. Czy A=0 odpowiada B=0? Wskaż wartość A, której odpowiada B=0 wyłącznie w ramach wzoru, i wyjaśnij dlaczego nie wolno utożsamiać braku wpisu z liczbowym zerem.

Następnie wybierz pary (A=3,A=8) oraz (A=5,A=12). Oblicz różnice w A, B i C. Dla obu par policz ilorazy drugiej wartości przez pierwszą w trzech skalach. Wskaż, czy proporcjonalna skala C zachowuje iloraz, oraz jak zmienia się iloraz w B. Podaj możliwie precyzyjny podpis odnoszący się do tych liczb. Nie przypisuj umownym punktom znaczenia skuteczności, poprawy zdrowia ani jakości.

## 4. 🧩 Pracownia B: odwróć wzór i sprawdź wersję (25 min)

W archiwum wystawy są dwie wersje skali B. V1: B=2A+10, V2: B=2A+14. Obydwie nazwy zaczynają się literą B, a wartości mają ten sam format drukarski. 
| Karta | Zapis | Wersja |
|---|---:|---|
| K1 | B=18 | V1 |
| K2 | B=18 | V2 |
| K3 | B=22 | V1 |
| K4 | B=22 | V2 |
| K5 | B=22 | U |

Dla czterech znanych kart oblicz A. K5 ma dwie możliwe wersje, więc zapisz dwa warunkowe wyniki A i nie wybieraj jednego na podstawie przypadkowego podobieństwa wyniku. Wyjaśnij, dlaczego równość wartości B pomiędzy K1 i K2 nie gwarantuje równości wartości A. Sprawdź również, czy K1 i K4 albo K2 i K3 opisują tę samą wartość A. Rozważ, czy informacja o wersji jest odrębnym polem niezbędnym do późniejszego porównania.

W kolejnym fikcyjnym dokumencie zapisano „B=18, po zwiększeniu o 4 wynik B=22”. Nie podano, czy oba wiersze pochodzą z V1, V2 czy z różnych wersji. Wyznacz ΔA dla dwóch możliwych scenariuszy: oba wiersze V1, pierwszy V1 i drugi V2. Czy zmiana B automatycznie oznacza zmianę A? Wymień dodatkowe dane konieczne do rozstrzygnięcia interpretacji. Jeżeli obie wersje są inne, nie stosuj prostego dzielenia różnicy B przez dwa bez sprawdzenia przesunięć.

## 5. 🧩 Pracownia C: średnia, suma i liczba składników (25 min)

Fikcyjny zestaw ma trzy karty A o wartościach 2, 4, 6. Oblicz średnią i sumę A, następnie przekształć każdą kartę do B V1 i oblicz średnią i sumę B. Porównaj wynik przekształcenia średniej A za pomocą funkcji B z rzeczywistą średnią przekształconych kart. Czy są równe? Porównaj B(sumy A) z sumą B. Czy również są równe? Wyjaśnij różnicę w języku przesunięcia stosowanego osobno do każdej karty.

Dla zestawu P2 istnieją cztery karty A: 1, 3, 5, 7. Oblicz średnie i sumy A/B. Zauważ, że średnia A=P1 może być identyczna jak średnia A=P2, podczas gdy suma jest inna. Jeśli dokument podaje tylko średnią i nie podaje liczby kart, nie można odtworzyć sumy. W tabeli dodatkowej zapisz ogólną zależność między sumą A, liczbą kart n i sumą B. Nie używaj tej zależności do konwersji rzeczywistych raportów.

W wariancie P3 podano trzy wartości w B: 12, 14 i 20, lecz nie ustalono wersji każdej karty. Oblicz średnią trzech zapisanych liczb bez wnioskowania o ich porównywalności; podaj, czego brakuje, aby średnia miała interpretację jednego indeksu A. Wyjaśnij, dlaczego arytmetyczny wynik sam w sobie nie rozwiązuje braku wspólnej skali.

## 6. 🧩 Pracownia D: różnica, zero i procentowa zmiana (25 min)

Na kartach X1 i X2 zapisano A=2 oraz A=4. Oblicz B V1 i C. W każdej skali podaj różnicę, iloraz drugiej wartości przez pierwszą oraz zmianę procentową definiowaną jako 100×(druga−pierwsza)/pierwsza. Zestaw trzy odpowiedzi. Wyjaśnij, dlaczego nie należy pisać „ta sama zmiana procentowa we wszystkich skalach”. Porównanie ma sens wyłącznie jako obliczenie matematyczne w określonej skali katalogu, nie jako procent zmiany zdrowia i nie jako twierdzenie o stosunku rzeczywistej wielkości mierzonej.

Na drugiej parze Y1,Y2 zapisano A=0 oraz A=3. Oblicz B V1 i C. Wskaż, gdzie iloraz i procentowa zmiana są niezdefiniowane, a gdzie arytmetycznie określone. Nie zamieniaj dzielenia przez zero na liczbę ani nie uznawaj jej za zero procent. Dodatkowo rozważ hipotetyczną wartość A=−5: dlaczego punkt zerowy B przy tej wartości stanowi kolejną sytuację, w której iloraz z B w mianowniku może nie istnieć? Nie oceniamy znaczenia ujemnych wartości poza umowną regułą gry, nie modelujemy prawdziwej wielkości.

## 7. 🧩 Pracownia E: redakcja dokumentacji (20 min)

Otrzymujesz cztery błędne podpisy fikcyjnego raportu. W każdym wskaż poprawny fragment, jeśli istnieje, błąd oraz jedno precyzyjne zdanie korygujące:

1. „A zmieniło się o 3. W skali B V1 różnica wynosi 16, bo stosujemy wzór 2A+10”.
2. „K1 i K2 mają B=18, więc przedstawiają dokładnie tę samą wartość w A”.
3. „Suma B jest równa przekształceniu sumy A funkcją B niezależnie od liczby kart”.
4. „Na parze Y zmiana procentowa w B jest określona, więc na pewno istnieje również w A”.

Własny piąty podpis ma odróżniać oryginalny zapis od wyniku przekształcenia. Wybierz jedną kartę, zapisz źródłową liczbę i wersję, wzór odwrotny, otrzymaną wartość A oraz status potwierdzenia. Jeżeli istnieje U, przedstaw wariant warunkowy i nie wypełniaj pola arbitralnie. 

![Cztery warstwy: skala źródłowa, przekształcenie wartości, różnica i iloraz.](../assets/4_12_praktyka_skala_przesuniecie_roznica.svg)

*Diagram autorski, statyczny; wartości dotyczą wyłącznie fikcyjnej skali katalogu.* Alternatywa: A 5→8 odpowiada B 20→26 według V1; różnice wynoszą 3 i 6, ilorazy 1,6 i 1,3.

```mermaid
flowchart LR
 A["Źródło A i wersja"] --> B["B(x)=2x+10"]
 B --> D["Różnica: 2Δx"]
 B --> R["Iloraz: uwzględnij +10"]
 D --> W["Podaj zakres wniosku"]
 R --> W
```

Alternatywa: zachowaj zapis A, przekształć każdą wartość zgodnie z właściwą wersją, oblicz różnicę bez dodatkowego przesunięcia oraz odrębnie iloraz. Zapisz warunki i ograniczenia.

## 8. 🌍 Samodzielna nauka i źródła

[Klucz i rubryka samooceny](4_12_praktyka_skala_przesuniecie_roznica_klucz.md), [12 pytań GIFT do samosprawdzenia](4_12_praktyka_skala_przesuniecie_roznica.gift), [Cztery warstwy skali – H5P](../h5p/4_12_praktyka_cztery_warstwy_skali.h5p). Pakiet zawiera mapę z punktami odkrywania, cztery ręcznie przełączalne plansze, trzy pytania i opcjonalną jednokrotną animację. Pełny odpowiednik tekstowy pozwala pracować bez grafiki. Brak importu i testu Moodle.

Źródła ogólne: [NIST – SI Units Temperature](https://www.nist.gov/pml/owm/si-units-temperature), [NIST Guide to SI – Chapter 8](https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-8). Materiały opisują rzeczywiste skale fizyczne w innym kontekście; nie przenosimy z nich wartości na klinikę. Nasza skala jest umowna.

| Publiczne multimedia | Autor, region, język, data | Pytanie |
|---|---|---|
| [Przekształcanie wzorów: temperatura](https://pl.khanacademy.org/math/algebra2/x2ec2f6f830c9fb89%3Amodeling/x2ec2f6f830c9fb89%3Amanipulating-formulas/v/solving-for-a-variable-2) | Khan Academy/Sal Khan, PL, data niepotwierdzona | Dlaczego przesunięcie odwraca się inaczej niż mnożenie? |
| [Matematika kolem nás: Výš je chladněji](https://edu.ceskatelevize.cz/video/13835-matematika-kolem-nas-vys-je-chladneji) | ČT edu, CZ, data niepotwierdzona | Jak wykres funkcji może mieć przesunięcie względem zera? |
| [Celsiova stupnice](https://edu.ceskatelevize.cz/video/3538-celsiova-stupnice) | ČT edu, Czechy, CZ, data niepotwierdzona | Odróżnij historię skali od operacji na wzorze. |
| [Temperature Scales](https://www.youtube.com/watch?v=uCkH1K2uhYw) | Ivys Urquiza, Brazylia, PT, dokładna data niepotwierdzona | Rozpoznaj różnicę między przekształceniem wartości i interwału. |

Publiczne opisy i adresy zweryfikowano 26.12.2026. Nagrania nie zostały odtworzone. Licencje ponownego użycia niepotwierdzone; tylko linki. Nie wykonujemy przedstawionych doświadczeń ani żadnych czynności klinicznych. Materiał do recenzji dydaktycznej.

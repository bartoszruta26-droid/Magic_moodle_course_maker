# 49.1 📘 Zadanie oceniane: pojemność odniesienia i udział względny w modelu klimatycznym

**Czteroletni kurs naturopaty, semestr IV, moduł 49.** Powiązanie programowe: [49.1 Kwalifikacja, organizacja i ocena bezpieczeństwa](../../49_1_balneologia_hydroterapia_termoterapia_i_klimatoterapia.md). Poniższe zadanie dotyczy rozumienia pojęć środowiskowych i metadanych. Nie obejmuje kwalifikowania ludzi, zabiegów, oceny bezpieczeństwa rzeczywistej ekspozycji czy porad zdrowotnych. Nie wykorzystuje treści odrzuconych materiałów ani rzeczywistych danych.

Wszystkie liczby odnoszą się do fikcyjnego katalogu papierowych kart. Nie oznaczają temperatur, ilości rzeczywistej wody, parametrów urządzeń, progów komfortu, zaleceń klimatycznych ani pomiarów. Nie wykonujemy żadnych doświadczeń fizycznych. Uczymy się rozpoznawać różnicę między wartością bezwzględną, odniesieniem zmiennym wraz ze stanem modelu oraz wynikającym z nich udziałem. Stan H, M lub L to umowna nazwa abstrakcyjnej karty, nie wartość temperatury.

## Cele i zasady oceniania

Uczestnik potrafi:
- zdefiniować wilgotność względną jako wielkość zależną zarówno od aktualnego ciśnienia pary wodnej, jak i ciśnienia pary nasyconej w określonym stanie;
- w fikcyjnym modelu obliczyć względny udział, odróżniając jego zmianę od zmiany samej zawartości;
- posługiwać się tabelą umownego odniesienia i ostrożnie rozpoznawać przejście między kategoriami symbolicznych zasobów;
- odróżnić wspólny udział dla dwóch obliczeniowych zasobników od średniej dwóch udziałów, a także od nowego stanu zmieszanego, którego cech nie podano;
- wskazać brakujące pola zamiast podstawiać zera lub uśredniać nieporównywalne informacje.

Przewidywany czas: około 75 minut. Cztery stacje A–D, każda po sześć odpowiedzi. Każda odpowiedź może otrzymać jeden punkt zgodnie z osobnym kluczem. Maksimum 24 punkty. Oceniana jest poprawność rachunku, uzasadnienia i zakresu interpretacji; przy odpowiedzi wymagającej metadanych nie punktujemy domysłu. Nie ustalamy progów zaliczenia kursu ani kompetencji medycznych. Zapisuj dokładny tok rozumowania, nie tylko końcową liczbę.

## 1. Kontekst teoretyczny

W meteorologii wilgotność względna jest stosunkiem aktualnego ciśnienia cząstkowego pary wodnej do ciśnienia nasycenia przy tej samej temperaturze. Wartość ta zwykle wyrażana jest w procentach. Ciśnienie nasycenia zależy od stanu, w tym od temperatury i od tego, względem jakiej fazy przyjęto odniesienie. Punkt rosy jest temperaturą osiągnięcia nasycenia przy zachowaniu określonej zawartości pary przy stałym ciśnieniu. Definicje NWS oraz NOAA pozwalają zrozumieć, dlaczego identyczna wartość wilgotności względnej nie oznacza identycznej ilości pary w innych stanach środowiska. Nie przenosimy żadnych progów z materiałów meteorologicznych do praktyki medycznej.

W rzeczywistej termodynamice należy odróżniać ciśnienie pary, stosunek masy pary do masy suchego powietrza, masę pary przypadającą na objętość oraz wilgotność względną. Nie są to zamienne wielkości. W tym ćwiczeniu nie obliczamy żadnej z nich z rzeczywistego stanu atmosfery. Wprowadzamy celowo prostszy model papierowy, w którym wszystkie jednostki umowne są identyczne i jawnie określone. Zawartość aktywnej części karty oznaczamy Q, pojemność odniesienia C, zaś względne wypełnienie R=Q/C, gdy C>0. Jeśli wyrażamy udział w procentach, mnożymy przez 100.

Karta może zawierać Q=4 i mieć C=8, co daje udział 1/2. Po zmianie pojemności do C=16 przy tej samej zawartości udział spada do 1/4. Nie oznacza to, że usunięto dwie jednostki zawartości; zmianie uległ tylko mianownik. Dwie karty o różnych Q i C mogą mieć identyczny udział. Uczestnik powinien potrafić nazwać, która własność się zmieniła.

### 1.1 Model umownej tabeli odniesienia

| Stan karty | C |
|---|---:|
| L | 4 |
| M | 8 |
| H | 12 |
| J | 16 |

Wszystkie litery są umownymi etykietami. Porządek tabeli oznacza wyłącznie wzrost pojemności w grze, nie liniową zależność temperatury od pojemności. Nie istnieje przeliczenie na rzeczywiste stopnie, objętości, ciśnienia ani warunki zabiegowe.

Jeśli w papierowym modelu całkowita liczba żetonów T jest znana i ustalona, rozdzielamy ją na aktywną Q i odłożoną Z. Przyjmujemy wyłącznie na potrzeby zadania regułę Q=min(T,C), Z=T−Q. To model algebraiczny zachowania liczby oznaczeń. Nie opisuje pojemności rzeczywistego powietrza, doświadczalnego przebiegu kondensacji, transportu ciepła ani kinetyki przemian. Warto zauważyć różnicę między spadkiem udziału przy stałej zawartości i przeniesieniem części symbolicznego zasobu do osobnego pola.

Nie wolno uśredniać samych udziałów bez określenia celu. Jeżeli dwie nieruchome karty mają pojemności C1,C2 i zawartości Q1,Q2, udział wspólnego rejestru papierowego to (Q1+Q2)/(C1+C2). Jest to średnia udziałów ważona ich pojemnościami. Zwykła średnia udziałów opisuje natomiast dwie karty jako równoważne jednostki bez względu na ich pojemności. Żadna z tych operacji nie jest automatycznie fizycznym opisem zmieszania dwóch porcji powietrza. Nowy stan papierowej karty po połączeniu wymaga jawnego C. Jeśli tego pola brakuje, udział po zmianie stanu pozostaje nieznany.

![Cztery panele: zmiana C przy stałym Q, równy udział przy różnych Q, rozdział Q i Z oraz dwa udziały i wspólny rejestr.](../../materialy/49_1_pojemnosc_i_udzial.svg)

```mermaid
flowchart TD
    A["💧 Model papierowy: Q i C"] --> B["Udział R"]
    A --> C["Zmiana stanu C"]
    C --> D["Stała zawartość albo rozdział Q/Z"]
    B --> E["Średnia kart lub wspólny rejestr"]
    D --> F["Niepełna informacja: brak C lub T"]
    E --> F
```

Alternatywa: najpierw ustalamy aktualną zawartość i pojemność, obliczamy udział. Przy zmianie stanu rozróżniamy zawartość aktywną i całkowitą. Przy dwóch kartach wybieramy rodzaj agregacji; przy braku pola notujemy niepewność.

## 2. Rozwiązany przykład W

Karta W ma T=6. W stanie M pojemność wynosi 8: wszystkie sześć żetonów może znajdować się w aktywnym polu. Zatem Q=6, Z=0, R=6/8=75%. W stanie H pojemność wzrasta do 12. Q pozostaje 6, Z=0, R=50%. W stosunku do poprzedniego stanu udział obniżył się o 25 punktów procentowych, ale liczba żetonów jest identyczna.

Następnie w fikcyjnej karcie zapisano stan L o C=4 i zastosowano regułę rozdzielania. Q=min(6,4)=4, Z=2, R=100%. Suma Q+Z pozostaje równa 6. Wzrost udziału z 50% do 100% nie oznacza zwiększenia całkowitego zasobu. Oznacza, że zmieniło się odniesienie oraz położenie dwóch żetonów między polami. Jeżeli rejestr powróci do stanu H i zakładamy zachowanie T oraz możliwość powrotu odłożonych znaczników zgodnie z tą samą regułą, Q=6, Z=0, R=50%.

Gdyby zewnętrzny rejestr usunął Z podczas stanu L, nowa suma byłaby 4. Powrót do H dałby Q=4, Z=0, R=4/12. Uczestnik nie może odgadnąć ze stanu H, którą historię wybrano. Trzeba wiedzieć, czy T zostało zachowane albo czy odłożona część została usunięta. To ważne w analizie opisów środowiskowych: wyświetlona względna wartość nie zawsze wystarcza do odtworzenia historii jej składników.

## 3. 📝 Stacje oceniane

### A. Stan i względne wypełnienie

| Karta | Stan | Q |
|---|---|---:|
| A1 | M | 4 |
| A2 | H | 4 |
| A3 | L | 2 |
| A4 | J | 8 |
| A5 | H | 9 |
| A6 | M | 6 |

1. Uzupełnij C i udział procentowy dla wszystkich kart.
2. Porównaj A1 z A2. Oblicz zmianę udziału w punktach procentowych i wskaż, która składowa pozostała niezmienna.
3. Znajdź wszystkie karty o udziale 50%. Porównaj ich wartości Q i C, wskazując, czego nie można wywnioskować z samego 50%.
4. Porównaj A5 z A6. Wyjaśnij zgodność lub różnicę udziału oraz zgodność albo różnicę bezwzględnej zawartości.
5. Przygotuj własny przykład dwóch nowych kart o tej samej Q i różnym R, wybierając stany spośród L,M,H,J. Uzasadnij go obliczeniem.
6. Zapisz notatkę, która oddziela aktualną zawartość, pojemność odniesienia i udział. Nie używaj wartości umownych do opisu rzeczywistej wilgotności.

### B. Rozdzielanie pól i historia

Rejestr B rozpoczyna się od T=10. Wersja B1 przechodzi kolejno przez J,H,M,L,H. Po każdej zmianie stosujemy regułę Q=min(T,C), Z=T−Q. Nie dodajemy i nie usuwamy żadnych żetonów. W wersji B2 po trzecim stanie M usuwamy całą odłożoną część Z z katalogu, a następnie przechodzimy przez L i H.

1. Wypełnij tabelę B1: stan, C,T,Q,Z,R dla każdego z pięciu kroków.
2. Wskaż wszystkie kroki, w których R się zmieniło, lecz Q pozostało takie samo. Opisz przyczynę.
3. Wskaż wszystkie kroki, w których udział pozostał 100%, ale zmieniła się Q. Co dzieje się z Z?
4. Rozpisz B2, szczególnie stan po usunięciu Z przy M oraz końcowy H. Oblicz końcowe T,Q,Z,R.
5. Porównaj końcowy stan H obu historii. Wyjaśnij, dlaczego identyczne C nie gwarantuje identycznego wyniku.
6. Załóż, że eksport zawiera tylko stan L i udział 100%, bez T oraz Z. Podaj dwa różne pełne zapisy zgodne z tym eksportem. Wyjaśnij, dlaczego nie wolno wybrać jednego bez dodatkowej informacji.

### C. Dwa rejestry, dwie średnie

Dwie niezależne karty C1 i C2 zachowują własne pojemności.

| Karta | C | Q |
|---|---:|---:|
| C1 | 4 | 4 |
| C2 | 12 | 3 |

1. Oblicz udział każdej karty i zwykłą średnią udziałów.
2. Oblicz udział wspólnego rejestru Q1+Q2 względem C1+C2. Porównaj z odpowiedzią z pytania 1.
3. Powtórz obliczenia dla dwóch nowych kart o równych pojemnościach C3=C4=8 i zawartościach Q3=4, Q4=6. Wyjaśnij, dlaczego oba rodzaje średniej są tutaj zgodne.
4. W fikcyjnym katalogu połączono zasoby C1 i C2 do nowej karty o stanie M. Jej całkowity zasób T wynosi sumę wcześniejszych Q, wcześniejsze Z nie występują. Oblicz Q,Z,R nowej karty.
5. Porównaj nową kartę z udziałem wspólnego rejestru z zadania 2. Co oznacza zmiana odniesienia, a co pozostaje identyczne?
6. Zaproponuj właściwe opisy trzech wyników (zwykłej średniej, wspólnego rejestru i nowej karty), aby osoba czytająca raport nie traktowała ich jako trzech konkurujących odpowiedzi na to samo pytanie.

### D. Nieznana pojemność i identyfikacja opisu

| Karta | Stan | Q | R |
|---|---|---:|---:|
| D1 | M | 6 | ? |
| D2 | ? | 6 | 50% |
| D3 | H | ? | 50% |
| D4 | ? | 4 | ? |
| D5 | L | ? | 100% |

1. Uzupełnij D1 i D2, jeśli udostępniona tabela stanów jest jedyną obowiązującą definicją C.
2. Uzupełnij brakujące Q w D3 i porównaj z D2. Czy oba opisy są zgodne w ramach modelu?
3. Dla D4 wypisz wszystkie dopuszczalne pary (stan,R) zgodne z Q=4, przy tabeli L,M,H,J. Nie wstawiaj domyślnego M.
4. Dla D5 określ Q. Wyjaśnij, dlaczego nie można odtworzyć T ani Z z samego 100% i C.
5. Dodatkowy rejestr E używa tego samego kodu H, ale nie dokumentuje pojemności. Czy wolno automatycznie przyjąć C=12? Wskaż, co trzeba ustalić na temat wersji tabeli.
6. Przygotuj końcowy raport z trzema częściami: wartości wyznaczone, wartości zależne od założeń oraz brakujące metadane. Podaj jeden przykład prawidłowego wyniku i jeden przykład nierozstrzygniętego.

## 4. Infografika i źródła

[Interaktywny H5P](../../h5p/49_1_pojemnosc_i_udzial.h5p) zawiera mapę z czterema hotspotami, cztery ręcznie przeglądane fazy, autorski GIF po 1,8 sekundy na klatkę i trzy pytania z feedbackiem. Jest dostępny odpowiednik tekstowy. Pakiet sprawdzono statycznie, nie zaimportowano do Moodle i nie zweryfikowano renderu. Materiał nie stanowi rzeczywistej procedury pomiarowej.

- NOAA National Weather Service, [Relative humidity](https://forecast.weather.gov/glossary.php?word=relative+humidity), [Dew Point](https://forecast.weather.gov/glossary.php?word=Dew+Point), EN, słownik meteorologiczny, aktualizowany.
- NOAA NCEI, [Relative humidity data type](https://www.ncei.noaa.gov/archive/archive-management-system/OAS/bin/prd/jquery/datatype/details/306), EN, definicja odniesienia do ciśnienia nasycenia; [Saturation vapor pressure](https://www.ncei.noaa.gov/archive/archive-management-system/OAS/bin/prd/jquery/datatype/details/770).
- Met Office - Learn About Weather, Wielka Brytania, [What is humidity?](https://www.youtube.com/watch?v=ZQDcitKup_4), 15.02.2021, EN, podstawowe pojęcia środowiskowe.
- NPTEL, Indie, [Psychrometry – Part 1](https://www.youtube.com/watch?v=es-2LA2bsu4), 27.05.2022, EN, terminologia fizyczna.
- NPTEL, Indie, [Psychrometry – Part 2](https://www.youtube.com/watch?v=ewtFkNDw-5c), 27.05.2022, EN, przykłady akademickie; nie stosujemy ich do warunków zabiegowych.

Zweryfikowano tytuły i publiczne opisy odsyłaczy, nie odtwarzano wideo ani nie potwierdzono indywidualnych licencji i napisów. Nie pobrano z nich treści. Grafiki i animacja są autorskie. Wszystkie zadania można wykonać bez dostępu do filmu. Oddzielny klucz prowadzącego służy wyłącznie do oceny tego zadania, a bank GIFT dotyczy tych samych fikcyjnych modeli. Przed wykorzystaniem konieczna jest recenzja dydaktyczna.

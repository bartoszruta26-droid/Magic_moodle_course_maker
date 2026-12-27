# 2.10. Funkcjonowanie i jakość życia — ćwiczenie formujące: profil i zmienne priorytety

**Samodzielny materiał nieoceniany**, przeznaczony do nauki rozumowania na fikcyjnych danych papierowych. Nie jest narzędziem WHOQOL, testem ICF, skalą medyczną, rejestrem ani instrukcją oceny zdrowia. Nie zawiera danych, stanów, diagnoz, procedur ani zaleceń klinicznych. Wszystkie liczby są abstrakcyjnymi punktami modelu wystawy z ofertami, nie cechami ludzi. Nie obliczamy wskaźnika jakości życia uczestnika. 

## 🎯 Efekt uczenia się

Odróżnisz wielowymiarowy opis opcji od jednego wyniku podsumowującego. Zrozumiesz, że taki sam zestaw danych może dawać różne uporządkowanie, gdy zmieniają się jawnie określone wagi. Rozróżnisz zmianę danych od zmiany preferencji i umiesz zademonstrować, czego brakuje, by wyjaśnić zmianę wyniku. Nie będziesz zastępować własnym wyborem perspektywy drugiej osoby. Nauczysz się rozpoznawać dominację prostą w umownym modelu, a także sytuację, w której żadna opcja nie ma przewagi we wszystkich wymiarach. Wszystkie zadania wykonasz na kartkach bez osobistych deklaracji.

## 📖 Kontekst i teoria

WHO przedstawia w [WHOQOL](https://www.who.int/tools/WHOQOL) jakość życia jako ocenę własnej sytuacji w kontekście wartości, celów i oczekiwań. Jest to pojęcie wielowymiarowe, obejmuje perspektywę osoby. Oddzielny [ICF](https://www.who.int/classifications/international-classification-of-functioning-disability-and-health) stanowi międzynarodowe ramy opisu funkcjonowania, włączając kontekst środowiskowy. Nie są to zamienne konstrukty: relacja o własnym zadowoleniu nie jest tożsama z zapisem wykonania określonego zadania. Nie wyprowadzamy żadnego wyniku klinicznego z przedstawianych tu sztucznych liczb. Karty ćwiczeniowe nie odtwarzają pytań WHOQOL ani kategorii, kodów, skal czy kwalifikatorów ICF.

Tytułowe funkcjonowanie i jakość życia są punktem wyjścia do bezpiecznego ćwiczenia: porównywania wielu aspektów oferty przy zmiennych priorytetach. W szczególności nie twierdzimy, że jakość życia jest prostą sumą przypisanych z zewnątrz punktów. Przeciwnie: model ilustruje, jak wiele informacji ginie po przyjęciu zbyt prostego podsumowania i jak rezultat zależy od umownej reguły. Rzetelny opis zachowuje opisy składowych, wersję założenia i znaczenie braków. Wynik może dotyczyć opcji w fikcyjnym modelu, a nie wartości osoby.

Pracujemy na ofertach biblioteki: A — punkty dostępności opisów, B — punkty liczby wariantów tematycznych; oba to fikcyjne jednostki konstrukcyjne. Przyjmujemy, że większa liczba oznacza więcej umownych elementów w danym wymiarze, i że można je sumować wyłącznie dlatego, że twórca modelu tak jawnie założył. Definiujemy sumę ważoną S = wA × A + wB × B. Wagi modelowe są nieujemne i zapisane osobno; mogą sumować się do ustalonej liczby, w naszych prostych przykładach do 4. To konwencja zadania matematycznego, a nie wzór na jakość życia. Nie ma pewności, że analogiczna suma ma sens dla rzeczywistych wielkości porządkowych, różnie zdefiniowanych domen ani osobistych ocen.

| Pojęcie | Znaczenie w modelu | Czego nie oznacza |
|---|---|---|
| Profil (A,B) | dwa odrębne składniki oferty | jeden wynik osoby |
| Wagi (wA,wB) | umowne znaczenie składników w zadaniu | obowiązkowe preferencje człowieka |
| S | rezultat jawnej reguły złożenia | obiektywną miarę jakości życia |
| Dominacja | co najmniej tyle punktów w obu osiach i więcej w jednej | automatyczną decyzję w świecie rzeczywistym |
| Brak | nieznana składowa albo waga | wartość zero |

```mermaid
flowchart TD
 D["Profil oferty A i B"] --> S["Wynik tylko według jawnej reguły"]
 W["Oddzielnie zapisane wagi"] --> S
 S --> P["Porównanie pod tymi samymi wagami"]
 P --> Z["Zmiana wag lub danych: zachowaj wersje"]
 Z --> D
```

Alternatywa: profil i wagi są osobnymi wejściami. Wynik porównuje opcje przy podanej regule. Gdy zmieni się profil albo wagi, zapisujemy obie wersje zamiast przypisywać zmianę automatycznie któremuś składnikowi.

## 🔎 Przykład rozwiązany

Fikcyjna wystawa X ma profil (8,2), Y ma (2,8), Z ma (5,5). Wszystkie oferty dają tę samą zwykłą sumę 10. Ustalono dwa przykładowe zestawy wag P=(3,1), Q=(1,3), trzeci zestaw R=(2,2). W P dostępność opisów otrzymuje większą umowną wagę niż liczba wariantów, w Q odwrotnie.

| Oferta | A | B | P | Q | R |
|---|---:|---:|---:|---:|---:|
| X | 8 | 2 | 26 | 14 | 20 |
| Y | 2 | 8 | 14 | 26 | 20 |
| Z | 5 | 5 | 20 | 20 | 20 |

Krok 1: profile mają identyczną zwykłą sumę, ale różnią się składem. W P wynik X to 3×8+1×2=26, w Q ten sam profil daje 1×8+3×2=14. Wagi zmieniły wynik o 12, choć sama oferta się nie zmieniła. Z pozostaje pośrodku w P i Q; w R wszystkie wyniki są równe. Żadna z trzech ofert nie dominuje prosto pozostałych, bo przewadze w jednym składniku towarzyszy niższy drugi składnik.

Krok 2: dodajemy W=(8,5). W porównaniu z X ma identyczny A i większy B, zatem W dominuje X w dwuwymiarowym modelu. Przy wagach P, Q i R wynik W nie może być niższy niż X. Gdyby B otrzymało wagę zero, oba dałyby wynik równy. Nie wynika z tego, że w świecie rzeczywistym oferta W byłaby zawsze lepszym wyborem: model pomija inne cechy, koszty, potrzeby i ograniczenia, nie posiada informacji o realnej osobie.

Krok 3: wyjaśnienie neutralne „W umownej tabeli X i Y mają inny profil. Przy P wyżej uporządkowano X; przy Q wyżej Y, bez zmiany profilu”. Unikamy stwierdzenia, że zmieniło się funkcjonowanie, że ktoś zmienił zdolność lub że jakość życia ma określoną wartość liczbową. Zmiana modelowego rankingu nie ustanawia przyczyny. Można otrzymać identyczną różnicę w wyniku przez zmianę danych przy tych samych wagach. Do rozróżnienia potrzebne są zapisy A, B i wersja wag.

## 📝 Stacje A–F

### A. Zachowaj profil

Trzy fikcyjne warianty katalogu mają profile A1=(7,3), A2=(3,7), A3=(6,4). Oblicz zwykłą sumę i obie sumy ważone P=(3,1), Q=(1,3). Który wariant jest najwyżej w P, a który w Q? Czy A3 ma wyższy wynik od A2 przy obu zestawach? Wskaż parę o tej samej sumie i radykalnie innym rozkładzie. Napisz dwa zdania do opisu tabeli: jedno o wyniku zwykłym, drugie o warunkowym uporządkowaniu. Nie nazywaj żadnej oferty obiektywnie najlepszą. Jeśli partner widzi tylko sumę zwykłą, wyjaśnij, czego nie może na jej podstawie poznać.

### B. Zmień wagi, nie dane

Wariant B1=(6,3) i B2=(4,6). Dla wag P=(3,1), Q=(1,3), R=(2,2) oblicz wyniki, zapisz różnice B1−B2 i ułóż ranking. Czy oba warianty zamieniają miejsca? Następnie zaproponuj zestaw wag, przy którym dają ten sam wynik, nie wymagając już sumy wag 4. Podaj prostą proporcję wag i sprawdź rachunek na obu wariantach. Jeżeli B1 w jednej relacji wygrywa, a w drugiej przegrywa, opisz powód bez zmiany liczb wejściowych. Powiedz, co oznacza zachowanie rankingu po przemnożeniu obu wag przez tę samą dodatnią liczbę.

### C. Dominacja i waga zerowa

Oferty C1=(5,4), C2=(5,7), C3=(8,2), C4=(3,3). Które oferty dominują C4? Czy C2 dominuje C1? Porównaj C2 i C3; wskaż przewagę każdego wariantu. Dla wag (4,0) oraz (0,4) oblicz wyniki C1 i C2. Wyjaśnij, czemu przy pierwszych wagach obie one uzyskują remis pomimo różnego profilu. Czy zmiana na (0,4) zmieniła ofertę? Dopisz kontrprzykład do zdania „remis sum znaczy, że oferty są identyczne”. Zadbaj, by użyć wyłącznie abstrakcyjnych punktów.

### D. Co się zmieniło?

Fikcyjna karta D ma w wersji I profil (7,2), wagi (3,1). Wersja II ma (7,2), wagi (1,3). Wersja III ma (6,3), wagi (1,3). Oblicz wartości. Rozdziel zmianę I→II i II→III. Która dotyczy wag, a która danych? Zapisz sposób porównania profilu I z III przy stałych wagach (1,3), a następnie oblicz różnicę. Czy da się z samych trzech wyników, bez profili i wag, odtworzyć jednoznacznie historię? Znajdź dwa własne różne profile dające taki sam wynik przy wagach (1,3). Spróbuj stworzyć tabelę z datą wersji, profilem, wagą i wyliczoną sumą, tak aby odbiorca nie musiał odgadywać, co zmieniono.

### E. Brak danych nie jest zerem

Oferty E1=(5,4), E2=(5,?), E3=(?,4); wagi P=(3,1). W karcie E2 dopuszczalny w tym zadaniu symbol B jest liczbą całkowitą od 0 do 8, lecz nie podano jego wartości. W E3 brakuje A bez wskazanego przedziału. Wyznacz wynik E1, zbiór możliwych wyników E2 i powiedz, czy E2 musi mieć niższy wynik od E1. Czy można obliczyć pojedynczy wynik E3? Zaproponuj zapis, który nie zmienia braku w zero. Następnie policz E2 przy hipotetycznej wartości B=0 oraz przy B=8, oznaczając, że są to wyłącznie warianty modelu. Porównaj te wartości z E1. Nie przedstawiaj przypuszczenia jako pomiaru.

### F. Projekt dwóch opisów zamiast jednej etykiety

Wymyśl cztery warianty fikcyjnej tablicy edukacyjnej z dwiema składowymi: liczba elementów tekstowych i liczba oddzielnych przykładów. Jeden wariant ma obie składowe większe lub równe od drugiego; dwa pozostałe niech będą w relacji wymiany, np. więcej elementów tekstowych za mniej przykładów. Zbuduj tabelę z dwoma zestawami wag i samodzielnie oblicz sumy. Wskaż przypadek remisu, jeżeli istnieje, oraz przynajmniej jedno odwrócenie porządku, jeżeli wagi i profile na to pozwalają. Opracuj neutralne objaśnienie dla osoby, która nie zadecydowała, który aspekt jest dla niej ważniejszy. Nie przypisuj jej domyślnego priorytetu. Zaproponuj możliwość pozostawienia dwóch składowych bez tworzenia sumy. Dopisz, jakie dodatkowe informacje byłyby potrzebne, aby realnie wybrać ofertę, ale nie zbieraj danych ani nie podejmuj decyzji za inną osobę.

## 🎨 Wizualne ćwiczenie i materiały

[Infografika SVG](2_10_praktyka_profil_i_wagi.svg) przedstawia te same profile X/Y i dwie różne reguły P/Q. [H5P](../h5p/2_10_praktyka_profil_i_wagi.h5p) pozwala otworzyć cztery punkty opisujące dane, wagi, obliczenie i warunkowe porównanie. Cztery fazy można przeglądać statycznie, GIF odsłania etapy jednokrotnie, dwa pytania zawierają odpowiedzi zwrotne. Alternatywa: użyj tabeli X/Y/Z i własnych obliczeń A–F; nie ma obowiązku odtwarzania grafiki ani limitu szybkości. Zgodność potwierdzono statycznie, nie importowano do Moodle. [Klucz](2_10_praktyka_profil_i_wagi_klucz.md) i [Samosprawdzenie](2_10_praktyka_profil_i_wagi_samosprawdzenie.gift) stanowią odrębne ćwiczenia.

## Źródła i multimedia

- WHO, [WHOQOL — Measuring Quality of Life](https://www.who.int/tools/WHOQOL), oficjalna definicja i kontekst wielowymiarowy EN; nie kopiujemy narzędzia ani nie używamy go do punktacji.
- WHO, [International Classification of Functioning, Disability and Health](https://www.who.int/classifications/international-classification-of-functioning-disability-and-health), rama terminologiczna EN; nie odtwarzamy klinicznych kwalifikatorów.
- OECD, [Tutorial — Your Index for a Better Life](https://www.youtube.com/watch?v=OvP7_Vo4eoI), EN, 15.04.2013; przykład publicznego objaśnienia zmiennej ważności aspektów życia na poziomie innego, makrospołecznego modelu.
- OECD, [Your Better Life Index Tutorial](https://www.youtube.com/watch?v=655JXEsYL_E), EN, 15.04.2013; inny opis tego samego projektu, nie niezależny dowód.
- Moritz Stefaner, [OECD Better Life Index: Design Variations](https://vimeo.com/24609043), opis EN, data niepotwierdzona, wizualizacja wieloskładnikowych informacji, uwaga na zachowanie profilu.
- Avaliação Fisioterapêutica / UFES, [Quality of Life Assessment Instrument — WHOQOL BREF](https://www.youtube.com/watch?v=5qkYJaCvlmM), 22.07.2025, tytuł/opis EN, autorstwo brazylijskie, języka nagrania nie potwierdzono. Odsyłacz do kontekstu pojęciowego, nie instrukcja stosowania.

Sprawdzono publiczne metadane odsyłaczy 27.12.2026; nie odtwarzano materiałów ani nie potwierdzono licencji pozwalających na kopiowanie. Nie wykorzystujemy nagrań, formularzy, muzyki ani obcych ilustracji. Grafika i animacja są autorskie.

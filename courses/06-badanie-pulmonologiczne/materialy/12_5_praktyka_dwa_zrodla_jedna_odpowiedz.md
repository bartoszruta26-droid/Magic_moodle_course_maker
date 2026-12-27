# 12.5. Dwa źródła, jedna odpowiedź — praktyka projektowania odwołań między reprezentacjami

**Badanie pulmonologiczne, moduł 12, temat 12.5.** Niezależny materiał do samodzielnej, nieocenianej nauki, bez progu zaliczenia. Powiązanie programowe: przygotowanie zrozumiałego materiału edukacyjnego i krytyczna analiza jego struktury. Wszystkie dane to fikcyjne, predefiniowane karty papierowej wystawy kształtów. Nie są to dane medyczne, wyniki badań, ilustracje medyczne, materiały dotyczące terapii ani instrukcje dla pacjentów. Nie oceniamy ludzi, uwagi, pamięci lub wyników uczenia się. Nie wykonujemy eksperymentów ani pomiarów. Analizujemy wyłącznie warunki logiczne i jawne relacje pomiędzy reprezentacjami.

## 🎯 Cele i instrukcja

Po ćwiczeniu potrafisz określić, czy odpowiedź na konkretne pytanie znajduje się w jednej reprezentacji, czy wymaga połączenia dwóch lub większej liczby reprezentacji; odróżnić tę konieczność od ich fizycznego umieszczenia na osobnych kartach, od informacji alternatywnej i od braku jawnego powiązania. Umiesz zachować sens informacji podczas układania karty zintegrowanej oraz wskazać, w którym miejscu błędna integracja zmieniłaby znaczenie. Nie wnioskujesz o łatwości pracy, uwadze lub skuteczności samego układu na podstawie zliczonych odwołań.

Plan 155 minut: 20 minut teorii, 15 minut rozwiązany przykład, pięć stacji odpowiednio 20, 20, 25, 25 i 20 minut, 10 minut samosprawdzenia. Przygotuj papier i ołówek. Wszystkie tabele i symbole są dostępne w tekście; nie potrzeba programu, plików zewnętrznych, rzeczywistych wystaw ani informacji o osobach. Zapisuj dokładne identyfikatory źródeł i odpowiedzi. Po zakończeniu zajrzyj do osobnego klucza.

## 📚 Pojęcia: treść, relacja i miejsce

W badaniach nad projektowaniem instrukcji pojęcie split-attention effect odnosi się do sytuacji, w której informacje potrzebne do wykonania zadania są przedstawione oddzielnie i trzeba je zestawić. Klasyczne prace Chandlera i Swellera analizowały między innymi formaty instrukcji, w których oddzielne reprezentacje wzajemnie się uzupełniają. Wyniki badań dotyczą określonych warunków i zadań, nie są prawem gwarantującym, że każda forma zintegrowana w każdych warunkach poprawi uczenie. W tym ćwiczeniu realizujemy węższą, sprawdzalną operację: opisujemy, której informacji wymaga rozwiązanie danego pytania i w której fizycznej karcie została umieszczona. Nie mierzymy uwagi ani obciążenia poznawczego.

Rozróżniamy trzy niezależne warstwy. Warstwa treści to poszczególne fakty, takie jak nazwa oznaczona literą A, znak trójkąta i liczba w legendzie. Warstwa relacji mówi, jak połączyć fakty: identifier K2 oznaczony na schemacie odpowiada K2 w tabeli wartości. Warstwa miejsca informuje, czy fakty oraz relacja znajdują się na jednej stronie papieru czy na kilku stronach. Przeniesienie informacji na tę samą stronę nie zmienia automatycznie relacji. Usunięcie nazwy K2 może natomiast zniszczyć powiązanie nawet w sytuacji, gdy oba fakty są już obok siebie.

W zadaniu używamy rozróżnienia „wymagane zestawienie” oraz „alternatywny odczyt”. Wymagane zestawienie oznacza, że do odpowiedzi potrzebne są informacje z obu reprezentacji. Jeśli na jednej karcie zapisano kształt, a na drugiej opis materialnej kategorii tego kształtu z jawnie wspólnym kluczem, to odpowiedź o kategorii danego kształtu wymaga odczytania relacji. Alternatywny odczyt oznacza, że jedna kompletna reprezentacja jest wystarczająca, a druga zawiera równoważny opis dla pytania. Nie uznajemy alternatywnej reprezentacji za zbędną samą w sobie, ponieważ może mieć ważny sens dostępnościowy albo być potrzebna do innego pytania. Nie przenosimy propozycji usuwania informacji na rzeczywisty materiał dla pacjenta.

Naszą umowną miarą dokumentacyjną jest liczba różnych fizycznych kart potrzebnych do odczytu konkretnej odpowiedzi, jeżeli treść i powiązanie są jednoznaczne. Oznaczymy ją P dla wskazanego zestawu. Minimalny zestaw w sensie zawierania to taki, z którego nie można usunąć żadnej karty bez utraty odpowiedzi; dwa takie zestawy mogą mieć różną liczebność. Jeżeli pytamy o najmniejszą możliwą wartość P w całym katalogu, wybieramy najmniejszą liczebność spośród tych zestawów. Nie jest to liczba spojrzeń, przełączeń uwagi, błędów, jednostek pamięci, czas wykonania ani skala obciążenia poznawczego. Nie obserwujemy żadnego człowieka i nie zgadujemy, którą kartę ktoś rzeczywiście przeczytał. P jest właściwością hipotetycznej struktury instrukcji i danego pytania; przy innym pytaniu może być inna, mimo że karty pozostają te same.

## 🧩 Mapa rozumowania

![Schemat pytanie, informacje, relacja między reprezentacjami, położenie fizycznych kart](../assets/12_5_praktyka_dwa_zrodla_jedna_odpowiedz.svg)

*Rysunek 1. Autorski schemat projektowania odwołań w fikcyjnej karcie.*

```mermaid
flowchart TD
 Q["Pytanie"] --> A["Informacja A"]
 Q --> B["Informacja B"]
 A --> R["Jawna relacja identyfikatorów"]
 B --> R
 R --> P["Liczba wymaganych fizycznych kart"]
 P --> W["Opis struktury, nie wynik uczenia"]
```

Alternatywa tekstowa: wyodrębnij wymagane fakty i relację z konkretnego pytania, określ, gdzie każdy jest zapisany, policz liczbę różnych wymaganych kart, a następnie sprawdź, czy przegrupowanie informacji zachowało ich sens. Jeśli brakuje relacji, nie można dopisywać odpowiedzi.

## 🔎 Rozwiązany przykład

Karta A przedstawia schemat trzech figur:

| znak | klucz |
|---|---|
| trójkąt | K1 |
| koło | K2 |
| kwadrat | K3 |

W legendzie B podano K1 = drewno, K2 = papier, K3 = szkło. Są to etykiety fikcyjnych eksponatów, nie rzeczywiste materiały. Pytanie pierwsze brzmi: jaki klucz widnieje przy kole? Odpowiedź K2 wynika z karty A, P = 1. Pytanie drugie: jaką nazwę przypisano kluczowi K2? Odpowiedź „papier” wynika z B, P = 1. Pytanie trzecie: jaką nazwę przypisano kołu? Potrzeba obu reprezentacji, A i B, P = 2. Żadna z tych odpowiedzi nie jest domysłem, ponieważ obie karty używają identycznego klucza K2.

Karta C zapisuje te same dane w trzech wierszach: trójkąt K1 drewno, koło K2 papier, kwadrat K3 szkło. Wszystkie trzy pytania zachowują odpowiedzi, lecz P dla trzeciego spada do 1. Warstwa treści i relacja pozostają takie same. Różni się sposób ich grupowania na kartach. Karta D przedstawia obok siebie figurę koła z K2 i nazwę „papier” bez klucza, a także inne nazwy bez powiązania. Jeśli układ nie określa, że sąsiadujące wpisy tworzą jeden rekord, nie można na jego podstawie potwierdzić relacji. Bliskość fizyczna nie jest dowodem więzi semantycznej.

## ✍️ Stacja 1. Pytanie jednoźródłowe i dwuźródłowe

Karta E1 podaje klucze i umowny kolor znaku: A czerwony, B niebieski, C zielony, D żółty. E2 podaje klucze i nazwy eksponatów: A most, B łuk, C wieża, D brama. E3 podaje kompletne zdanie: „Piktogram B oznacza niebieski znak o nazwie łuk.”

Pytania: jaki kolor ma znak C; jaką nazwę ma D; jak nazywa się żółty znak; jaki kolor ma znak opisany jako łuk? Dla każdego podaj odpowiedź i wszystkie możliwe minimalne zestawy fizycznych kart, które wystarczają do odpowiedzi. Wybierz na przykład E1 tylko dla C i wskaż, w którym pytaniu E3 stanowi pełną alternatywę. Rozróżnij liczbę koniecznych faktów od liczby kart. W ostatnim pytaniu E3 pozwala uzyskać odpowiedź z jednej karty, podobnie jak zintegrowane E1 i E2 pozwalają uzyskać ją po zestawieniu dwóch.

Na marginesie zaproponuj zapis, który nie usuwa E3, mimo że część jego informacji występuje także w pozostałych kartach. Wyjaśnij dlaczego E3 nie bywa potrzebna do wszystkich pytań, ale nie jest pozbawiona funkcji. Nie opisuj rzeczywistej preferencji odbiorcy, której nie zmierzono.

## ✍️ Stacja 2. Identyczność treści, inne położenie

Karta F1 ma dane: P1 okrąg, P2 pięciokąt, P3 prostokąt. Karta F2 ma dane: P1 północ, P2 zachód, P3 wschód. Karta F3 ma dane: P1 numer 10, P2 numer 20, P3 numer 30. Kierunki i liczby są wyłącznie etykietami wystawy.

Odpowiedz na pytania: jaki kształt ma P2; jaki numer ma obiekt opisany jako wschód; jaki numer i kierunek ma okrąg; jaki kierunek i kształt ma obiekt z numerem 20? Dla każdego zapisz konkretne źródła i P. Następnie zaprojektuj kartę zbiorczą F4, zawierającą całą treść F1–F3 w tabeli: jeden wiersz na identyfikator z kolumnami kształt, kierunek, numer. Nie zmieniaj nazw ani wartości. Odpowiedz ponownie na cztery pytania, zapisując liczbę kart potrzebnych w nowym formacie.

Porównaj, w którym pytaniu zmiana fizycznego układu zmniejszyła P o dwa, a w którym nic nie zmieniła. Oblicz sumę wartości P dla wszystkich czterech pytań przed i po przegrupowaniu. Jest to wyłącznie umowna suma czterech osobnych własności, nie śledzenie rzeczywistej sekwencji spojrzeń. Gdyby pytania wykonywano łącznie, posiadanie już otwartych kart mogłoby mieć inne znaczenie, którego w modelu nie opisano.

## ✍️ Stacja 3. Bliskość bez jawnej relacji

W katalogu G karta przedstawia dwa wiersze:

| znak | identyfikator |
|---|---|
| gwiazda | M7 |
| romb | M8 |

Legenda H zawiera dwie nazwy bez identyfikatorów: „atlas”, „mapa”. Nie podano reguły kolejności ani jawnego powiązania. Pytanie „czy gwiazda oznacza atlas” nie ma jednoznacznej odpowiedzi. Wykaż to, przygotowując dwa możliwe zestawienia zgodne z tymi danymi. W pierwszym przypisz atlas gwieździe, mapę rombowi. W drugim przypisz mapę gwieździe, atlas rombowi. Zapisz, że oba respektują wszystkie podane wpisy.

Następnie rozważ kartę H2 z dopisanymi kluczami M7 = mapa, M8 = atlas. Odpowiedz na pytanie o gwiazdę i romb na podstawie tej nowej jawnej specyfikacji. W wariancie G1/H nadal nie ma odpowiedzi, mimo że obydwie karty zostały przepisane na tę samą stronę. Dopiero H2 wnosi brakującą relację. Porównaj zmianę układu fizycznego i zmianę treści. Jeżeli odpowiedź nie jest jednoznacznie ustalona, P nie jest równe zero ani dwa, tylko „nieokreślona dla tej odpowiedzi”. Zero oznaczałoby, że żadna informacja nie jest potrzebna; dwa oznaczałoby, że obie karty wystarczają.

Na końcu sformułuj krótkie zdanie opisujące, w jaki sposób należy oznaczyć nową relację w przegrupowanym materiale. Nie wymyślaj klucza na podstawie powierzchownego podobieństwa figur i nazw.

## ✍️ Stacja 4. Dwie reprezentacje uzupełniające się w jednym pytaniu

W katalogu J karta J1 opisuje figury i kierunki połączeń:

| identyfikator od | identyfikator do |
|---|---|
| L1 | L2 |
| L2 | L3 |
| L3 | L1 |

Karta J2 przypisuje L1 nazwę „wejście”, L2 „przejście”, L3 „wyjście”. To są nazwy fikcyjnych elementów graficznych, a połączenia nie są instrukcją ruchu ani planem działania. Karta J3 zawiera pełny opis słowny pierwszej relacji: „Wejście łączy się z przejściem.” Pytania: dokąd łączy się L2; jak nazywa się L2; jak nazywa się element, do którego łączy się przejście; dokąd w zapisie nazwanym łączy się wejście?

Podaj odpowiedzi i minimalne zestawy kart. J3 nie wystarcza do odpowiedzi na pytanie o przejście, ale wystarcza do ostatniego. W nowej wersji J4 sporządź tabelę wszystkich trzech połączeń, mając w każdym wierszu ID i nazwę początku oraz ID i nazwę końca. Każdy fakt i każda relacja musi być zachowana. Porównaj liczbę wymaganych kart każdej z odpowiedzi. Pokaż, jak zmieniłby się wniosek, gdyby błędnie w jednym wierszu J4 wstawiono nazwę innego końca, mimo że identyfikatory nadal są poprawne. Zapisz kontrolę zgodności nazw i ID na podstawie J2. Nie wnioskuj o rzeczywistej zdolności rozumienia map ani poruszania się.

## ✍️ Stacja 5. Zintegrowana karta i równoważne tekstowe odczytanie

Katalog K zawiera kartę wizualną K1, w której symbol A ma dwa punkty, B cztery punkty, C sześć punktów. K2 jest tabelą opisów: A „mały wzór”, B „średni wzór”, C „duży wzór”. K3 przedstawia pełny opis tekstowy: „A, mały wzór, dwa punkty; B, średni wzór, cztery punkty; C, duży wzór, sześć punktów.” Nie oceniamy rzeczywistych rozmiarów ani jakości karty.

Pytanie pierwsze: jaka jest liczba punktów wzoru opisanego jako średni? Pytanie drugie: która litera ma sześć punktów? Pytanie trzecie: jaki opis ma A? Zaznacz wszystkie minimalne zestawy wystarczające do odpowiedzi, przy założeniu pełnej dostępności trzech kart. Następnie wyobraź sobie wariant katalogu, w którym K1 jest niedostępna, ale K2 i K3 są obecne. Czy odpowiedzi pozostają ustalone? To sprawdzenie logiczne kompletności reprezentacji tekstowej, nie ocena dostępności dla prawdziwego odbiorcy.

W drugim fikcyjnym wariancie K3 jest niepełna: nie zawiera liczby punktów przy B. K1 nadal jest niedostępna. Ustal, na które pytania można odpowiedzieć, a na które nie można. Nie usuwaj informacji o B, której rzeczywiście brakuje, z pozostałych pytań. Na koniec napisz dwa akapity: pierwszy opisuje redukcję konieczności zestawiania reprezentacji przy kompletnej K3; drugi wyjaśnia, dlaczego kompletność wersji równoważnej i jawne relacje są warunkami tego wniosku. Nie dodawaj twierdzenia, że któremukolwiek odbiorcy faktycznie poprawiło się rozumienie materiału.

## 🖥️ Materiał interaktywny i źródła

[H5P](../h5p/12_5_praktyka_dwa_zrodla_jedna_odpowiedz.h5p): cztery pola z hotspotami, cztery fazy suwaka, autorski czteroklatkowy GIF odtwarzany jednokrotnie, trzy pytania z feedbackiem. Pełna alternatywa tekstowa jest w pliku i powyżej, nie trzeba oglądać animacji. Sprawdzono statycznie zgodność z lokalnym wzorcem, bez renderu lub importu do Moodle. [Osobny klucz](12_5_praktyka_dwa_zrodla_jedna_odpowiedz_klucz.md), [12 pytań samosprawdzenia GIFT](12_5_praktyka_dwa_zrodla_jedna_odpowiedz.gift), statyczna kontrola bloków bez importu.

- Paul Chandler, John Sweller, [Cognitive Load Theory and the Format of Instruction](https://www.tandfonline.com/doi/abs/10.1207/s1532690xci0804_2), Cognition and Instruction, 1991, EN, Australia. Badanie formatu instrukcji; nie przenosimy procedur.
- Paul Chandler, John Sweller, [The Split-Attention Effect as a Factor in the Design of Instruction](https://bpspsychub.onlinelibrary.wiley.com/doi/10.1111/j.2044-8279.1992.tb01017.x), British Journal of Educational Psychology, 1992, EN. Wyniki dotyczą konkretnych warunków i nie dowodzą efektu w naszych fikcyjnych tabelach. Wszystkie przykłady są autorskie.

Publiczne media, zweryfikowane metadane 27.12.2026 bez odtwarzania: odsyłamy wyłącznie do źródeł terminologii, nie pobieramy ani nie odtwarzamy nagrań w pakiecie. Licencje audiowizualne i zgody na reprodukcję niepotwierdzone.

- [Cognitive Load Theory: Practical Applications](https://www.lboro.ac.uk/services/lumen/professional-development/clt-practical-applications/), Loughborough University, UK, Ollie Lovell, EN, publikacja wideo około 2022.
- [Avoid the Split-Attention Effect during worked examples](https://www.youtube.com/watch?v=6cQdtmd5Sdo), Craig Barton / Tips for Teachers, EN, około 2022, materiał popularnodydaktyczny, nie eksperyment z naszymi kartami.
- [Atención y Memoria en Presentaciones](https://www.uclm.es/conocimiento/cursos/curso-docencia-online/bloque-2/item-12?id_peticion=%7B1A0126A4-5634-4455-A340-B36373CF8431%7D&sc_lang=es), Universidad de Castilla-La Mancha, Hiszpania, ES, około 2020, indywidualny autor niepotwierdzony. Dotyczy szerszych pojęć uwagi, nie bezpośrednio naszych wskaźników dokumentacyjnych.

Nie wykorzystano zewnętrznych grafik, audio lub wideo. Autorskie tabele i grafiki przedstawiają wyłącznie fikcyjne pomoce do rozumowania o strukturze informacji. Materiał do recenzji dydaktycznej.

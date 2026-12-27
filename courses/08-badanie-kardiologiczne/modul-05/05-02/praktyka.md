# Praktyka 5.2 – interpretacja rozbieżnych danych

[Wykład](rozdzial.md) · [H5P](synteza.h5p) · [Kryteria prowadzącego](prowadzacy.md)

## Stacja A. Dane sprzed i po

W fikcyjnym zestawie raporty A, B i C opisują różne zdarzenia. A podaje datę obserwacji, B datę wydruku, C nie ma żadnej daty. Uczestnik rozpisuje oś czasu, na której miejsca niepotwierdzone pozostają puste. Nie ustala kolejności B i C na podstawie kolejności kart. Następnie tworzy krótkie podsumowanie: „Raport A dotyczy określonej daty obserwacji; czas uzyskania wyniku B nie jest znany”. To zdanie chroni przed nieuprawnionym wnioskiem o zmianie stanu.

## Stacja B. Sześć kart decyzyjnych

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| KS1 | W dwóch raportach wynik oznaczony jest taką samą nazwą, różnymi jednostkami. | Zachować jednostki i wyjaśnić metodę; bez automatycznego porównania. |
| KS2 | Zapis EKG kończy się adnotacją o ograniczonej jakości. | Zachować adnotację; nie interpretować niedostępnych fragmentów. |
| KS3 | Wynik wstępny i końcowy różnią się opisem. | Ustalić wersje i daty, przekazać różnicę właściwemu zespołowi. |
| KS4 | Fikcyjna karta bez informacji o objawach. | Oznaczyć brak; nie wpisywać „bez objawów”. |
| KS5 | Porównanie pojedynczego wyniku z zakresem innego laboratorium. | Nie przenosić automatycznie zakresu; odczytać właściwy raport. |
| KS6 | Symulowany opis nagłego ciężkiego pogorszenia mimo wcześniejszego uspokajającego wyniku. | W sytuacji rzeczywistej wezwać natychmiastową pomoc; dawny wynik nie wyklucza nowego zagrożenia. |

## Stacja C. Rachunek dokumentacyjny

W 40 umownych kartach 26 ma datę obserwacji, 25 metodę, 20 obie informacje. Obie: 20/40 = 50%. Co najmniej jedna: 26 + 25 − 20 = 31/40 = 77,5%. Braki obu: 9/40 = 22,5%. Jest to kompletność dokumentacji, nie miara czułości badania ani częstość choroby. Wykonaj rachunek ponownie dla zestawu 20 kart, z czego 12 ma datę, 8 metodę, a 5 oba pola. Odpowiedź: 5/20 = 25%, co najmniej jedna 15/20 = 75%, obie nieobecne w 5 kartach.

H5P zawiera mapę czterech warstw informacji i trzy pytania; tekstowa alternatywa powyżej.


## Stacja D. Dwa zbiory o różnej częstości stanu Q

W dwóch wymyślonych zbiorach po 1000 kart założono identyczną czułość 80% i swoistość 90%. W pierwszym Q występuje w 100 kartach, w drugim w 500. Liczby są wybrane do rachunku i nie opisują żadnej choroby.

| Zbiór | Prawdziwie dodatnie | Fałszywie ujemne | Fałszywie dodatnie | Prawdziwie ujemne |
|---|---:|---:|---:|---:|
| A | 80 | 20 | 90 | 810 |
| B | 400 | 100 | 50 | 450 |

Dla A: PPV = 80/170 ≈ 47,1%, NPV = 810/830 ≈ 97,6%. Dla B: PPV = 400/450 ≈ 88,9%, NPV = 450/550 ≈ 81,8%. Czułość i swoistość pozostają w modelu takie same, ponieważ zostały tak założone. Uczestnik wyjaśnia, dlaczego zmiana wartości predykcyjnej nie oznacza samoczynnie zmiany technicznych właściwości testu. W badaniach rzeczywistych założenie stałości czułości i swoistości może nie być spełnione.

## Stacja E. Sześć kart o zakresie wniosku

| Karta | Dane modelowe | Właściwe rozwiązanie |
|---|---|---|
| KS7 | Podano 80 poprawnych dodatnich wyników bez liczby osób z Q. | Nie liczyć czułości bez mianownika. |
| KS8 | Dwa testy są porównywane bez uznanego standardu odniesienia. | Odróżnić zgodność metod od trafności diagnostycznej. |
| KS9 | Publikacja wykluczyła osoby bez jednoznacznego wyniku. | Sprawdzić przepływ i możliwe ograniczenie wniosków. |
| KS10 | Zbiór A ma niską częstość Q, B wyższą. | Nie przenosić PPV między zbiorami. |
| KS11 | Modelowy wynik przedstawiono jako osobistą prognozę. | Cofnąć twierdzenie; dane są fikcyjne. |
| KS12 | Opisano nagłe ciężkie pogorszenie przed kolejnym testem. | W sytuacji rzeczywistej natychmiast wezwać właściwą pomoc 112/999. |

## Stacja F. Metryka porównania

Na karcie badania wypisz: badana populacja, standard odniesienia, definicja wyniku dodatniego, liczba jednoznacznych wyników i brakujące dane. Następnie odróżnij prawdopodobieństwo przypisane grupie od indywidualnej oceny klinicznej. W pracy na źródłach sprawdzamy, czy opis badania odpowiada na postawione pytanie. Nie dobieramy testów klinicznych dla rzeczywistego pacjenta i nie ustalamy progów decyzyjnych.

## Stacja G. Dwie tablice o jednakowej zgodności ogólnej

Porównujemy dwa fikcyjne warianty testu T z metodą R, która **nie** jest standardem ustalenia stanu Q. Dla każdej tablicy jest 100 kart, R+ = 20 i R− = 80.

| Wariant | T+ R+ | T− R+ | T+ R− | T− R− |
|---|---:|---:|---:|---:|
| A | 15 | 5 | 5 | 75 |
| B | 10 | 10 | 0 | 80 |

W A: PPA = 15/20 = 75%, NPA = 75/80 = 93,75%, zgodność ogólna = 90/100 = 90%. W B: PPA = 10/20 = 50%, NPA = 80/80 = 100%, zgodność ogólna także 90%. Ten sam wskaźnik ogólny nie uzasadnia wniosku, że rozkład zgodności jest identyczny. Ponieważ R nie rozstrzyga stanu Q, żaden z tych rachunków sam w sobie nie ujawnia trafności diagnostycznej. Nie wyliczamy z nich prawdopodobieństwa konkretnej choroby. W rzeczywistej publikacji ocena wymaga ponadto informacji o niepewności i doborze populacji.

## Stacja H. Sześć kart decyzji o zgodności

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| KS13 | Dwie metody zgodne w 90% kart, bez standardu odniesienia. | Nie nazywać zgodności dokładnością diagnostyczną. |
| KS14 | Wariant B ma zgodność ujemną 100%, lecz dodatnią 50%. | Pokazać oba wyniki oraz mianowniki. |
| KS15 | Autor zamienił kierunek porównania T z R na R z T. | Ponownie ustalić właściwy mianownik; opisać kierunek. |
| KS16 | Wynik rozbieżny automatycznie przypisano błędowi T. | Nie rozstrzygać poprawności bez niezależnej informacji. |
| KS17 | W karcie brak opisu metody R. | Odnotować nieznany charakter porównania; nie interpretować jako standardu. |
| KS18 | Zgodność syntetyczna przedstawiona jako wskaźnik ryzyka zawału. | Cofnąć takie twierdzenie; dane nie dotyczą pacjentów ani chorób. |

## Stacja I. Jedno zdanie dla recenzenta

Uczestnik podaje rodzaj miary, jej mianownik i ograniczenie. Przykład: „Warianty mają jednakową ogólną zgodność z metodą R, ale różnią się zgodnością dodatnią i ujemną; nie ustalono trafności względem stanu Q”. W [źródle FDA](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda) (EN, odczyt 27.12.2026) odszukaj część o porównaniach bez standardu odniesienia. Nie kopiujemy tabel źródła; powyżej autorski model liczbowy. Nie stosujemy wskaźników z ćwiczenia jako reguł klinicznych.

## Stacja J. Przepływ danych na fikcyjnych kartach

W umownym badaniu metodologicznym włączono 100 kart. Osiem nie ma wyniku T, sześć ma wynik nierozstrzygający, a dziewięć spośród pozostałych nie posiada wyniku odniesienia R. W modelu te kategorie są rozłączne. Do tablicy dwudzielnej weszło więc 77 kart, a nie 100. Wśród 77 kompletnych par 27 dotyczy kart ze stanem Q według hipotetycznego standardu odniesienia, 50 kart bez Q.

| Wśród 77 kompletnych par | Q obecny | Q nieobecny | Razem |
|---|---:|---:|---:|
| T dodatni | 21 | 5 | 26 |
| T ujemny | 6 | 45 | 51 |

Czułość w podzbiorze = 21/27 ≈ 77,8%, swoistość 45/50 = 90%. W modelu wynik jednoznaczny T jest zapisany dla 86/100 kart, natomiast oba wymagane wyniki występują w 77/100. Uczestnik powinien wyraźnie zapisać ograniczenie: wskaźniki dokładności dotyczą wyłącznie 77 kart z kompletnymi, jednoznacznymi wynikami; nie wiadomo, jak klasyfikowałyby się pozostałe karty. Nie obliczamy parametrów dla całej setki, przypisując pominiętym obserwacjom umowne kategorie. Wszystkie dane są wymyślone i nie dotyczą parametrów kardiologicznych, testów rzeczywistych ani konkretnych grup pacjentów.

~~~mermaid
flowchart TD
 A[100 kart włączonych] --> B[8 bez wyniku T]
 A --> C[6 nierozstrzygających T]
 A --> D[86 z jednoznacznym T]
 D --> E[9 bez wyniku R]
 D --> F[77 kompletnych par]
~~~

Alternatywa: grupa 100 kart dzieli się na osiem bez T, sześć z niejednoznacznym T i 86 z jednoznacznym T. Spośród 86 dziewięć nie zawiera R, więc do tablicy trafia 77. To diagram przepływu danych, nie schemat badania osoby.

## Stacja K. Sześć przypadków kontroli wniosków

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| KS19 | Osiem kart bez T wpisano automatycznie jako wynik ujemny. | Zachować kategorię brak; taka zmiana fałszowałaby tablicę. |
| KS20 | Sześć kart zawiera niejednoznaczny wynik T. | Nie utożsamiać go z niedostarczonym raportem. |
| KS21 | Autor raportu podaje 100 kart jako mianownik czułości. | Wskaźnik modelowy dotyczy 27 kart ze stanem Q w kompletnym podzbiorze. |
| KS22 | W raporcie brakuje wyjaśnienia przyczyn dziewięciu braków R. | Odnotować ograniczenie i nie zgadywać przyczyn. |
| KS23 | Osoby z niepełnymi wynikami wykluczono, po czym ogłoszono pełną reprezentatywność. | Wskazać konieczność oceny selekcji i przenoszalności. |
| KS24 | Wskaźnik modelowy 77,8% uznano za prognozę dla osoby opisującej ból. | Odrzucić taką interpretację; realne zagrożenie wymaga pomocy, nie obliczeń z kursu. |

## Stacja L. Recenzja tabeli i diagramu

Uczestnik otrzymuje anonimową, fikcyjną kopię powyższego zestawu bez sum. Najpierw zapisuje liczebność na wejściu, potem odtwarza rozłączne kategorie i weryfikuje sumy wierszy oraz kolumn. Jeżeli suma jest inna niż liczba kart w danym etapie, nie koryguje danych doborem przypadkowej wartości; zaznacza miejsce rozbieżności. Następnie określa, które pozycje odpowiadają miarom jakości danych, a które dokładności w podzbiorze. W szkoleniowym podsumowaniu wymienia różnicę między brakiem wyniku a wynikiem nierozstrzygającym i ograniczenie zastosowania obliczeń. Źródło ćwiczenia metodologicznego: [STARD](https://equator-network.org/reporting-guidelines/stard/stard-checklist.html), EN, odczyt 27.12.2026. Nie odtwarzamy publikowanych tabel ani rzeczywistych wyników badań.

### Wariant L2. Dwie różne niepewności w jednym sprawozdaniu

W nowym arkuszu przedstawiono raport zbiorczy, w którym 77 kompletnych par pochodzi ze stu kart. W osobnym polu zaznaczono, że oszacowania nie zawierają przedziałów ufności. Te dwa braki mają odmienne znaczenie. Pierwszy dotyczy zakresu analizowanego materiału, drugi niepewności oszacowania. Nawet przy pełnych danych oszacowanie z ograniczonej próby nie byłoby wartością doskonale precyzyjną. Nie wyliczamy tutaj przedziałów, bo celem zadania jest poprawne nazwanie brakującej informacji, a nie wybór metody statystycznej.

Uczestnik przygotowuje recenzję w trzech wierszach: (1) populacja i mianownik, (2) dostępność informacji o niepewności, (3) zakres uogólnienia. Przykład: „Opisano 77 kompletnych par spośród 100 włączonych kart. Nie przedstawiono niepewności oszacowań ani pełnej charakterystyki braków. Wyniki nie uzasadniają uogólnienia na inne populacje”. W drugim wariancie prowadzący podaje identyczną liczbę par, ale informuje, że powody wyłączenia zostały opisane w aneksie. Uczestnik aktualizuje tylko odpowiedni wiersz recenzji, nie poprawia samych wyników i nie deklaruje, że usunięto ryzyko błędu selekcji. Porównaj odpowiedzi: czy każda informacja ma przyporządkowane źródło? Czy zdanie o ograniczeniu jest zrozumiałe bez tabeli? Czy nie pomylono niepewności statystycznej z niekompletnością?

W [STARD, punkty 24 i 26](https://equator-network.org/reporting-guidelines/stard/stard-checklist.html) opis precyzji oraz ograniczeń badania stanowi odrębne zadanie. Ucz się wskazywać te ograniczenia w publikacjach, nie przenosić wartości modelowych na decyzje wobec osób.

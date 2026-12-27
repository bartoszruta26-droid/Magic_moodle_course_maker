# 12.1 — Mozaika i histogram: klucz oraz samokontrola

Rozwiązania odnoszą się wyłącznie do [umownych plansz papierowych](12_1_praktyka_mozaika_i_histogram.md). Nie są metodą oceny obrazów klinicznych ani opisem jakichkolwiek cech biologicznych. Nie używamy rzeczywistych zdjęć, danych lub sprzętu. Oceniając własne rozwiązanie, rozdziel matematyczną liczbę od znaczenia przyjętego dla symbolu. Zwróć również uwagę na zakres, z jakiego pochodzi podsumowanie, i na to, czy zachowano położenie.

## A. Zliczenie a układ lokalny

| Plansza | Pola 0 | Pola 1 | Pola 2 | Razem |
|---|---:|---:|---:|---:|
| R | 4 | 3 | 5 | 12 |
| S | 4 | 3 | 5 | 12 |

Zatem histogramy są zgodne. Rozmieszczenia dwójek w wierszach są różne: R ma w kolejnych wierszach 3, 0, 2 dwójki, natomiast S ma 2, 1, 2. Żadna z tych informacji nie jest zawarta w trzech globalnych licznikach. W szczególności pusty w drugim wierszu zbiór dwójek w R nie wynika z ich całkowitej liczby.

Sprawdzenie par sąsiadujących w R: w pierwszym wierszu dwójki w kolumnach 2, 3 i 4 tworzą pary (2,3) oraz (3,4). W trzecim wierszu dwójki w kolumnach 1 i 2 tworzą jedną parę. W drugim wierszu nie ma dwójek, więc nie powstają pary pionowe. Łącznie R ma trzy pary. W S dwójki znajdują się w pierwszym wierszu w kolumnach 1 i 4, w drugim w kolumnie 3, w trzecim w kolumnach 2 i 4. Żadna z nich nie ma innej dwójki we wspólnej krawędzi. Łącznie S ma zero takich par.

Wspólna krawędź była warunkiem zadania. Gdyby zamiast tego uznać narożnik, niektóre pary S również zostałyby uwzględnione. Oznacza to, że liczba par jest zależna od jawnie zdefiniowanego rodzaju sąsiedztwa. Nie należy przenosić wyniku do innego kryterium połączeń.

Wzorcowy opis: „R i S mają wspólny histogram 4,3,5. R ma trzy pary dwójek ze wspólną krawędzią, S nie ma żadnej według przyjętej definicji”. Zmiana nazw wierszy nie zmienia histogramu, jeżeli żadne pole nie zostało dodane, usunięte ani przekodowane. Wartość liczby nie zależy od tego, czy wiersz nazwano 1 czy A.

## B. Taka sama średnia nie jest takim samym rozkładem

T ma dziewięć jedynek, bez zer i dwójek. Jego histogram wynosi (0,9,0). Suma wszystkich cyfr wynosi 9, więc średnia to 1. U ma cztery zera, jedną jedynkę i cztery dwójki; histogram (4,1,4). Suma cyfr wynosi 0 razy 4 + 1 razy 1 + 2 razy 4 = 9, średnia również wynosi 1.

| Plansza | Histogram | Suma | Średnia |
|---|---|---:|---:|
| T | (0,9,0) | 9 | 1 |
| U | (4,1,4) | 9 | 1 |

Udział dwójek w T wynosi 0/9, natomiast w U 4/9, czyli około 44,4% umownej siatki. W obu planszach średnia 1 jest identyczna, lecz nie odpowiada na pytanie o udział dwójek. W T wszystkie pola mają wartość 1, w U tylko jedno. Sama średnia nie opisuje różnorodności cyfr. Odpowiedź na pytanie o przeciętną wartość może opierać się na jawnie zdefiniowanej średniej, natomiast pytanie o liczność poszczególnych oznaczeń wymaga histogramu albo pełnej tablicy.

Gotowe notatki: „Średnia cyfr T i U wynosi 1” oraz „Rozkład T: 0 zer, 9 jedynek, 0 dwójek; U: 4 zera, 1 jedynka, 4 dwójki”. Druga notatka zawiera więcej informacji o licznościach, ale nadal nie pozwala ustalić miejsca jedynki w U. Zależnie od pytania można wybrać odpowiednią reprezentację, zachowując świadomość informacji, której nie ma.

Nie jest to wezwanie do zastępowania jakiegokolwiek żywego procesu średnią, ani do stosowania tej średniej w praktyce klinicznej.

## C. Legenda a znaczenie cyfr

Na V są cztery zera, dwie jedynki i trzy dwójki. W obu legendach histogram zapisanych cyfr wynosi (4,2,3), ponieważ układ cyfr pozostał niezmieniony. Po przejściu od cyfr do figur:

| Legenda | Kwadraty | Trójkąty | Koła |
|---|---:|---:|---:|
| L1 | 4 | 2 | 3 |
| L2 | 3 | 2 | 4 |

Według L1 koła odpowiadają dwójkom. Znajdują się w wierszu 2 kolumnie 1 oraz w wierszu 3 kolumnach 1 i 2. Według L2 koła odpowiadają zerom: wiersz 1 kolumny 1,2; wiersz 2 kolumna 3; wiersz 3 kolumna 3. Zatem zarówno liczba kół, jak i ich lokalizacja zależą od przyjętej legendy, chociaż pierwotne cyfry są takie same.

Błędna odpowiedź „V się zmieniła, ponieważ liczba kół jest inna” miesza dwie warstwy. Na papierze pozostał ten sam układ znaków. Zmieniło się przypisanie symbolu do znaku. Przy właściwym zapisie należy wskazać, o której reprezentacji mówimy: licznik cyfr czy licznik figur. Jeśli zachodzi potrzeba archiwizacji, oznaczenie wersji legendy powinno pozostać przy tablicy lub przy podsumowaniu.

Wzorcowy komunikat dla odbiorcy: „Histogram cyfr V to (4,2,3); liczba kół wynosi 3 według L1 i 4 według L2”. Nie wystarczy wyliczyć obie liczby bez wskazania, dlaczego są różne. Nie opisują dwóch różnych plansz w zadaniu, lecz dwie konwencje interpretacji tej samej siatki.

## D. Kadrowanie i jawny obszar podsumowania

| Zakres | Pola 0 | Pola 1 | Pola 2 | Razem |
|---|---:|---:|---:|---:|
| Pełny W | 4 | 8 | 4 | 16 |
| Z: wiersze 1–2 | 4 | 0 | 4 | 8 |
| Y: wiersze 3–4 | 0 | 8 | 0 | 8 |

Udział dwójek w pełnej W = 4/16 = 25%. W górnym fragmencie Z = 4/8 = 50%. W dolnym Y = 0/8 = 0%. Różnica udziałów wynika tu wyłącznie z wyboru fragmentu. Przy braku informacji o zakresie ktoś mógłby pomylić opis połowy planszy z opisem całej albo uznać, że różne raporty reprezentują dwie zupełnie inne plansze. Tymczasem mają wspólne źródło W.

Poprawny zapis: „W, górne wiersze 1–2: (4,0,4)” oraz „W, dolne wiersze 3–4: (0,8,0)”. Ponieważ te dwa zakresy są rozłączne i razem obejmują całą planszę, ich histogramy można zsumować: (4,0,4)+(0,8,0)=(4,8,4). Zmiana obszaru nie jest ogólną informacją o zmianie planszy. To opis tego, którą część zachowaliśmy.

Jeżeli Z i Y zachowali częściowo pokrywające się fragmenty, zsumowanie liczników może podwójnie uwzględnić wspólne pola. Przykład: jeśli obie listy zawierają to samo pole W w pierwszym wierszu i pierwszej kolumnie, jego dwójka pojawia się dwukrotnie podczas sumowania. Podwójne zliczenie to cecha wybranego sposobu podsumowania, nie nowy symbol w oryginale. Jeśli dodatkowo istnieją pola nieujęte w żadnym fragmencie, suma nie gwarantuje prawidłowej liczby wszystkich pól. Dlatego jawny opis zakresu jest potrzebny także przy obliczeniach na prostych, małych tablicach.

## E. Uproszczony alfabet a utracone rozróżnienie

Po zamianie 0 i 1 w K oraz 2 w O zarówno plansza A, jak i B przedstawiają się następująco:

| Wiersz | A po zamianie | B po zamianie |
|---|---|---|
| 1 | K K O | K K O |
| 2 | K K O | K K O |

Historia źródła nie jest dostępna z samej tablicy K/O, nawet jeśli znamy dokładną regułę zamiany. Histogram oryginalny obydwu tablic wynosi (2,2,2). Uproszczony histogram to (K:4, O:2). Uporządkowanie zer i jedynek różniło się, a identyczne podsumowania oryginalne także nie zachowywały położenia. Uproszczona tabela zachowuje lokalizację O, więc można na podstawie reguły przypisać tam oryginalną cyfrę 2. Natomiast w każdym z czterech pól K mogło znajdować się 0 lub 1. Nawet przy znajomości pierwotnego histogramu nie wynika stąd konkretne rozmieszczenie.

Uproszczenie wystarcza do odpowiedzi na pytanie „które pola mają O?”, gdzie pytamy właśnie o zapis uproszczony. Nie odpowiada na pytanie „w którym miejscu znajdowały się oryginalne zera?”. Odzyskanie tej informacji wymaga zachowania pierwotnego zapisu lub innego, niezależnego źródła. Nie wystarczy wpisać nowe cyfry według przypuszczeń.

Uwaga: reguła jest wyłącznie zamianą liter w papierowym zadaniu. Nie sugeruje używania jakiegokolwiek progu, sposobu przekształcenia lub metody segmentowania rzeczywistych obrazów.

## F. Znana liczność, nieznane położenie

| Pytanie | J | K | L |
|---|---|---|---|
| Razem zachowane pola | 9 | 9 | 9 jeśli podane trzy liczby są licznikami |
| Udział cyfry 2 | 3/9 | 3/9 | nieustalony bez podpisów liczników |
| Położenie dwójek | pierwszy wiersz | nieustalone | nieustalone |
| Pary ze wspólną krawędzią | 2 | nieustalone | nieustalone |

J zachowuje pełny układ P. K podaje tylko globalne zliczenie i ma zgodną legendę, więc można porównywać liczności z J, ale nie odtworzyć przestrzeni. Q z przykładu pokazuje konkretną alternatywę z tym samym histogramem, lecz innym położeniem. L dodatkowo nie ma legendy ani rozmiaru siatki. Możemy warunkowo zsumować trzy liczniki; nie wiemy jednak, jakie kategorie reprezentują, czy jest to siatka 3×3, 1×9, 9×1 lub inny opis. Nie należy przypisywać dwójkom wartości zero z powodu niewiedzy o położeniu. Zero oznaczałoby konkretny stwierdzony brak, a nie brak informacji.

Komunikat: „Dla K zachowano rozkład o zgodnej legendzie, położenie nieudokumentowane. Dla L zachowano trzy liczby, których znaczenie i obszar siatki wymagają wyjaśnienia”. Od tego rozróżnienia zależy, czy odbiorca potraktuje podsumowanie jako pełny opis, czy jako określony rodzaj informacji.

## ✅ Samoocena

Przy każdym zadaniu wybierz „samodzielnie”, „z kluczem” lub „do powtórzenia”. Sprawdź poprawność obliczeń i precyzję granicy wniosku: A pary i liczności, B średnia i histogram, C legenda, D obszar, E utrata rozróżnienia, F niewiadoma. Nie sumuj odpowiedzi w ocenę. Po korekcie przejdź do [12 pytań](12_1_praktyka_mozaika_i_histogram_samosprawdzenie.md). Recenzja dydaktyczna i render Moodle nie były wykonane.

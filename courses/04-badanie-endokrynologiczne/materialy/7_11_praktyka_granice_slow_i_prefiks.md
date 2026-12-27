# 7.11 | 🎴 Granice słów i własność prefiksowa papierowego słownika

Samodzielna praktyka formująca powiązana z [tematem 7.11](../7_11_bezpieczenstwo_dokumentacja_i_przekazanie_pacjenta.md) wyłącznie w zakresie ogólnej rozumialności informacji: odróżniania całego zapisu od granic jego jednostek. Wszystkie materiały to fikcyjne papierowe paski zawierające tylko litery A i B, które w grze nazywają wymyślone figury. Paski nie przedstawiają dokumentów, identyfikatorów, danych rzeczywistych, opisów medycznych, osób, zabiegów, postępowania w sytuacji nagłej ani komunikacji klinicznej. Nie tworzymy programu, systemu kodowania, zabezpieczenia ani sposobu kompresji plików. Jest to elementarne ćwiczenie logiczne na papierze: kiedy ciąg umownych znaków da się podzielić na dokładnie jedną listę słów.

## 🎯 Cele i organizacja

Po rozwiązaniu stacji odróżnisz równość samych pasków od jednoznaczności ich segmentacji na słowa określone przez jawny słownik. Wykażesz, że relacja prefiksowa dwóch słów występuje wtedy, gdy jedno jest początkiem drugiego; że własność braku prefiksów jest wystarczająca dla jednoznacznego odczytu dowolnego skończonego, poprawnego ciągu, lecz nie jest konieczna. Rozpoznasz przykład słownika bez własności prefiksowej, który mimo tego pozwala jednoznacznie dzielić całość, oraz przykład z rzeczywistą dwuznacznością. Potrafisz odczytać znaczenie sumy Krafta dla zadanych długości, osobno wskazując istnienie możliwego słownika i własność konkretnego zestawu napisów. Odróżnisz poprawny ciąg, niekompletny fragment oraz fragment sprzeczny z ustalonym słownikiem. Nie będziesz dobierać technologii ani oceniać prawdziwych danych.

Przygotuj kartkę i ołówek. Wszystkie słowniki znajdziesz poniżej; nie trzeba odwoływać się do jakichkolwiek realnych skrótów czy systemów. Przeczytaj rozwiązany przykład W, a następnie wykonaj cztery stacje. W każdej zapisuj granice za pomocą pionowej kreski. Po samodzielnej pracy przeczytaj [oddzielny klucz](7_11_praktyka_granice_slow_i_prefiks_klucz.md). [Dwanaście pytań samosprawdzenia](7_11_praktyka_granice_slow_i_prefiks_samosprawdzenie.gift) stanowi pomoc do powtórki, nie bank sprawdzianu. Nie ma punktów, stopni ani zaliczenia.

## 🧠 Od słownika do segmentacji

Wyobraź sobie zabawę z trzema wymyślonymi figurami P,Q,R. Katalog drukarski przypisuje każdej figurze niepuste słowo złożone ze znaków A i B. Na przykład P może otrzymać A, Q może otrzymać BA, R może otrzymać BB. Zamiast pisać nazwy figur osobno, w pewnej papierowej łamigłówce sklejono odpowiadające im słowa bez separatorów. Chodzi o odczyt konkretnej listy symboli na podstawie ustalonego słownika; nie chodzi o zgadywanie znaczenia karty lub celu jej twórcy. Nie zakładamy żadnego rozkładu częstości figur, żadnej metody skracania wiadomości ani przydatności technicznej.

Trzeba rozdzielić trzy pojęcia. Pierwsze: różne figury otrzymują różne słowa. To konieczne, aby pojedyncze słowo nie oznaczało dwóch nazw. Drugie: żadne przypisane słowo nie stanowi początku dłuższego przypisanego słowa. Taki zbiór nazywamy prefiksowym lub bezprefiksowym. Jeśli A jest przypisanym słowem, to w tym samym prefiksowym słowniku nie mogą istnieć AB czy AAA, bo zaczynają się od całego A. Trzecie: dowolne dwie różne skończone listy figur mają różne sklejone paski. Jest to jednoznaczność odczytu pełnego ciągu. Własność pierwsza nie gwarantuje trzeciej. Na przykład P=A, Q=AB, R=BA to trzy odrębne słowa, a pasek ABA może odpowiadać figurze P i następnie R (A|BA), albo Q i następnie P (AB|A). Dwie segmentacje zużywają wszystkie trzy znaki i każda zawiera dokładnie dwie figury. Wskazanie, która została zamierzona, wymaga dodatkowego założenia.

Dlaczego słownik prefiksowy gwarantuje jednoznaczność? Załóżmy, że dwa poprawne podziały mają dawać tę samą taśmę. Jeżeli ich pierwsze słowa są różne, krótsze z tych słów musi być początkiem dłuższego, ponieważ oba zaczynają się w tym samym miejscu. Gdy w słowniku nie ma takiej relacji, pierwsze słowa nie mogą być różne. Po ich odłożeniu argument dotyczy pozostałej części paska. Powtarzając, dostajemy dokładnie ten sam podział. Ten argument wykorzystuje niepuste słowa i pełny, skończony pasek. Nie twierdzimy, że każdy możliwy ciąg A i B da się podzielić poprawnie: może istnieć niedokończona jednostka albo ciąg niepasujący do żadnego słowa.

Własność prefiksowa nie jest warunkiem koniecznym. Rozważmy P=A, Q=AB, R=ABB. A jest początkiem AB i ABB, więc własność prefiksowa nie zachodzi. Jednak żadne z tych słów nie jest końcową częścią innego przypisanego słowa, czyli nie ma relacji właściwego sufiksu. Możemy powtórzyć poprzedni argument od końca paska: jeżeli ostatnie słowa dwóch podziałów są różne, jedno jest końcową częścią drugiego. Jest to niemożliwe. Po odłożeniu identycznych ostatnich słów odtwarzamy wcześniejsze. Zatem słownik {A,AB,ABB} jest jednoznacznie odczytywalny dla pełnych poprawnych pasków, mimo że nie jest prefiksowy. Przy samym czytaniu od lewej nie wolno po zobaczeniu A od razu zakończyć pierwszego słowa; dalsze znaki mogą stanowić jego część. Ten kontrprzykład pokazuje różnicę między możliwością określenia granicy natychmiast od początku i możliwością jednoznacznego podziału całej taśmy.

### 📐 Ograniczenie długości: suma Krafta

W fikcyjnym słowniku A/B każde słowo oznacza ścieżkę w pełnym drzewie dwudzielnym, gdzie wybór A lub B przesuwa o jedną warstwę. W słowniku prefiksowym wybrany koniec ścieżki nie może mieć wśród wybranych innych końców żadnego potomka. Jeżeli najdłuższe słowo ma długość d, całe drzewo na poziomie d ma 2^d możliwych napisów. Słowo o długości l zajmuje 2^(d−l) napisów tego poziomu jako swoich przedłużeń. Przy braku prefiksów obszary przedłużeń są rozłączne. Dzieląc ich sumę przez 2^d, otrzymujemy konieczny warunek: K=Σ 2^(−l_i)≤1. Znane twierdzenie Krafta mówi także, że dla dodatnich całkowitych długości spełniających to ograniczenie istnieje słownik prefiksowy o tych długościach. Twierdzenie Krafta–McMillana daje tę samą konieczną nierówność dla dowolnego słownika jednoznacznie odczytywalnego.

Wniosek wymagający ostrożności: K≤1 jest egzystencjalnym stwierdzeniem o możliwości dobrania pewnego zestawu słów. Nie zapewnia, że dowolny już dany zestaw słów o tych samych długościach ma własność prefiksową ani że jest jednoznaczny. P, Q, R o długościach 1,2,2 mają K=1. Słownik {A,BA,BB} rzeczywiście działa prefiksowo. Zestaw {A,AB,BA} ma identyczną sumę długości w sensie Krafta, ale już wykazaliśmy jego dwuznaczność dla ABA. Informacja o długościach nie zastępuje znajomości samych słów.

![Cztery panele: prefiksowy słownik A/BA/BB; inny słownik daje dwie segmentacje ABA; brak prefiksowości przy jednoznacznym odczycie od końca; suma Krafta jako warunek istnienia, nie gwarancja każdego zestawu](7_11_praktyka_granice_slow_i_prefiks.svg)

```mermaid
flowchart TD
 A["🎴 Ustal słownik papierowych figur"] --> B["Sprawdź relacje prefiksu"]
 B --> C{"Czy słownik jest prefiksowy?"}
 C -->|Tak| D["Pełny poprawny pasek ma najwyżej jeden podział"]
 C -->|Nie| E["Szukaj dowodu jednoznaczności albo dwóch podziałów"]
 E --> F["Własność sufiksowa jest osobnym warunkiem wystarczającym"]
 D --> G["Sprawdź pełność paska i znaczenie słów"]
 F --> G
```

Alternatywa tekstowa: ustal wszystkie słowa i ich przypisania. Brak relacji prefiksowej pozwala stwierdzić jednoznaczność poprawnych pełnych pasków. Jeżeli relacja prefiksowa istnieje, szukaj dalszego uzasadnienia, np. braku właściwych sufiksów, albo skonstruuj dwa poprawne podziały tego samego ciągu. Nierówność długości sprawdzamy osobno. Na końcu rozróżnij pełny pasek, niepełny fragment i brak zgodnego podziału.

## ✅ W. Przykład rozwiązany

Słownik P=A, Q=BA, R=BBA, S=BBB jest prefiksowy: A nie zaczyna żadnego dłuższego słowa, BA nie jest początkiem BBA ani BBB, a dwa pozostałe mają jednakową długość i są różne. Pasek ABABBABBB dzielimy A|BA|BBA|BBB, czyli P,Q,R,S. Każda kreska następuje po pojedynczym przypisanym słowie. Sprawdź sklejenie: A + BA + BBA + BBB daje dziewięć znaków ABABBABBB. Gdy na początku nowego słowa widzimy BB, nie kończymy podziału, ponieważ BB nie jest jeszcze przypisanym słowem; trzeba ustalić kolejny znak A lub B.

Jeżeli pasek skrócono do ABABBABB, poprawnie odczytane całe słowa to A|BA|BBA, a na końcu pozostaje BB. To fragment mogący sugerować późniejsze BBA albo BBB, lecz żadnego z tych słów nie potwierdzono. Pełny pasek ABABBABB nie jest poprawną skończoną listą figur w tym słowniku. Jeśli natomiast przedstawiono go jako urwany fragment dłuższej łamigłówki, można wskazać dwa dopuszczalne dalsze znaki. Stwierdzenie „pasek nie jest kompletny” nie jest w tym przypadku równoznaczne z „podział jest dwuznaczny wśród pełnych poprawnych list”. Brakuje zakończenia ostatniego słowa, lecz granice wcześniejszych słów są wymuszone.

## 🧪 Stacja A. Prefiksy a rzeczywiście dwie segmentacje

| Słownik | P | Q | R |
|---|---|---|---|
| U | A | BA | BB |
| V | A | AB | BA |
| W | AA | AB | B |

A1. Sprawdź relacje prefiksu w trzech wierszach. Dla każdego słownika zapisz właściwe pary, czyli przypadki, w których całe przypisane słowo jest początkiem innego dłuższego słowa. Przy słowniku bez takich par zaznacz brak relacji, nie używaj dla równego słowa relacji właściwego prefiksu.

A2. Podziel pasek ABA według U, V i W. Podaj wszystkie pełne poprawne podziały, a nie tylko pierwszy znaleziony. Przy każdej segmentacji wypisz listę figur. Jeśli pasek nie ma pełnego podziału, wskaż, w którym miejscu zabrakło odpowiedniego słowa. Zestawienie ma pozwalać dostrzec, że ten sam ciąg można różnie odczytywać także wtedy, gdy porównujemy różne słowniki.

A3. Dla V pokaż dokładnie, że dwa podziały ABA dają dwie różne listy o jednakowej liczbie figur. Czy podanie liczby figur równej dwa wystarczy do rozstrzygnięcia tej dwuznaczności? Jaki dodatkowy element prostego opisu słownika musiałby określić twórca konkretnej zagadki, żeby ustalić właściwy podział tego paska?

A4. Weź inny pasek AB i rozważ go według V. W tym przypadku istnieje tylko jeden pełny podział. Wykaż to, sprawdzając krótką alternatywę z początkiem A. Czy jednoznaczność jednego konkretnego paska świadczy o własności całego słownika? Użyj w odpowiedzi ABA jako dowodu przeciwnego.

A5. Według W podziel BAAABB. Zaznacz, gdzie zaczyna się każde słowo, i zapisz listę figur. Potem ułóż dowolny inny pasek z dokładnie trzech figur według W i sprawdź, czy można zapisać ten pasek jako inną pełną listę. Uzasadnienie oprzyj o własność prefiksową z A1, a nie jedynie o brak pomysłu na kontrprzykład.

A6. Napisz dwa zdania do katalogu fikcyjnych figur: jedno o rozróżnialności pojedynczych słów w V, drugie o niejednoznaczności pełnych pasków. Zachowaj różnicę między tymi własnościami. Wymień też jeden konkretny pasek, dla którego dowód niejednoznaczności działa.

## 🧪 Stacja B. Jednoznaczny odczyt mimo prefiksów

Nowy słownik R0 ma P=A, Q=AB, R=ABB. Inny słownik R1 ma P=A, Q=AB, R=BBA, S=BB. Pracujemy na pełnych skończonych paskach, przy słownikach o różnych słowach i znanych przypisaniach.

B1. Wypisz wszystkie pary właściwych prefiksów w R0. Następnie osobno sprawdź wszystkie możliwe pary właściwych sufiksów. Wytłumacz, co zmienia rozpatrzenie końcowej, a nie początkowej części słowa. Nie należy mówić o sufiksie tylko dlatego, że dwa słowa kończą się tą samą pojedynczą literą: musi to być całe przypisane słowo.

B2. Podziel pasek AABABB według R0, rozpoczynając rozumowanie od jego końca. Zapisuj znalezione końcowe słowa w kolejności ich odczytywania od prawej, a na końcu odtwórz prawidłowy porządek figur od lewej. Dlaczego pozostawienie listy w kolejności odczytywania odwróciłoby znaczenie paska?

B3. Wykonaj formalne krótkie uzasadnienie jednoznaczności R0: załóż istnienie dwóch różnych pełnych podziałów, porównaj ich ostatnie słowa, a następnie pokaż, czemu muszą być jednakowe. Wyjaśnij kolejny krok po usunięciu ostatnich słów. W uzasadnieniu użyj faktu, że nie ma słowa będącego właściwym sufiksem innego.

B4. Dla R1 sprawdź relację prefiksu oraz sufiksu. Podziel ABBA na dwa różne pełne sposoby, sprawdzając każde wykorzystane słowo. Następnie przedłuż obie listy tym samym słowem A i otrzymaj wspólny dłuższy pasek ABBAA. Nie poprzestawaj na uznaniu, że sama relacja prefiksu lub sufiksu musi oznaczać niejednoznaczność: tutaj potrzebny jest rzeczywisty kontrprzykład. Wskaż także, dlaczego proponowany podział AB|BA jest niepoprawny w R1.

B5. Słownik R0 gwarantuje jednoznaczność, ale czy gwarantuje, że każdy dwuznakowy pasek ma pełny podział? Sprawdź wszystkie cztery paski AA, AB, BA i BB. Oddziel istniejący pełny podział od sytuacji, w której żadnego nie ma. Zapisz, dlaczego twierdzenie „najwyżej jeden podział” nie oznacza „dokładnie jeden dla każdego ciągu”.

B6. Sformułuj własne dwa wnioski o warunkach wystarczających. Jeden niech dotyczy braku prefiksów, drugi braku sufiksów. Dołącz kontrprzykład R0 wobec zdania „każdy jednoznaczny słownik musi być prefiksowy”. Nie wystarczy wyliczyć kilku poprawnych pasków R0; potrzebne jest uzasadnienie obejmujące wszystkie poprawne skończone paski.

## 🧪 Stacja C. Nierówność długości i granica wnioskowania

Cztery nowe katalogi mają jedynie listę zaplanowanych długości:
| Katalog | Długości |
|---|---|
| C1 | 1,2,2 |
| C2 | 1,2,3,3 |
| C3 | 1,1,2 |
| C4 | 2,2,3 |

C1. Oblicz K dla każdego katalogu. Zapisz ułamki i porównaj sumy z jednością. Pamiętaj, że długość l wnosi 2^(−l), nie samą liczbę l ani odwrotność l. Zaznacz, które listy spełniają warunek możliwości stworzenia pewnego prefiksowego słownika.

C2. Dla C2 narysuj wszystkie osiem możliwych trójznakowych pasków A/B. Zaznacz, które z nich są przedłużeniami słowa A, które BA, które BBA i które BBB. Pokaż, że cztery grupy przedłużeń są rozłączne i razem obejmują cały poziom trzeciej warstwy.

C3. Spróbuj analogicznego rachunku dla C3 do poziomu długości dwa. Dwa słowa długości jeden zużyłyby po dwa przedłużenia; kolejne słowo długości dwa wymaga dodatkowego miejsca. Wyjaśnij sprzeczność, odwołując się do liczby czterech możliwych napisów dwu-literowych. Czy zmiana nazw figur może rozwiązać problem długości?

C4. Zaproponuj prefiksowy słownik dla C4, korzystając z dwóch słów dwuznakowych i jednego trzyznakowego. Wykaż, że żadna para nie jest relacją właściwego prefiksu. Następnie wskaż przynajmniej jedno nieużyte jeszcze końcowe słowo trzyznakowe, które można dodać, nie naruszając własności prefiksowej. Przedłużenia istniejących krótszych słów są niedostępne.

C5. Porównaj konkretne słowniki U i V ze stacji A. Mają takie same długości 1,2,2 i K=1, ale V zawiera dwa pełne podziały ABA. Uzasadnij, czemu nie ma sprzeczności z twierdzeniem Krafta. Podaj różnicę między „istnieje pewien słownik przy tych długościach” a „każdy słownik o tych długościach jest jednoznaczny”.

C6. Zapisz krótkie, poprawne zdanie dla K>1, odwołując się także do twierdzenia Krafta–McMillana. Osobno sformułuj to, co rzeczywiście wynika z K≤1 dla możliwości konstrukcji innego słownika, nie dla konkretnego nieprefiksowego zestawu napisów.

## 🧪 Stacja D. Pełność, brak i jawne granice

Słownik T ma P=A, Q=BA, R=BBA. Jest prefiksowy, ale nie każda ścieżka w tabeli A/B kończy się słowem. Każdy pasek można opisać albo jako skończony pełny zapis, albo jako widoczny fragment od początku dłuższej taśmy. To dwie różne deklaracje.

D1. Rozpatrz pełne paski AABA, BBAA i BB. Zapisz poprawne kompletne podziały lub stwierdź ich brak. W przypadku BB wyjaśnij, czy istnieje możliwe dokończenie. Dla paska AABA policz długość każdego słowa oraz liczbę figur, nie myląc liczby znaków z liczbą słów.

D2. Rozpatrz od początku widoczny fragment ABA BB, w którym odstęp oddziela jedynie dwie części kartki, nie jest logiczną granicą słów. Sklej znaki, wskaż wszystkie pewne pełne słowa i pozostający fragment. Podaj jego możliwe dokończenie. Następnie opisz, co zmieniłoby założenie o pełności fragmentu.

D3. Rozpatrz pasek ABBBA, zaczynając od jego początku. Po zakończeniu pewnego słowa wskaż, dlaczego pozostały początek nie jest ani pełnym słowem, ani początkiem jakiegokolwiek przypisanego słowa T. Wyjaśnij, czemu w tym przypadku dopisanie dalszych znaków na końcu nie wystarcza do otrzymania zgodnego podziału.

D4. W nieprefiksowym V (P=A,Q=AB,R=BA) jawna kreska w A|BA albo AB|A wskazuje różne listy figur. Zapisz obie interpretacje. Jeżeli taśma była wcześniej pozbawiona kreski, czy dodanie jednej z nich bez informacji od autora jest odtworzeniem obserwowanej granicy? Nazwij je proponowanym rozwiązaniem, nie potwierdzonym faktem.

D5. Załóż, że dwa przypisania w pomocniczym słowniku mają identyczne słowo A, ale różne nazwy P i Q. Zbadaj pasek A|BA z jawnym separatorem przy założeniu, że BA oznacza R. Czy jawne granice wystarczą do określenia listy nazw? Uzasadnij, które pojęcie z początku ćwiczenia zostało naruszone, mimo że segmentacja na słowa jest jednoznaczna.

D6. Sporządź tekstowy podpis trzech sytuacji: pełny poprawny pasek AABA w T, niepełny BB, sprzeczny początek BBB. Podaj zakres stwierdzenia, pewne słowa, miejsce nieznanej granicy oraz dozwolone wnioski. Nie wstawiaj dowolnych brakujących znaków i nie przechodź z abstrakcyjnej łamigłówki do procedur dotyczących rzeczywistych dokumentów.

## 🎬 H5P i źródła

[Pakiet H5P](../h5p/7_11_praktyka_granice_slow_i_prefiks.h5p) zawiera mapę czterech hotspotów, suwak czterech etapów, oryginalną niemą animację GIF 300×160 (cztery klatki po 1,8 sekundy, bez pętli), opis tekstowy i trzy pytania z feedback. Użytkownik może odsłonić przykład prefiksowy, dwuznaczny pasek ABA, jednoznaczny słownik sufiksowy oraz porównanie sum Krafta; można pracować także wyłącznie na nieruchomej planszy i tekście. To pakiet treści zgodny z lokalnym wzorcem, statycznie zweryfikowany; nie importowano go i nie testowano jego renderu ani obsługi klawiaturą w Moodle.

- [MIT OpenCourseWare, Information Theory, course notes, rozdział 6](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/5d8f16adc3385c9ff2975b121bd620e4_MIT6_441S16_course_notes.pdf), EN, 2016, matematyczne rozróżnienie prefiksów, sufiksów i pełnej jednoznaczności.
- [Uniwersytet Jagielloński, Kodowanie i entropia](https://ww2.ii.uj.edu.pl/~smieja/teaching/ti/2.pdf), PL, publiczne notatki akademickie, nierówność Krafta i interpretacja drzewa; dokładna data edycji niepodana.
- [Universidad Autónoma de Madrid, Fernando Chamizo, Resumen 4](https://matematicas.uam.es/~fernando.chamizo/asignaturas/model1415/resum04.pdf), ES, materiały 2014/2015, argument dotyczący długości i rozłącznych przedłużeń.

Publiczne multimedia (metadane, bez odtwarzania i kopiowania, brak potwierdzenia licencji do ponownego użycia):
1. Robert Bamler, University of Tübingen, [Neural Compression — Lecture 01.2 — Symbol Codes](https://www.youtube.com/watch?v=P2oC89i49kY), EN, 2023, fragment 8:42 o jednoznaczności i prefiksach; deklarowana CC BY-NC-SA 3.0, tutaj wyłącznie link, nie omawiamy kompresji.
2. NPTEL, [Block to Variable Length Coding I: Prefix-free code](https://nptel.ac.in/courses/117104129/lesson/106541), EN, data niepodana, publiczna lekcja z omówieniem warunku prefiksowego i Krafta.
3. JfS Information-Channel, [Desigualdad de Kraft: Códigos de Prefijo Libre](https://www.youtube.com/watch?v=CoVX70iQFc4), ES, 22.04.2020, pomocnicze omówienie nierówności; autor kanału, licencja niepotwierdzona.
4. Charles Alexandre Bédard, [AIT 3 – Kraft’s inequality, prefix codes](https://www.youtube.com/watch?v=JmUPHIDP2z8), EN, 30.04.2025, matematyczny materiał uzupełniający; licencja niepotwierdzona.

Wszystkie diagramy i przykłady są oryginalne. Nie pobierano nagrań, nie wytwarzano systemów kodowania dla realnych wiadomości i nie wykorzystano żadnych danych rzeczywistych.

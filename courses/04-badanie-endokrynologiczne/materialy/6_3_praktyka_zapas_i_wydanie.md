# 6.3 | Zapas, wytwarzanie i wydanie: dwie różne historie tej samej liczby 📦

**Ćwiczenie formujące, bez oceniania**, samodzielna praktyka pojęciowa do modułu 6.3. Materiał nie jest częścią badania tarczycy ani instrukcją rozpoznawania przyczyn choroby. Wszystkie dane, jednostki, obiekty i reguły dotyczą fikcyjnej drukarni katalogu wystawy. Nie reprezentują organizmu, pacjenta, preparatu leczniczego, stężeń, zakresów referencyjnych ani parametrów klinicznych. Nie wolno przenosić wyniku z papieru do opieki zdrowotnej.

## 🎯 Cel i organizacja

Wprowadzenie do fizjologii tarczycy odróżnia wytwarzanie hormonów od przechowywania i uwalniania wcześniej wytworzonego materiału. To ważne rozróżnienie pojęciowe, ponieważ procesy nie są tożsame. Wyjaśnia je rozdział OpenStax [Endocrine Glands](https://openstax.org/books/biology/pages/37-5-endocrine-glands) oraz opracowanie [Thyroid Hormone Synthesis and Secretion](https://www.ncbi.nlm.nih.gov/books/NBK285550/) w Endotext. Nie uczymy tutaj rozpoznawania rzeczywistych mechanizmów na podstawie objawów ani wyników. Ćwiczymy wyłącznie czytanie zapisu, w którym odrębne przepływy mają jawnie przypisane znaczenia.

Po zakończeniu potrafisz:
- rozróżnić stan magazynu na granicy rundy od liczby wyprodukowanych i wydanych egzemplarzy w trakcie rundy;
- zauważyć, kiedy dwa różne przebiegi dają to samo wydanie, a kiedy jednakowy stan końcowy maskuje różnicę aktywności;
- sprawdzić, czy zestaw liczb spełnia przyjętą zasadę zachowania egzemplarzy;
- skonstruować dwa dopuszczalne zapisy dla niepełnego zestawienia zamiast nadawać brakującej liczbie domyślną wartość;
- rozdzielić wydanie z magazynu od przekazania kompletnego dokumentu do odbiorcy, posługując się identyfikatorem rundy i miejsca;
- sformułować zdanie o ograniczeniu danych tak, aby koleżanka lub kolega mogli odtworzyć argument bez zgadywania.

Przygotuj kartkę, ołówek i kilka papierowych kwadratów. Możesz całkowicie zrezygnować z wykorzystania kwadratów i zapisywać wyłącznie liczby. Najpierw obejrzyj mapę, następnie rozwiąż przykład i pięć stacji. Klucz znajduje się w oddzielnym pliku. Nie traktuj liczby poprawnych odpowiedzi jako oceny kompetencji klinicznych.

## 📚 Słownik modelu

Jest tylko magazyn oznaczony M, drukarnia D i stolik odbioru O. Każdy egzemplarz stanowi jedną umowną kartę katalogową. Nowe karty schodzą z drukarni i trafiają do magazynu. Z magazynu część przechodzi na stolik odbioru. Osobny rejestr stolika mówi, ile kart zostało tam odłożonych i ile zabrano do ekspozycji. Nie zakładamy automatycznej tożsamości obu rejestrów, chyba że zadanie wyraźnie tak stanowi.

| Symbol | Znaczenie | Kiedy przypisać liczbę |
|---|---|---|
| M0 | zapas początkowy magazynu | na początku rundy |
| P | nowe egzemplarze wprowadzone do magazynu | w badanej rundzie |
| W | egzemplarze przekazane z magazynu na stolik | w badanej rundzie |
| M1 | zapas końcowy | po zakończeniu rundy |
| O0/O1 | stan stolika przed/po rundzie | na granicach rundy |
| E | egzemplarze zabrane ze stolika do ekspozycji | w badanej rundzie |
| ? | brak danej wartości | nie oznacza zera |

W podstawowej konwencji karty nie powstają w magazynie bez zapisu P, nie znikają i nie są odrzucane. Wszystkie P, W i E to nieujemne liczby całkowite. Przyjmujemy, że najpierw rejestruje się nowy komplet P, potem wydanie W, następnie odebranie E. Nie stosujemy tej kolejności do rzeczywistej fizjologii. Pozwala ona jedynie jednoznacznie opisać dopuszczalność książkowego zapisu.

Równanie magazynu: **M1 = M0 + P − W**. Równanie stolika, jeśli W rzeczywiście tam dotarło: **O1 = O0 + W − E**. Dwa miejsca mają różne znaczenie. Złożenie obu równań daje M1 + O1 = M0 + O0 + P − E, ponieważ przesunięcie W jest wewnątrz wspólnego obszaru. Jeśli interesuje nas jedynie magazyn, pominięcie W byłoby jednak błędem.

![Autorski schemat dwóch rejestrów](./6_3_praktyka_zapas_i_wydanie.svg)

```mermaid
flowchart LR
 D["Drukarnia: nowe P"] --> M["Magazyn M0 → M1"]
 M -->|wydanie W| O["Stolik O0 → O1"]
 O -->|odbiór E| X["Ekspozycja"]
```

Alternatywa tekstowa: P zwiększa M, W zmniejsza M i zwiększa O; E zmniejsza O. Każda strzałka ma nazwę i przyporządkowany przedział. M0 i M1 oraz O0 i O1 są stanami, nie strzałkami. Schemat nie pokazuje organizmu.

## 🔍 Przykład rozwiązany krok po kroku

Runda K: M0=12, P=3, W=8, O0=2, E=6. Obie księgi zgodnie oznaczają te same karty i tę samą rundę. Najpierw magazyn dysponuje piętnastoma egzemplarzami, więc wydanie ośmiu jest możliwe. Po wydaniu zostaje siedem. Na stoliku przed rundą leżały dwie karty, po dostawie osiem kolejnych, a po zabraniu sześciu pozostają cztery.

Sprawdzenie drugą drogą: przed rundą w obu miejscach było 14 kart. Przybyły trzy nowe, wyszło sześć, pozostaje 11. W magazynie jest 7, na stoliku 4. Przepływ W znika z równania wspólnego, ale jest niezbędny w równaniach poszczególnych miejsc.

Porównaj z rundą L: M0=12, P=8, W=8, O0=2, E=6. Odbiorca dostał tyle samo, lecz magazyn zakończył rundę z dwunastoma kartami. Stolik ma w obu zapisach cztery karty. Nie wolno na tej podstawie powiedzieć, że wytworzono tyle samo nowych egzemplarzy. W rundzie K część wydania pochodzi z wcześniejszego zapasu, a w L jego stan jest niezmieniony. Sam bilans L nie pozwala ustalić indywidualnej historii każdej wydanej karty. Reguła kolejności przyjęta tutaj nie określa, które kartki leżą na wierzchu stosu. 

Jeśli ktoś proponuje zdanie „sześć wydanych na ekspozycję oznacza sześć nowych”, mamy kontrprzykład K. Jeśli ktoś uzna, że wyzerowanie różnicy M1−M0 dowodzi bezczynności drukarni, mamy kontrprzykład L. Prawidłowe stwierdzenie opisuje konkretne rejestry: „w L stan magazynu się nie zmienił, mimo że odnotowano osiem nowych i osiem przekazanych”. Nie zastępujemy tego zdaniem o zdrowiu.

## 🧩 Pięć niezależnych stacji

### 1. Dwie drukarnie, to samo wydanie
| Wersja | M0 | P | W | M1 |
|---|---:|---:|---:|---:|
| A | 15 | 2 | 9 | ? |
| B | 15 | 9 | 9 | ? |
| C | 15 | 13 | 9 | ? |
| D | 15 | 0 | 9 | ? |

A. Uzupełnij stany końcowe. Zapisz pełne równanie dla każdej wersji i wskaż, w których zapas maleje, rośnie lub pozostaje taki sam.
B. Wyobraź sobie, że czytelnik widzi tylko kartkę z napisem W=9, M0=15. Które spośród czterech mechanizmów mógłby wykluczyć? Zamiast ogólnej odpowiedzi zbuduj parę kontrprzykładów dla twierdzenia „dziewięć wydanych to dziewięć nowo utworzonych”.
C. Zmień wyłącznie P w wersji A tak, aby zapas końcowy wyniósł 15. Wyjaśnij różnicę między tym działaniem na papierze a twierdzeniem, że zaobserwowano zmianę rzeczywistej przyczyny. Wstaw obok pierwotnego wyniku oznaczenie wersji.
D. Ułóż zdanie do podpisu pod planszą: wspólne wydanie, różne zmiany zapasu. Jakiej informacji nie można uzyskać nawet po wyliczeniu każdego M1, jeśli brak kart identyfikacyjnych? Nie zakładaj, że wszystkie nowe karty trafiły od razu do ekspozycji.

### 2. Stan bez ruchu a ruch bez zmiany stanu
Wspomnienia pracowników fikcyjnej sali sugerują, że A i B skończyły rundę z dwudziestoma kartami. W protokole A zapisano M0=20, P=0, W=0, a w B M0=20, P=12, W=12. W trzecim protokole C M0=20, M1=20, P i W są nieznane.

A. Porównaj stan i ruch w A oraz B. Czy oba zapisy świadczą o tym samym przebiegu? Nazwij przynajmniej dwie wielkości, które różnią się między nimi.
B. Uzupełnij C na trzy różne sposoby, w tym z dodatnim P oraz z zerowym P. Wyjaśnij, dlaczego każdy jest zgodny z danymi. Której wielkości odtworzenie jest możliwe jednoznacznie?
C. W protokole D podano M0=20, P=2, W=2, M1=24. Zamiast poprawiać liczbę na wyczucie, wskaż niespójność i pokaż dwie różne korekty pojedynczego pola zgodne z przyjętym bilansem. Czy rachunek identyfikuje, które pole rzeczywiście było omyłką?
D. Zapisz kontrast dwóch podpisów: pierwszy może być prawdziwy przy identycznym M0 i M1, drugi nie wynika z ich równości. Wymień, co kontrolujesz przed zestawianiem dwóch protokołów. Podaj przykład niezgodnego zakresu rund.

### 3. Łączenie dwóch rund bez gubienia historii
Runda K: M0=10, P=7, W=9. Runda L bezpośrednio po K: P=2, W=6. W K stolik zaczyna z O0=1 i E=5. W L E=7. Przyjmij potwierdzoną zgodność przekazania W do stolika i ciągłość obu zapasów.

A. Oblicz stany końcowe magazynu i stolika po każdej rundzie. Utwórz tabelę z osobnym wierszem na granicę między K i L. Nie umieszczaj P pod nagłówkiem „stan”.
B. Zastosuj bilans obu miejsc łącznie po dwóch rundach. Sprawdź zgodność z wynikami cząstkowymi. Które przepływy anulują się tylko dlatego, że oba miejsca są objęte wspólną granicą?
C. Zapisz plan archiwisty, który zna wyłącznie początki i koniec dwóch rund, a w sumie P=9 i W=15. Zaproponuj alternatywny dopuszczalny rozkład P oraz W między rundy, prowadzący do tego samego M1 końcowego, ale innego stanu po K.
D. Omów różnicę między równością łącznej liczby a równością kolejności zdarzeń. Jaką informację dałby poprawnie opisany dodatkowy zapis stanu po pierwszej rundzie? Podaj konkretnie, którego z Twoich dwóch rozkładów pozwoliłby nie przyjąć.

### 4. Wydano, odebrano, pozostawiono
W rundzie J magazyn ma M0=18, P=4, M1=12. Księga stolika ma O0=3, O1=5. Wiadomo, że wszystkie wydane w tej samej rundzie karty pojawiły się na tym stoliku, lecz E nie wpisano.

A. Wyprowadź W z bilansu magazynu; potem wyprowadź E z bilansu stolika. Użyj dwóch oddzielnych równań, nie odejmuj O1 bezpośrednio od M0.
B. W nowej wersji J2 adnotacja zgodności została usunięta; wiadomo, że stolik miał jeszcze inny kanał dostawy, ale nie wiadomo, czy został wykorzystany i ile kart dostarczył. Czy można nadal odtworzyć E? Pokaż dwie możliwości, przyjmując kolejno, że nowa dostawa wynosiła zero albo trzy dodatkowe karty. Nie dopisuj żadnej z nich jako ustalonego faktu.
C. Wersja J3 zawiera M1=12, O1=5, ale O0 pochodzi z wcześniejszej rundy. Jak oznaczysz wynik E? Wyjaśnij, dlaczego algebra może dać liczbę bez uprawnienia do jej interpretacji.
D. Ułóż krótki formularz przekazania dla fikcyjnego archiwisty z trzema polami, które pozwolą jednoznacznie połączyć księgi obiektów w tej samej rundzie. Dodaj pole na status zgodności przekazania i osobne pole na brak danych.

### 5. Granice modelu i konkurencyjne wyjaśnienia
Dwa protokoły X i Y zaczynają z M0=8. W obu W=6. W X M1=4, a w Y M1=10. Ktoś napisał, że „w obu obiektach działa ta sama przyczyna, skoro wydały po sześć”. Druga osoba twierdzi, że zmiana M pozwala odczytać wszystkie wydarzenia w środku rundy.

A. Oblicz P w X oraz Y, zakładając kompletność modelu. Zapisz dwa zdania oddzielające obserwację W od odtworzonego P. Wymień jawne założenia, które warunkują taki rachunek.
B. Wersja Z pozwala odrębnie oznaczać brakujące z magazynu uszkodzone kartki R. Wtedy M1=M0+P−W−R. Dla X zbuduj dwa dopuszczalne zestawy P,R. W obu zachowaj M0, W i M1. Nie utwierdzaj się w poprzednim pojedynczym rozwiązaniu, gdy zmieniła się reguła.
C. Wstaw do zapisu X dodatkowe pole „karty nowe o znanym ID”, które nie obejmuje wszystkich P. Czy można przypisać brakujące ID każdemu wydanemu egzemplarzowi? Opisz jedną informację, której wymagałby taki wniosek.
D. Przygotuj trzyzdaniową notatkę dla redaktora ćwiczenia: wynik pewny w modelu podstawowym, wynik zależny od założeń oraz granica zastosowania analogii. Użyj słów „w tej rundzie”, „przy założeniu” i „nie stanowi podstawy”. Nie interpretuj przypadków medycznych.

## 📝 Praca końcowa i dostępność

Po stacjach porównaj odpowiedzi z [kluczem](./6_3_praktyka_zapas_i_wydanie_klucz.md), a następnie przejdź do [12 pytań](./6_3_praktyka_zapas_i_wydanie_samosprawdzenie.md). W pakiecie H5P cztery pola odkrywania odpowiadają produkcji, zapasowi, wydaniu i stolikowi; cztery fazy obrazują przykład, a pytania sprawdzają różnice stan–przepływ. Plik [H5P](../h5p/6_3_praktyka_zapas_i_wydanie.h5p) jest projektem zweryfikowanym statycznie, nie zaimportowano go do Moodle. Tekst i tabela są pełnym odpowiednikiem obrazów; nie musisz odtwarzać animacji.

## 🔗 Źródła i materiały uzupełniające

27.12.2026 sprawdzono opisy publicznych zasobów. Źródła fizjologiczne są wyłącznie kontekstem odróżnienia produkcji, magazynowania i wydania. Nie wykorzystano w nich porad ani wartości klinicznych. 
- OpenStax, *Biology*, rozdział 37.5, EN, podręcznik otwarty: [Endocrine Glands](https://openstax.org/books/biology/pages/37-5-endocrine-glands).
- Endotext, redakcja NCBI Bookshelf, EN, rozdział specjalistyczny [Thyroid Hormone Synthesis and Secretion](https://www.ncbi.nlm.nih.gov/books/NBK285550/), tło pojęciowe.
- MIT OpenCourseWare, Hazhir Rahmandad, EN, wiosna 2025, [Week 1: Stocks](https://www.ocw.mit.edu/courses/15-879-building-serious-system-dynamics-models-from-scratch-spring-2025/pages/week-1-overview-stocks/), wykład z modelowania zasobów.
- MIT OCW, EN, 2025, [Session 3: Energy Efficiency Co-Flows](https://www.youtube.com/watch?v=IZPryB6vtTA), film uzupełniający rozróżnienie przepływów, nie poradnik medyczny; [strona kursu](https://www.ocw.mit.edu/courses/15-879-building-serious-system-dynamics-models-from-scratch-spring-2025/resources/mit15_879s25_lec03_1080p_mp4/).
- NPTEL, India, EN, [Stock & Flow Diagram: Basics-I](https://nptel.ac.in/courses/110101142/lesson/63027), lekcja wideo; data nagrania niepotwierdzona; modele zasobów. 
- NPTEL, India, EN, [Stock & Flow Diagram Basics Part III](https://www.youtube.com/watch?v=XTYYH1RdugU), wykład dostępny według indeksu od około 2019; przykład przedsiębiorstwa.
- University of Saskatchewan, Nathaniel Osgood, Kanada, EN, [Introduction to System Dynamics Modeling Tutorial Screencasts](https://www.cs.usask.ca/faculty/ndo885/Classes/SDTutorialTestRun1/index.html), lekcja A3, data niepotwierdzona; pokaz różnicy między zasobem i przepływem. 

Zweryfikowano wyłącznie metadane/strony i opisy, nie całe odtwarzanie. Nie ustalono licencji konkretnych filmów do ponownego rozpowszechniania, dlatego pozostawiono odnośniki. Nie potwierdzono trafnego polsko-, czesko- ani rosyjskojęzycznego filmu o tym konkretnym modelu, więc nie dodano przypadkowych odnośników. Grafika i animacja są autorskie; nie wykorzystują materiałów filmowych ani muzycznych. Przed wykorzystaniem kursu wymagany jest przegląd dydaktyczny. 

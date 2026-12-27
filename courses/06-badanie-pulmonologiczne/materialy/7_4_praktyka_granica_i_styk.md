# 🧩 7.4 — Warsztat: granica zewnętrzna a wspólny styk dwóch obszarów

**Ćwiczenie formujące, bez oceniania**, samodzielny materiał do tematu 7.4 Choroby opłucnej. Cel całego pakietu około 3500 słów. Umiejętność: w papierowym diagramie odróżniać granicę pojedynczego obszaru, wspólny styk dwóch obszarów oraz granicę ich połączenia, rozpoznawać podwójne zliczenie i status obwodu przy częściowo nieznanej mapie.

Powiązanie z tematem 7.4 jest wyłącznie pojęciowe: opis relacji obszarów i ich granic, bez anatomii, diagnostyki, obrazowania, pomiaru człowieka i procedur medycznych. Wszystkie kwadraty to fikcyjne papierowe płytki wystawy, A i B to dwie barwy lub litery katalogowe. Nie odwzorowują narządu, tkanek, jam ciała ani rzeczywistych zdjęć. Wykonujemy wyłącznie obliczenia długości wspólnych boków i obwodów na planszy. Nie przeprowadzamy żadnych manewrów, nie korzystamy z urządzeń, nie wyciągamy wniosków o stanie zdrowia. 

## 🎯 Cztery pojęcia: obwód, styk, połączenie, granica otworu

Każda płytka ma cztery boki o umownej długości 1. Jeżeli dwa kwadraty mają wspólny cały bok, uznajemy ten bok za jednostkowy odcinek styku. Zetknięcie wyłącznie w narożniku nie tworzy odcinka o dodatniej długości. Litery A i B oznaczają rozłączne zbiory płytek, czyli żadna płytka nie może jednocześnie należeć do obu kolorów. Sąsiadami stykającymi się bokami mogą być dwie płytki tej samej barwy albo różnej.

Obwód pojedynczego obszaru A to długość boków oddzielających A od wszystkiego, co nie należy do A, w tym od B. Jeżeli dwa sąsiednie kwadraty należą do A, ich wspólny bok nie jest częścią obwodu A. Sumując po cztery boki każdej płytki A, naliczamy każdy wewnętrzny bok A dwa razy, więc obwód można policzyć jako P_A=4n_A−2e_A, gdzie n_A to liczba płytek, a e_A liczba wspólnych boków dwóch płytek A, liczonych raz. Analogicznie dla B.

Wspólny styk A/B, oznaczany S_AB, składa się tylko z boków między jedną płytką A i jedną płytką B, każdy liczony raz. Należy on zarówno do obwodu A, jak i do obwodu B. Jeżeli połączymy regiony w jeden obszar U=A∪B, odcinek styku staje się wewnętrzny dla U. Nie jest częścią jego obwodu. Z tego wynika wzór P_U=P_A+P_B−2S_AB. To prosta korekta podwójnego zliczenia tego samego fizycznie odcinka na abstrakcyjnej planszy. S może być równe zeru nawet wtedy, gdy dwa obszary stykają się narożnikami.

W zadaniu przez **pełny obwód U** rozumiemy wszystkie odcinki między U a tłem, również otaczające wewnętrzną pustą płytkę. Jeżeli osobno pytamy o obwód zewnętrzny, wyłączamy obramowanie zamkniętego otworu. Rozróżnienie jest ważne: usunięcie wewnętrznego pola może pozostawić zewnętrzny kontur bez zmiany, a zwiększyć długość pełnej granicy. Jeśli puste pole łączy się z zewnętrznym tłem odcinkiem, nie jest już zamkniętym otworem według naszej konwencji boków.

| Symbol | Znaczenie w papierowym modelu |
|---|---|
| n_A | liczba kwadratów A |
| e_A | liczba boków A/A, każdy raz |
| P_A | granica A z tłem lub B |
| S_AB | wspólne boki A/B, każdy raz |
| P_U | wszystkie boki U/tło, także wokół otworu |
| P_zewn | część granicy U dostępna od zewnętrznego tła |

Liczba płytek nie jest długością obwodu. Dwie figury o tej samej liczbie płytek mogą mieć różną granicę zewnętrzną. Dwa zbiory o identycznych osobnych obwodach mogą mieć różny wspólny styk, a więc różny obwód połączenia. Nie porównujemy ich jako lepsze/gorsze albo odpowiadające jakiejkolwiek chorobie. Pytamy wyłącznie, jaka wielkość została policzona.

![Dwie grupy A i B, wspólne boki i obwód połączenia](7_4_praktyka_granica_i_styk.svg)

~~~mermaid
flowchart TD
 A["Papierowe płytki A i B"] --> C["Obwody pojedynczych obszarów"]
 A --> D["Wspólne boki A/B"]
 C --> E["P_A + P_B"]
 D --> F["Odejmij 2 × S_AB"]
 E --> F
 F --> G["Pełny obwód połączenia U"]
 G --> H["Oddziel zewnętrzne tło i granice otworów"]
~~~

Alternatywa: najpierw oblicz obwody A i B według ich własnych granic. Policz wspólne boki A/B raz. Od sumy obu obwodów odejmij dwukrotność styku. Jeżeli pojawiają się otwory, podaj jawnie, czy liczysz pełną granicę, czy tylko zewnętrzną.

## 📝 Przykład rozwiązany

Fikcyjna plansza W ma dwa wiersze:

~~~text
A A B
A A B
~~~

A tworzy kwadrat 2×2, n_A=4, e_A=4 (dwa wspólne boki poziome w wierszach i dwa pionowe w kolumnach), P_A=16−8=8. B ma dwa kwadraty w pionie, n_B=2, e_B=1, P_B=8−2=6. Wspólny styk A/B obejmuje dwa boki między środkową kolumną A i prawą B. S_AB=2. Suma obwodów pojedynczych obszarów 8+6=14 zawiera wspólny styk dwa razy. P_U=14−4=10. Kontrola: połączony obszar to prostokąt 3×2 o obwodzie 2(3+2)=10.

Nie wystarcza odjąć S tylko raz: otrzymalibyśmy 12, co nadal zawierałoby jeden wewnętrzny odcinek każdego wspólnego boku. Po połączeniu regionów nie jest to część obwodu U. Wersja połączona nie usuwa liter w oryginalnym rysunku, jedynie zmienia pytanie: liczymy granicę całego U, nie granice obu oznaczonych obszarów.

W drugim układzie dwa kwadraty A pozostają oddzielone od B pustymi polami, wtedy S może wynieść zero. Wspólny narożnik nie dodaje jednostki długości. Nawet przy znajomości n_A i n_B nie można obliczyć S, dopóki nie znamy geometrii sąsiedztwa. Wartość S jest opisem granicy, nie liczbą regionów.

## 🧩 Pięć stacji praktycznych

Wszystkie diagramy są jawne. Kropka oznacza tło, znak ? oznacza nieznaną etykietę. Wiersze i kolumny numerujemy od 1. Rysunki są opcjonalne: pełna odpowiedź tekstowa i zestawienie boków pozwalają rozwiązać zadania bez obrazu. Klucz otwórz po własnym rozwiązaniu, nie ma punktacji.

### Stacja A — dwa dwupłytkowe obszary

Karta A1:

~~~text
A A
B B
~~~

Karta A2:

~~~text
A A B B
~~~

1. Dla każdej karty oblicz n_A, e_A, P_A oraz n_B, e_B, P_B. Wymień, które boki są wewnętrzne dla każdej litery. Czy osobne obwody różnią się między kartami, mimo odmiennego ułożenia?
2. Policz S_AB w obu kartach, zapisując pary współrzędnych płytek po obu stronach wspólnego boku. Każdy bok policz raz, nie osobno jako „bok A” i „bok B”.
3. Oblicz P_U w A1 oraz A2 ze wzoru, następnie sprawdź oba przez długości boków połączonego prostokąta. Zestaw, dlaczego identyczna suma osobnych obwodów prowadzi do różnych P_U.
4. Redaktor pokazuje tylko „suma obwodów 12”. Opracuj uzupełniające dwa podpisy zawierające S i P_U. Wskaż, której wielkości nie da się wiarygodnie odtworzyć z samej sumy 12.

### Stacja B — narożnik a odcinek

Karta B1:

~~~text
A .
. B
~~~

Karta B2:

~~~text
A B
. .
~~~

Każda litera oznacza jeden kwadrat; kropki to tło.

1. Policz P_A i P_B, S_AB oraz pełny P_U w obu kartach. Czy zetknięcie w punkcie narożnym w B1 oznacza, że S=1? Uzasadnij jednostką długości.
2. Dla B1 sporządź opis tekstowy położenia obu płytek z podaniem wspólnego narożnika i braku wspólnego odcinka. Wykaż, że informacja o zetknięciu w punkcie nie musi być sprzeczna z S=0.
3. Dla B2 zaznacz wspólny bok. Jak zmienia się suma obwodów pojedynczych regionów po przejściu do U? Podaj rachunek odejmowania i wyjaśnij, dlaczego jedna dostępna krawędź przestaje być granicą połączenia.
4. Opracuj własny przykład dwóch pojedynczych płytek, które nie stykają się ani bokiem, ani narożnikiem. Podaj S i P_U. Porównaj z B1: czy te same długości wystarczają do odtworzenia sposobu ułożenia?

### Stacja C — wewnętrzny otwór i styk

Karta C1:

~~~text
A A A
A . B
B B B
~~~

Karta C2 powstaje przez przypisanie środkowemu polu litery B:

~~~text
A A A
A B B
B B B
~~~

1. W C1 policz n_A, e_A, P_A, analogicznie dla B, a następnie S_AB. Sporządź listę wszystkich styków A/B w postaci par współrzędnych. Nie zliczaj granic A/tło jako części S_AB.
2. Oblicz pełny P_U C1 przez wzór z sumy obwodów, a potem bezpośrednio: granica zewnętrzna plus granica otworu. Podpisz, która część ma długość 4. Nie nazywaj pełnego obwodu obwodem zewnętrznym.
3. Powtórz rachunek dla C2. Wskaż, jak zmieniła się liczba płytek, S_AB, pełny P_U i zewnętrzne P_zewn. Czy dodanie płytki do U musi zawsze zwiększać pełny obwód?
4. Opracuj opis porównawczy „C1 ma otwór, C2 nie ma otworu”. Podpisz osobno rzeczywistą długość zewnętrznego konturu obu kart oraz całkowitą długość granic U/tło. Wyjaśnij, jak zmiana w środku nie musi zmieniać zewnętrznej geometrii.

### Stacja D — nieznana etykieta

Karta D:

~~~text
A A B
A ? B
. B B
~~~

Pozycja (2,2) jest nieczytelna. Przyjmujemy, że może być A, B lub tłem. Nie zgadujemy jej i nie oznaczamy automatycznie jako kropki.

1. Wskaż cztery boki przylegające do znaku ?. Podaj ich sąsiadujące litery. Które styki A/B pozostają potwierdzone bez znajomości środka? Napisz, ile ich jest i gdzie.
2. Skonstruuj trzy hipotetyczne warianty D_A, D_B i D_tło. W każdym policz pełny P_U, S_AB oraz P_A i P_B. Pokaż kontrolę zależności P_A+P_B−2S=P_U. Nie przedstawiaj wariantu jako odczytanej etykiety.
3. Porównaj wyniki D_A i D_B. Czy identyczny P_U może towarzyszyć różnej długości wspólnego styku? Czy w tym konkretnym układzie styk będzie taki sam? Wyjaśnij, które informacje D_A i D_B mogą mieć wspólne nawet przy różnych przynależnościach środka. 
4. Redaktor otrzymuje potwierdzenie „pełny P_U=12”. Sprawdź, który wariant tę liczbę spełnia przy dokładnej konwencji i tym samym diagramie. Jeśli nie potrafisz przypisać wariantu jednoznacznie, pozostaw wszystkie zgodne. Oddziel odzyskanie etykiety z założonej reguły od odczytu oryginalnego pola.

### Stacja E — rekonfiguracja bez zmiany zewnętrznej obwiedni

E1:

~~~text
A A A
B B B
~~~

E2:

~~~text
A B A
B A B
~~~

W obu każdy prostokąt ma sześć płytek, trzy A i trzy B.

1. Oblicz P_A, P_B i S_AB dla E1 i E2, a następnie P_U. Sprawdź, ile wewnętrznych boków tego samego koloru występuje w każdym wariancie. Wyjaśnij, dlaczego liczba płytek tego samego koloru nie wyznacza osobnego obwodu.
2. Na podstawie wyników opisz, czy zewnętrzna granica pozwala rozróżnić E1 i E2. Czy znajomość S_AB pomaga? Nie przypisuj na podstawie tych liczb żadnego realnego stanu poza fikcyjną planszą.
3. Zaproponuj trzeci podział sześciopolowego prostokąta na trzy A i trzy B, który nie jest identyczny z E1 ani E2. Policz S i oba obwody oraz sprawdź P_U. Czy różna struktura może mieć ten sam S? Jeśli tak, podaj przykład w obrębie podobnego modelu.
4. Przygotuj końcowy podpis katalogowy dla wybranego wariantu: powierzchnia w jednostkach kwadratowych, obwody osobne w jednostkach liniowych, S raz liczone, P_U z kontrolą, status „fikcyjny model”. Uzasadnij, czemu nie wolno podać wyłącznie jednej liczby jako miary całej geometrii.

## 📚 Źródła i materiały uzupełniające

- [OpenStax Contemporary Mathematics, 10.4 Polygons, Perimeter, and Circumference](https://openstax.org/books/contemporary-mathematics/pages/10-4-polygons-perimeter-and-circumference), EN, otwarty podręcznik; obwód jako długość granicy.
- [OpenStax Prealgebra, Properties of Rectangles](https://openstax.org/books/prealgebra/pages/9-4-use-properties-of-rectangles-triangles-and-trapezoids), EN; różnica jednostek pola i obwodu.
- [ZPE, Pole prostokąta i kwadratu](https://zpe.gov.pl/a/2-pole-prostokata-i-kwadratu/DlnJn4Uzv), PL, elementarne figury na siatce; materiał wskazuje licencję CC BY 3.0 dla zespołu autorskiego Politechniki Łódzkiej.
- [Khan Academy Czech, Úvod do obvodu](https://www.youtube.com/watch?v=473FvDJlg6k), CZ, ok. 2018; podstawy długości obwodu i jednostek.
- [ČT edu, Obvod a obsah](https://edu.ceskatelevize.cz/video/3666-obvod-a-obsah), CZ, materiał telewizji publicznej, data nieustalona; rozróżnienie pola i obwodu.
- [Pi-stacja Matematyka, Obliczanie boku na podstawie obwodu](https://www.youtube.com/watch?v=WKxx4NXDJA8), PL, ok. 2016, przypomnienie obwodów prostokątnych; opis zawiera ograniczenia ponownego użycia, wyłącznie link.

Strony i metadane zweryfikowane 27.12.2026, odtwarzanie filmów ani pełne prawa do ponownego użycia niepotwierdzone, żadnych cudzych grafik i nagrań nie kopiowano. Autorska grafika i animacja. Nie importowano do Moodle i nie testowano renderu w docelowej instalacji. Recenzja dydaktyczna przed użyciem w kursie; ćwiczenie nie dotyczy badania ani interpretacji rzeczywistej opłucnej.

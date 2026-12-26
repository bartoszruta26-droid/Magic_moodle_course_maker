# 9.1 — Biochemia medyczna: szybkość przemiany, skład i równowaga
## Zadanie oceniane dla uczestnika · rok I, semestr I

🧩 **Cel:** wyjaśnić znaczenie katalizy i odróżniać tempo przemiany od jej zakresu. Materiał powiązany z [rozdziałem 9.1](../../9_1_biochemia_medyczna.md). Wszystkie dane są wymyślonymi planszami papierowymi. Nie reprezentują wyników biologicznych ani żadnych osób. Nie wykonujemy doświadczeń, nie pracujemy z odczynnikami, nie dobieramy suplementów, nie oceniamy stanu zdrowia. Rzeczywista biochemia jest bogatsza niż model. Zaliczenie dotyczy rozumowania w obrębie jawnych założeń, nie kompetencji do wykonywania badań lub leczenia.

**Czas pracy dydaktycznej:** 90 minut, w tym 15 minut orientacji i 60 minut pracy na czterech stacjach oraz 15 minut własnego przeglądu odpowiedzi. Każda stacja daje 6 punktów, łącznie 24. W osobnym pliku znajduje się klucz dla prowadzącego; nie korzystaj z niego przed zakończeniem pierwszej próby.

### Aparat pojęciowy

Kataliza jest pojęciem kinetycznym: alternatywna droga przemiany ma inną barierę energetyczną i odpowiednio zmienia się szybkość dochodzenia do danego stanu. W modelu odwracalnej reakcji w zamkniętym układzie katalizator nie zmienia położenia równowagi termodynamicznej przy zachowanych warunkach. Nie oznacza to identycznego przebiegu czasowego. Dwie krzywe potrafią zbliżać się do tego samego wyniku po różnej liczbie umownych okresów. Równowaga dynamiczna oznacza zgodność przeciwnych strumieni, a nie całkowity brak przemian. W układzie otwartym dopływ, odpływ lub sprzężenie z inną przemianą mogą zmieniać stan obserwowany, nawet gdy zewnętrzny zapis liczebności nie zmienia się w czasie.

Zanim przejdziesz do obliczeń, naucz się rozpoznawać cztery niezależne opisy: ilość substratu w danym momencie, ilość produktu, przyrost netto między dwoma momentami i liczbę wszystkich zdarzeń w obu kierunkach. Tabelki mogą zawierać tylko pierwszy i drugi opis; nie można wtedy odtworzyć dwóch pozostałych z pełną szczegółowością. Przyrost netto daje różnicę liczby zdarzeń, ale nie identyfikuje oddzielnie każdej ich liczby. W ćwiczeniach posługujemy się żetonami, wyobrażoną jednostką czasu τ oraz umowną objętością V. Żetony nie są molami ani jednostkami aktywności enzymatycznej. Na prawdziwym wykresie ważny byłby także opis jednostek oraz warunków porównania.

W terminologii IUBMB chodzi między innymi o odróżnienie wielkości odnoszącej się do postępu całej reakcji od wielkości odniesionej do objętości. To nie jest kosmetyczna różnica. Dwukrotnie większy układ może przekształcać dwa razy więcej żetonów w tym samym czasie, mimo że średni przyrost na jednostkę objętości jest identyczny. W modelu o współczynnikach stechiometrycznych innych niż jeden należy jeszcze ustalić, ile jednostek każdego symbolu odpowiada jednemu zdarzeniu przemiany. Zmiana liczby konkretnego symbolu nie musi być równa liczbie zdarzeń.

![Cztery odrębne pola modelu: bilans A, droga B, dwa kierunki C, porównanie jednostek D.](../../materialy/9_1_szybkosc_i_rownowaga.svg)

**Infografika i ćwiczenie interaktywne:** [pakiet H5P](../../h5p/9_1_szybkosc_i_rownowaga.h5p), cztery obszary wyboru A–D, cztery przewijane plansze, oryginalna czteroklatkowa animacja GIF i pytania z informacją zwrotną. Wersja alternatywna tekstowa znajduje się zarówno w pakiecie, jak i poniżej. Pliki są materiałami roboczymi zapisanymi w GitHub; sprawdzono strukturę statycznie, nie importowano do Moodle i nie deklaruje się zgodności działania z konkretną instalacją.

```mermaid
flowchart TD
 A["📦 Bilans symboli i granica układu"] --> B["⏱️ Dwa momenty: zmiana netto"]
 B --> C["🔄 Strumień w przód i wstecz"]
 C --> D["⚖️ Porównanie przy tej samej podstawie"]
 D --> E["📝 Wniosek z granicą interpretacji"]
```

Alternatywa: najpierw ustalamy, jakie obiekty znajdują się wewnątrz granicy; dopiero potem odejmujemy stany, rozróżniamy liczbę zdarzeń w dwóch kierunkach i sprawdzamy jednostkę odniesienia. Ostatnim krokiem jest redakcja wniosku, który nie twierdzi więcej, niż wynika z kart.

### Przykład rozwiązany (niepunktowany)

Dwa zamknięte katalogi plansz P oraz Q mają w chwili początkowej po 20 żetonów A, zero B. Model dopuszcza wzajemną zamianę jednego A w jedno B i odwrotnie. Po jednym okresie katalog P ma 16 A i 4 B, Q ma 10 A i 10 B. Po długim identycznym okresie sprawozdawczym obie plansze mają 8 A i 12 B. Tabela samych stanów nie potwierdza jeszcze, że osiągnięto równowagę, ani że układy różniły się wyłącznie katalizatorem: do takiego wniosku potrzebne są informacje o warunkach i przeciwnych strumieniach. Na początku P uzyskał przyrost netto B równy 4, Q równy 10. Ich średnie przyrosty wymieniamy jako żetony na jeden okres. Nie są to chwilowe prędkości w całym przedziale. W obu tabelach suma A+B wynosi 20. Nie ma materiału z zewnątrz.

Gdy w dodatkowym kartoniku opisano dla P cztery zdarzenia A→B i zero zdarzeń powrotnych, a dla Q czternaście zdarzeń A→B i cztery B→A, oba wyniki pasują do bilansu stanów. Gdyby dodatkowych kartoników nie było, nie mielibyśmy podstaw do stwierdzenia ich liczby. Końcowy równy stan obu katalogów nie obala różnicy pierwszego okresu. To, że Q w pierwszym okresie miał więcej B, nie dowodzi też, że końcowa dozwolona ilość B musi być większa. Na kartce kontrolnej zapisujemy oddzielnie sumę, przyrost netto, liczbę zdarzeń jeżeli znana oraz warunek obserwacji. Nie zamieniamy żadnego z tych zdań na wniosek o organizmie.

---

## Stacja A — Bilans przy różnych współczynnikach (6 pkt)

Otrzymujesz zapis sztucznego systemu karcianego: dwa symbole A mogą być zastąpione jednym symbolem B albo jeden B zastąpiony dwoma A. Zachowaną wielkością w tym modelu jest liczba elementarnych pól nadruku, a A ma jedno pole, B ma dwa. Kartoteka X jest zamknięta i poprawna, kartoteka Y ma niewypełniony wiersz, kartoteka Z zawiera rozbieżność opisową. Nie zakładaj, że rozbieżność jest pomyłką w konkretnej tabeli: ocena dotyczy tylko możliwości pogodzenia zapisów z modelem.

| Kartoteka | Czas | A | B | Opis źródła |
|---|---:|---:|---:|---|
| X | 0 | 24 | 2 | kompletna plansza |
| X | 1 | 16 | 6 | kompletna plansza |
| X | 3 | 10 | 9 | kompletna plansza |
| Y | 0 | 18 | 5 | kompletna plansza |
| Y | 2 | brak | 8 | pole nieodczytane |
| Z | 0 | 12 | 4 | zamknięta kartoteka |
| Z | 1 | 8 | 7 | zamknięta kartoteka |

1. Oblicz wielkość zachowaną w X w każdym momencie; porównaj ją z niepoprawną sumą A+B. Co zmienia się w liczbie kart symbolu, a co w liczbie nadrukowanych pól? Uzasadnij przez odniesienie do współczynników.
2. Dla X oblicz liczbę zdarzeń netto A→B od czasu 0 do 1 i od 1 do 3. Zapisz dwa niezależne sprawdzenia: ubytek A dzielony przez dwa oraz przyrost B. Podaj średnią liczbę zdarzeń netto w okresie, nie jako wartość chwilową.
3. Dla Y podaj, ile wynosiłoby brakujące A, gdyby wszystkie deklarowane warunki modelu zostały spełnione. Oznacz ten wynik jako wyprowadzony z założenia, nie jako odczyt. Zapisz formę, w której oryginalne pole pozostaje nieznane, a Twój wniosek jest oboczną adnotacją.
4. Dla Z wskaż niezgodność, oblicz jej wielkość w jednostkach elementarnych pól i przedstaw dwie możliwe klasy przyczyn: niekompletny zapis stanu albo niezgodność granicy układu. Nie rozstrzygaj, która wystąpiła.
5. Opracuj zwięzły protokół korekty tabeli. Zachowaj pierwotny zapis, wynik kontroli, wersję poprawioną tylko jako hipotezę i osobno pole do potwierdzenia. Ustal, czy formuła zachowania jest nadal właściwa po dodaniu lub usunięciu kart z zewnątrz.
6. Zapisz jedno zdanie, które będzie świadczyć o tym, że nie pomyliłeś liczby symboli z liczbą podstawowych pól. Musi zawierać konkretną liczbę z tabeli, a nie tylko definicję.

## Stacja B — Ta sama obserwacja końcowa, odmienne drogi (6 pkt)

W trzech w pełni abstrakcyjnych układach D, E, F obowiązuje zamiana jeden A na jeden B. Wszystkie na początku mają 40 A oraz zero B. W każdym momencie odczytano jedynie B i deklarowano zamkniętą granicę. D i E mają identyczne warunki opisu poza nazwą alternatywnej drogi C. F ma etykietę „inna warstwa kart”, której autor nie objaśnił. Tabelka nie zawiera bezpośrednio wartości strumieni w dwóch kierunkach.

| Czas τ | B w D | B w E | B w F |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 8 | 16 | 16 |
| 2 | 14 | 22 | 26 |
| 4 | 20 | 24 | 32 |
| 8 | 24 | 24 | 32 |

1. Dla D i E wyznacz średnie przyrosty netto B w przedziałach 0–1, 1–2, 2–4 i 4–8. Podziel każdy przyrost przez faktyczną długość okna. Porównaj liczby, zaznaczając gdzie dotyczą okresów o różnych długościach.
2. Zrób papierowy wykres wszystkich trzech serii w tych samych współrzędnych. Położenie czasu 4 powinno być dwa razy dalej od zera niż położenie czasu 2, a nie stanowić po prostu kolejnego równego odstępu. Zachowaj znaczniki odczytów, połączenia traktuj jako poglądowe, nie jako rzeczywiste wartości pomiędzy nimi.
3. Wyjaśnij dlaczego E i F przy czasie 1 mają tę samą ilość B, choć pozostały przebieg i końcowy obraz są różne. Wymień, jakie informacje o etykiecie C i granicy F byłyby niezbędne przed przypisaniem różnicy do samego tempa.
4. Porównaj końcowy odczyt D i E. Czy identyczna liczebność oznacza identyczną liczbę wszystkich zdarzeń w przód i wstecz, identyczny czas dojścia oraz potwierdzoną równowagę? Oddziel trzy odpowiedzi. Dla każdej wskaż, czego w tabeli brakuje.
5. Recenzent chce wyciągnąć z F zdanie: „Sama alternatywna droga zwiększyła wartość równowagową”. Zredaguj odpowiedź: oddziel fakty z kart i hipotezę o nieznanym znaczeniu etykiety, podaj alternatywne wyjaśnienie w modelu i opisz, jaki rodzaj dokumentacji pozwoliłby porównać zakresy.
6. Zapisz samodzielny wniosek dla D i E w dwóch zdaniach, zawierający liczby oraz ograniczenie. Nie używaj określenia „wydajność” bez wskazania konkretnej miary, ponieważ może oznaczać szybki przyrost, końcowy udział albo efektywność wykorzystania zasobu.

## Stacja C — Dwa kierunki i obserwacja stanu (6 pkt)

Każda plansza ma w chwili 0 po 10 A i 10 B. Odczyty wykonano na końcu jednego okresu. Kolumny P i W oznaczają odpowiednio zdarzenia A→B i B→A. Ostatni wiersz dostarcza liczb ze źródeł zewnętrznych. Przyjmij, że dopływ i odpływ odnoszą się wyłącznie do B; kolejność zdarzeń nie jest znana i nie jest potrzebna do sprawdzenia końcowego bilansu.

| Plansza | P | W | Dopływ B | Odpływ B | Końcowe B w raporcie |
|---|---:|---:|---:|---:|---:|
| G | 0 | 0 | 0 | 0 | 10 |
| H | 8 | 8 | 0 | 0 | 10 |
| J | 12 | 9 | 0 | 0 | 13 |
| K | 8 | 5 | 1 | 4 | 10 |
| L | brak | 6 | 0 | 0 | 10 |

1. Wyprowadź zmianę netto i całkowitą liczbę zdarzeń P+W dla G, H oraz J. Porównaj G i H, które mają ten sam stan końcowy. Przedstaw różnicę między nieruchomym zapisem a ruchem w obrębie jednego okresu.
2. Oblicz wynik dla K z uwzględnieniem wymiany kart z otoczeniem. Sprawdź również końcowe A przy zwykłej zamianie jeden do jednego; ile wynosi łączna liczba kart w granicy po okresie? Ustal, czy stan B pozostał stały z tej samej przyczyny co w H.
3. Dla L wyprowadź hipotetyczne P przy założeniu poprawnego modelu. Następnie zapisz oddzielnie liczbę faktycznie udokumentowanych zdarzeń i liczbę oczekiwaną z równania; nie uzupełniaj źródłowej luki bez oznaczenia.
4. Wyobraź sobie dwa następne okresy H o wartościach P=3,W=3 oraz P=7,W=7. Opisz stan B po obu okresach i łączną liczbę zdarzeń w trzech okresach. Czy średnia liczba zdarzeń na okres daje informację o każdym pojedynczym okresie?
5. Uzasadnij, dlaczego samo jedno okno o równych sumach zdarzeń nie potwierdza równowagi termodynamicznej. Zapisz, jaka dodatkowa informacja o odwracalności, stałych warunkach, granicy i dłuższym przebiegu byłaby konieczna.
6. Podaj przykład błędnego podpisu do obrazka „nic się nie zmienia” i popraw go na dwa różne warianty, odpowiednie dla G i H. Oba podpisy muszą wyraźnie ograniczać wniosek do obserwowanego okresu.

## Stacja D — Jednostka i wspólna podstawa (6 pkt)

Ostatnia karta opisuje cztery niezależne układy papierowe z różną umowną przestrzenią. Zawarte liczby są przyrostami netto B, a nie stężeniem, stanem końcowym lub aktywnością enzymatyczną. Wszystkie korzystają z modelu 2 A → B, nie ma zewnętrznych przesunięć B. Dane Q2 i Q3 dotyczą różnych czasów obserwacji. Liczba wyjściowa B nie jest podana.

| Układ | V (jednostki przestrzeni) | Czas τ | Przyrost B |
|---|---:|---:|---:|
| Q1 | 2 | 2 | 8 |
| Q2 | 4 | 2 | 16 |
| Q3 | 1 | 4 | 12 |
| Q4 | brak | 2 | 10 |

1. Oblicz dla każdego układu przyrost netto na okres. Dla Q1–Q3 oblicz ponadto przyrost netto w przeliczeniu na objętość i czas. Za każdym razem wpisuj pełną symboliczną jednostkę: żeton B/τ albo żeton B/(V·τ).
2. Ułóż dwa rankingi Q1–Q3 według bezwzględnego przyrostu na okres oraz przyrostu odniesionego do objętości. Wskaż remisy i zmianę kolejności. Wyjaśnij dlaczego obie tabele mogą być poprawne, lecz odpowiadają na inne pytania.
3. Dla Q4 podaj co wiadomo bez brakującego V, a jakiej wielkości nie da się ustalić. Przedstaw dwa hipotetyczne V zgodne z posiadanymi danymi, które prowadzą do różnych miejsc w drugim rankingu. Obliczeń nie wstawiaj do źródłowego pola.
4. W układzie Q2 inna osoba podaje ubytek 32 żetonów A w dwóch okresach. Oceń zgodność zapisu z przyrostem 16 B. Wyprowadź różnicę między tempem ubytku konkretnego symbolu a tempem zdarzeń postępu reakcji. Czy ubytek A na jeden τ jest równy przyrostowi B na jeden τ?
5. Oceń deklarację „Q3 ma największe stężenie końcowe, ponieważ ma największą wartość odniesioną do V i τ”. Wskaż brakujące dane o początkowym stanie i związku między oknami. Podaj dwa hipotetyczne stany początkowe B dla Q1 oraz Q3 dające różne odpowiedzi o stanie końcowym na jednostkę V.
6. Przygotuj krótką notę do osoby redagującej raport: konkretna miara, jej jednostka, granica porównania i oddzielny wykaz braków. Podpis „najlepszy układ” zastąp precyzyjnym stwierdzeniem o jednym kryterium.

### Materiały źródłowe i multimedialne

- [IUBMB, Enzyme Kinetics, rozdziały 1–3](https://iubmb.qmul.ac.uk/kinetics/ek1t3.html) — zalecenia terminologiczne dotyczące m.in. szybkości, ilości i objętości; EN. Źródło instytucjonalne, do lektury jako definicje, nie kopiowania tabel.
- [OpenStax, Organic Chemistry, 26.10 Enzymes and Coenzymes](https://openstax.org/books/organic-chemistry/pages/26-10-enzymes-and-coenzymes) — podręcznik akademicki, EN, mechanizm katalizy a równowaga. Odsyłacz do tekstu, bez kopiowania grafik.
- 📺 [MIT OpenCourseWare, Lecture 34: Kinetics: Catalysts](https://ocw.mit.edu/courses/5-111sc-principles-of-chemical-science-fall-2014/pages/unit-v-chemical-kinetics/lecture-34-kinetics-catalysts/) — MIT, USA, kurs 2014, EN; ćwiczenie: zanotuj, co zmienia droga reakcji, a co nie. 
- 📺 [MIT OpenCourseWare, Enzyme Kinetics](https://ocw.mit.edu/courses/res-tll-004-stem-concept-videos-fall-2013/resources/enzyme-kinetics/) — MIT, USA, kurs 2013, EN; zadanie: odróżnij jednostki osi.
- 📺 [Khan Academy, An introduction to enzyme kinetics](https://www.youtube.com/watch?v=X_YXTWU2maY) — Khan Academy, USA, EN, opublikowany ok. 2014 (metadane wyszukiwania); materiały do porównania terminologii. 
- 📺 [Lecture 34: Enzyme Kinetics I](https://www.youtube.com/watch?v=pnoOtxIAk9g) — wykład akademicki, EN, ok. 2019; autor i dokładna data nieustalone w dostępnych metadanych. Wyłącznie jako dodatkowy kontekst, nie źródło rozstrzygające.

Sprawdzono publicznie dostępne strony i opisy materiałów; nie odtwarzano nagrań, nie potwierdzono indywidualnych licencji i nie kopiowano treści ani ścieżek dźwiękowych. Dostępność platform i napisów może zależeć od regionu. Zadanie można wykonać w pełni na podstawie materiału tekstowego.

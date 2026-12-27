# 2.8 – Praktyka formująca: ułamki składu i jednostki w opisie informacji środowiskowej

## 🎯 Cel dydaktyczny

Materiał niezależny dla [2.8: wywiad środowiskowy](../2_8_wywiad_srodowiskowy.md). Rekonstruując treść dokumentacji środowiskowej, warto wiedzieć, czy podana liczba oznacza udział masy w masie, liczby jednostek w liczbie wszystkich jednostek, objętości składnika w sumie objętości, czy masę w odniesieniu do objętości. W tym warsztacie analizujemy wyłącznie fikcyjne papierowe żetony X i Y. Nie są to substancje chemiczne, leki, materiały biologiczne ani rzeczywiste dane o narażeniu. Nie podajemy wartości referencyjnych, progów, kryteriów zdrowotnych, metod pomiaru, przygotowywania mieszanin, usuwania substancji ani zaleceń dotyczących ekspozycji. Wszystkie masy i objętości są abstrakcyjnymi etykietami przypisanymi żetonom w zadaniu. Nie tworzymy rzeczywistych mieszanin, nie wykonujemy doświadczeń i nie korzystamy z produktów.

Po zakończeniu:
- rozpoznasz mianownik i rodzaj wielkości w opisie udziału;
- przekształcisz równoważne formaty tego samego ilorazu, zachowując jego nazwę;
- odróżnisz udział liczbowy, udział masowy i udział objętościowy w modelu;
- zobaczysz, dlaczego różne rodzaje udziału nie są automatycznie wymienne;
- odróżnisz sumę objętości składników przed połączeniem od jawnie podanej objętości końcowej abstrakcyjnego modelu;
- opiszesz, czego nie można wywnioskować z niepełnej etykiety, i nie pomylisz nieznanej wartości z zerem.

Przygotuj kartkę i ołówek. Wystarczą działania na ułamkach i liczbach całkowitych; nie musisz pobierać dodatkowych materiałów. Ćwiczenie trwa orientacyjnie 50–70 minut i jest nieoceniane. Po rozwiązaniu skorzystaj z oddzielnego klucza.

## 📐 Teoria: jedna liczba, kilka możliwych wielkości

Według terminologii IUPAC ułamek składu jest ilorazem dwóch wielkości tego samego rodzaju: licznik dotyczy określonej części układu, mianownik całego rozpatrywanego zestawu. W zależności od rodzaju wielkości można wyróżniać m.in. ułamek masowy, ułamek liczby jednostek lub ilości substancji oraz ułamek objętościowy. W prawdziwych materiałach chemicznych występują szczególne definicje i warunki odniesienia; w ćwiczeniu nie odtwarzamy właściwości żadnego materiału. Wprowadzamy trzy osobne kolumny umowne: N jako liczbę żetonów, M jako przypisaną im papierową masę, V jako przypisaną im papierową objętość przed połączeniem. Dla każdej z nich zdefiniujemy osobny udział X.

| nazwa modelowa | formuła | pytanie |
|---|---|---|
| udział liczbowy x | N(X) / N(całość) | Jaka część wszystkich żetonów to X? |
| udział masowy w | M(X) / M(całość) | Jaka część sumy etykiet masy dotyczy X? |
| udział objętościowy φ | V(X) / suma V(części przed połączeniem) | Jaka część sumy etykiet V pochodzi od X? |

W każdym przypadku dzielimy wielkości tego samego rodzaju. Wynik jest bezwymiarowym ułamkiem; nie oznacza ilości X, która sama może być różna przy tym samym udziale. Jeśli pudełko A zawiera 2 X na 10 żetonów, a B 20 X na 100, udział liczbowy jest identyczny. Liczba X różni się dziesięciokrotnie. Dwa pojęcia odpowiadają na inne pytania: skład względny nie jest wielkością absolutną. W przypadku dwóch jawnie wymienionych kategorii X i Y ich udziały liczone według tego samego mianownika sumują się do jedności. To założenie o zamkniętym zbiorze, nie sposób identyfikowania nieznanych składników.

Format liczbowy jest odrębnym aspektem. Liczbę 0,001 można zapisać jako 0,1%, jako 1 na 1000 lub jako 1000 na milion. W starszych lub potocznych wykazach można spotkać skróty ppm i ppb. W naszej grze przyjmujemy jawnie konwencję, że ppm oznacza części na milion, czyli mnożnik 10⁻⁶; ppb oznacza części na miliard, czyli 10⁻⁹. Podane skróty służą wyłącznie rozumieniu cudzej etykiety, a nie zalecanej notacji SI. [NIST SP 330, sekcja 5](https://www.nist.gov/pml/special-publication-330/sp-330-section-5) wskazuje, że takie skróty są spotykane, jednocześnie polityka NIST odradza ich używanie jako właściwego sposobu zapisu SI. W opisie warto zachować nazwę wielkości i używać jawnego ilorazu, potęgi dziesiątki albo odpowiedniego wyrażenia podobnych jednostek. Sam skrót ppm, bez informacji o rodzaju udziału, nie rozstrzyga, czy chodzi o masę, liczbę jednostek lub coś innego.

| ułamek f | % | liczba na milion | liczba na miliard |
|---:|---:|---:|---:|
| 0,1 | 10 | 100 000 | 100 000 000 |
| 0,001 | 0,1 | 1 000 | 1 000 000 |
| 0,000002 | 0,0002 | 2 | 2 000 |
| 0,000000003 | 0,0000003 | 0,003 | 3 |

Zmieniamy wyłącznie format tego samego f. Nie zmieniamy udziału masowego w udział liczbowy przez mnożenie przez milion; te udziały różnią się definicją. W modelu, w którym wszystkie żetony mają jedną jednakową etykietę masy, udział masowy i liczbowy są sobie równe. Jeśli X ma masę przypisaną trzy razy większą od Y, udział masowy może być większy niż udział liczbowy. Do przeliczenia potrzebujemy wiedzieć, jakie masy przypadają na poszczególne typy i jaka jest całkowita liczba danego typu. Nie stosujemy tu wzorów dla gazów, rzeczywistych substancji lub warunków środowiskowych; obliczenia są o żetonach.

Odrębną wielkością jest iloraz masy do objętości. Załóżmy, że wszystkie M wyrażamy w umownej jednostce m, a wszystkie V w jednostce v. M(X)/V(całość) ma jednostkę m/v, nie jest ułamkiem dwóch wielkości tego samego rodzaju. Nie wolno automatycznie dopisywać mu symbolu procenta lub ppm. Jeżeli podano tylko masę X i objętość zestawu, możemy obliczyć ten konkretnie zdefiniowany iloraz w modelu, lecz nie udział masowy bez całkowitej masy. Ułamek masy i iloraz masy do objętości mogą mieć identyczną liczbę przypadkowo; nie czyni ich to jedną wielkością.

W definicji [IUPAC volume fraction](https://goldbook.iupac.org/terms/view/V06643/html) mianownik dotyczy sumy objętości składników przed zmieszaniem. W praktyce rzeczywistych mieszanin widuje się też odmienne konwencje zależne od rodzaju zapisu; dlatego nie należy czytać wszystkich etykiet objętościowych identycznie. W grze arkusz może dodatkowo podawać objętość końcową zestawu, inną niż suma V z poszczególnych żetonów. Wówczas udział oparty na sumie V przed połączeniem i iloraz V(X)/V(końcowe) nie są automatycznie tym samym. To model odrębnych mianowników, nie instrukcja przewidywania rzeczywistych zmian objętości.

## 🖼️ Mapa pojęć

![A format ułamka, B liczba i masa żetonów, C objętość przed i po, D nieznany mianownik](2_8_praktyka_funkcja_ulamka.svg)

```mermaid
flowchart TD
 A["🔎 Ustal wielkość licznika"] --> B["📦 Wybierz właściwy mianownik"]
 B --> C["📐 Rozpoznaj rodzaj ilorazu"]
 C --> D["🔢 Przelicz wyłącznie format tego samego udziału"]
 D --> E["📝 Zachowaj definicję, granicę i niepełność"]
```

Alternatywa: najpierw identyfikujemy licznik, następnie mianownik i jego jednostkę. Dopiero potem zmieniamy format liczbowy, bez zmieniania rodzaju wielkości. Brak danych opisujemy jako brak, nie jako wartość zero.

## ✅ Przykład rozwiązany: projekt papierowy „Atlas”

| typ żetonu | liczba | M na żeton | V na żeton |
|---|---:|---:|---:|
| X | 2 | 3 | 1 |
| Y | 3 | 1 | 2 |

Udział liczbowy X to 2/5=0,4. Suma mas X wynosi 2×3=6, Y 3×1=3, całość 9; udział masowy X wynosi 6/9=2/3. Suma V X wynosi 2, Y 6, całość 8, udział objętościowy X przed połączeniem wynosi 2/8=0,25. Ogólna etykieta „X: 40%” jest poprawna tylko po wskazaniu, że opisuje udział liczbowy X. Nie jest odpowiednikiem dwóch pozostałych liczb. Przepisanie udziału liczbowego 40% na 400 000 części na milion zachowuje wartość i rodzaj udziału, ale nie stwarza informacji o udziale masowym.

W dodatkowej karcie Atlas podano umowną objętość końcową 7. Iloraz M(X)/V(końcowa) to 6/7 m/v. Nie jest udziałem masy ani objętości w tym modelu. Iloraz V(X)/V(końcowa) wynosi 2/7, różny od udziału objętościowego o mianowniku 8. Nie przewidujemy objętości końcowej na podstawie właściwości substancji; to osobne, wymyślone pole podane w karcie. Poprawne podsumowanie zapisuje pięć wyników z nazwami i mianownikami, a nie tylko pięć liczb.

## 🧪 Stacja A — przeliczenia formatu nie zmieniają wielkości

W czterech kartach fikcyjnego archiwum podano ułamek liczbowy X:

| karta | f |
|---|---:|
| A1 | 0,02 |
| A2 | 0,0004 |
| A3 | 0,000005 |
| A4 | 0,000000006 |

1. Przekształć każdy f do formatu procentowego, na milion oraz na miliard, według jawnej konwencji z teorii. Przy wynikach zachowaj opis „udział liczbowy”.
2. Porównaj A2 i A3, wyznaczając iloraz ich f. Powtórz porównanie w formacie na milion. Czy zmiana formatu zmieni względny iloraz?
3. Karta A2 została skopiowana jako „X: 400 ppm” bez nazwy rodzaju udziału. Czy wartość liczbowa jest zgodna z pierwotną konwencją? Jakiej informacji nie zachowano?
4. Otrzymujesz etykietę „X: 400 ppb” przy zachowanym rodzaju udziału liczbowego. Wyraź ją przez f i porównaj z A2. Dlaczego identyczna liczba przed skrótem nie oznacza identycznego udziału?
5. Ułóż dwa przykładowe zapisy o identycznym f, lecz różnym rodzaju udziału. Objaśnij, dlaczego nie wolno ich scalać bez dodatkowej wiedzy o modelu.
6. Przygotuj etykietę A3 w postaci jawnej potęgi dziesiątki i procentu oraz napisz, dlaczego zapis na milion jest tutaj wyłącznie konwencją odczytu, a nie zalecaną niejednoznaczną nazwą wielkości.

## 🧪 Stacja B — trzy udziały jednego zestawu

| typ | N | M na żeton | V na żeton |
|---|---:|---:|---:|
| X | 3 | 2 | 4 |
| Y | 2 | 5 | 1 |

1. Oblicz całkowite N, M oraz sumę V przed połączeniem. Zapisz osobno wkład X i Y do każdej sumy.
2. Oblicz x, w i φ dla X. Porównaj te liczby, wskazując największy oraz najmniejszy udział. Czy można powiedzieć, że X jest „większością”, bez określenia rodzaju udziału?
3. Oblicz odpowiednie udziały Y i sprawdź, czy pary X+Y sumują się do jedności w każdej kolumnie. Nie dodawaj udziałów X z różnych kolumn.
4. Redaktor otrzymał wyłącznie x(X) oraz liczbę żetonów, nie ma danych M/V. Skonstruuj dwie inne wersje mas, w których x pozostaje stałe, lecz w jest różne. Użyj neutralnych liczb.
5. Pomnóż wszystkie masy jednostkowe razem przez 3, nie zmieniając pozostałych pól. Co zmieni się w sumie M, udziale masowym, liczbie i objętości?
6. Zapisz opis X w trzech liniach, każdą z licznikiem i mianownikiem. Wyjaśnij, jaką informację zgubiono w stwierdzeniu „X: 60%”, jeśli nie wskazano nazwy wielkości.

## 🧪 Stacja C — iloraz między odmiennymi wielkościami

| karta | M(X) | M(całość) | V(X) przed | suma V przed | V końcowa |
|---|---:|---:|---:|---:|---:|
| C1 | 2 | 10 | 3 | 12 | 10 |
| C2 | 4 | 20 | 6 | 24 | 10 |
| C3 | 2 | 8 | 3 | 12 | 8 |

1. Wyznacz udział masowy X oraz udział objętościowy X przed połączeniem dla każdej karty.
2. Oblicz M(X)/V(końcowa) w jednostkach m/v i porównaj z udziałem masowym. Czy dla wszystkich kart wyniki liczbowe są identyczne? Podaj konkretną parę, w której identyczność jest przypadkowa.
3. Dla każdej karty oblicz V(X)/V(końcowa) i porównaj z φ opartym na sumie V przed połączeniem. Wskaż jawnie odmienny mianownik.
4. Które karty mają te same udziały masowe i objętościowe, lecz różny iloraz M(X)/V(końcowa)? Wyjaśnij, dlaczego wspólny udział nie ustala ilorazu o odmiennym rodzaju jednostki.
5. Ułóż czwartą kartę z M(X)/M(całość)=0,2, ale innym M(X)/V(końcowa) niż C1 i C2. Pozostałe wartości możesz wybrać jako fikcyjne etykiety, zachowując pozytywne mianowniki.
6. Przygotuj dwie etykiety różniące się nazwą i jednostką: „udział masowy” oraz „iloraz masy X do objętości końcowej”. Wyjaśnij, dlaczego nie należy przepisywać drugiego wyniku jako procentu.

## 🧪 Stacja D — niepełna etykieta i granica porównania

| rejestr | opis karty papierowej |
|---|---|
| D1 | x(X)=0,1; N całości 10 |
| D2 | w(X)=0,1; M całości 50 |
| D3 | „X: 10%”; rodzaj wielkości nieznany |
| D4 | M(X)=5; V końcowa=10; M całości=? |

1. Oblicz to, co rzeczywiście wynika z D1 oraz D2. Oddziel rodzaj wielkości od liczby. Czy można ustalić N(X) z D2?
2. Porównaj D1 i D2. Czy zgodność liczbowego udziału 0,1 oznacza, że ilości X mają identyczne znaczenie? Wskaż mianowniki.
3. Z D3 można odtworzyć wartość liczbową zapisu w formacie ułamka f=0,1. Czy można go nazwać udziałem liczby żetonów bez dodatkowej informacji? Przygotuj ostrożną etykietę.
4. Z D4 wyznacz jedyny jawnie dostępny iloraz masy do objętości końcowej. Czy można wyznaczyć udział masowy? Podaj dwie dopuszczalne wartości całkowitego M większe lub równe M(X), skutkujące różnym udziałem masowym.
5. W nowej fikcyjnej karcie uzupełniono M całości D4 równą 25. Oblicz udział masowy i wskaż, który wcześniejszy iloraz pozostaje niezmieniony. Czy uzupełnienie pola zmieniło definicję wyniku M/V?
6. Przygotuj czterowierszowe streszczenie archiwum z nazwą wielkości, wartością oraz informacją czego nie ustalono. Nie przeliczaj na rzeczywisty wynik ekspozycji ani nie ustalaj jakiegokolwiek ryzyka.

## 🔄 Samosprawdzenie

[Klucz i rubryka samooceny](2_8_praktyka_funkcja_ulamka_klucz.md), [12 pytań z feedbackiem](2_8_praktyka_funkcja_ulamka_samosprawdzenie.gift) oraz [pakiet H5P](../h5p/2_8_praktyka_funkcja_ulamka.h5p) to odrębne, nieoceniane materiały. Pakiet zawiera cztery hotspoty, cztery kolejne plansze z autorskim GIF po 1,8 sekundy na kadr bez zapętlenia, trzy pytania i alternatywę tekstową. Został zweryfikowany statycznie; nie importowano ani nie potwierdzono renderowania w Moodle. Tekst i tabele umożliwiają samodzielną pracę bez ruchu, dźwięku lub koloru.

## 📚 Źródła i materiały audiowizualne

- [IUPAC, Gold Book – fraction](https://goldbook.iupac.org/terms/view/F02494), [mass fraction](https://goldbook.iupac.org/terms/view/M03722), [amount fraction](https://goldbook.iupac.org/terms/view/A00296), [volume fraction](https://goldbook.iupac.org/terms/view/V06643/html), EN, międzynarodowe definicje pojęć.
- [NIST, SP 330, Section 5](https://www.nist.gov/pml/special-publication-330/sp-330-section-5), EN, zapis ilorazów, konwencje i zastrzeżenia dotyczące skrótów.
- [Mass percent, Volume percent, Mass by volume percent](https://www.youtube.com/watch?v=FfwIi-w6Jvs), Khan Academy India – English, Ashish Shekhar, 11.11.2024, EN, Indie; rozróżnienie wielkości.
- [Mole Fraction, Molarity, Molality, ppm](https://www.youtube.com/watch?v=-vaG9JznhoE), Khan Academy India – English, Ashish Shekhar, 02.12.2024, EN, Indie, publiczny opis o nazwach ilości i udziałów.
- [Disoluciones Químicas – Molaridad, molalidad, fracción molar](https://www.youtube.com/watch?v=qsJX1QpLYLY), profesor10demates, 06.10.2021, ES; komentarz edukacyjny, nie źródło norm SI.

Odsyłacze zweryfikowano na poziomie publicznych metadanych, bez odtwarzania i bez potwierdzania licencji do reprodukcji. Są to fakultatywne materiały o terminologii; nie wykonuj opisywanych w nich doświadczeń. Wszystkie użyte tu liczby, zadania, SVG, PNG i GIF są autorskimi modelami papierowymi.

# 59.1 | 🎴 Zadanie oceniane: równoważność dwóch odczytów i granice odtwarzania kodu

Materiał do recenzji prowadzącego, powiązany z [tematem 59.1](../../59_1_medycyna_dermatologiczna_i_kosmetologia_medyczna.md) na poziomie rozumienia, że identyczna reprezentacja wybranej cechy nie dowodzi identyczności obiektu. Poniżej występują wyłącznie fikcyjne czteropolowe karty z punktami drukowanymi według jawnych matematycznych reguł. Nie ma rzeczywistych kosmetyków, skóry, oświetlenia, parametrów kolorymetrycznych, fotografii, organizmów, osób ani materiałów biologicznych. Nie uczymy wykonywania pomiarów, badania skóry, oceny zmysłów, rozpoznawania, zabiegu, doboru preparatu czy postępowania medycznego. Nie stosuj tych obliczeń do realnych próbek. Wszystko, co potrzebne do zadania, jest podane symbolicznie.

## 🎯 Oceniane umiejętności

Uczestnik odróżnia pełny opis czteropolowy od dwóch liczb wynikających z umownego odczytu. Umie przedstawić dwie różne karty o tym samym skrócie, wykazać różnicę po zastosowaniu innej reguły i wskazać, jakie zmiany kodu pozostają niewidoczne także w dwóch odczytach jednocześnie. Potrafi wyznaczyć parametryzację rodziny kart spełniających zadane równania; wyjaśni, kiedy połączenie odczytów umożliwia jednoznaczne odtworzenie i kiedy nawet pozornie wystarczająca liczba równań jest niewystarczająca. Rozpoznaje odrębne warunki rozwiązania w dziedzinie liczb rzeczywistych oraz kodów całkowitych nieujemnych. Zapisuje uczciwą notatkę o ograniczeniu zakresu i nie traktuje odtworzonego warunkowo kodu jako kolejnego odczytu.

Do wykonania zadania nie potrzeba żadnego sprzętu, aplikacji ani obserwowania koloru; wystarczy kartka, cztery komórki i arytmetyka. W każdym zadaniu pokazuj sposób rozumowania oraz podpis pod wynikiem. Są cztery stacje po sześć poleceń, razem 24 umowne punkty dydaktyczne (po jednym za polecenie). Oddaj odpowiedzi razem z uzasadnieniem; w zadaniu nie oceniamy wzroku, umiejętności klinicznych, praktyki kosmetologicznej ani kwalifikacji zawodowych. Odrębny [bank GIFT](../../question-bank/59_1.gift) zawiera dwanaście pytań do sprawdzenia rozumienia treści, a [H5P](../../h5p/59_1_rownowaznosc_dwoch_odczytow.h5p) jest pomocą do przygotowania przed zadaniem.

## 🧠 Trzy odczyty, cztery pola

W międzynarodowym słowniku CIE metamerami nazywa się odmienne widmowo bodźce barwne mające takie same trzy współrzędne w określonym systemie kolorymetrycznym. To przykład ogólniejszego problemu ograniczonej informacji: równość reprezentacji zależy od zastosowanego opisu. Nie jest to definicja równości wszystkich właściwości ani twierdzenie o reakcji dowolnego obserwatora. W zadaniu **nie odtwarzamy kolorymetrii**. Przyjmujemy zamiast niej proste odczyty algebraiczne fikcyjnego archiwum papierowych kart; badamy wyłącznie niejednoznaczność reprezentacji i warunki identyfikowalności.

Każda karta X zawiera cztery podpisane liczby (a,b,c,d), całkowite nieujemne. Pola nie mają jednostek fizycznych. Dwa sposoby skracania zapisu to:
- L(X)=(a+b,c+d), czyli dwie sumy wierszowe czteropolowej tabeli;
- M(X)=(a+c,b+d), czyli dwie sumy kolumnowe.
- Dodatkowy odczyt N(X)=(a,d) zapisuje dwa przeciwległe pola bez sumowania.
- Odczyt R(X)=(a−b,c−d) jest osobną regułą różnic wierszowych.

Każdy z czterech operatorów jest liniowy w matematycznym rozszerzeniu do liczb rzeczywistych. Oznacza to, że zastosowanie reguły po dodaniu dwóch wektorów daje sumę odpowiadających odczytów; mnożenie wektora przez liczbę zmienia odczyt o ten sam mnożnik. Dzięki temu równość L(X)=L(Y) zachodzi dokładnie wtedy, gdy L(X−Y)=(0,0). Zbiór wektorów znikających pod działaniem L to jądro L; nie jest to zbiór kart o zerowej liczbie punktów. Wektor różnic może zawierać wartości ujemne, choć oryginalne karty w grze są nieujemne.

Odczyt L nie widzi zmiany postaci (s,−s,t,−t). M nie widzi zmian (u,v,−u,−v), ponieważ pierwsze i trzecie pole zmieniają się przeciwnie, podobnie drugie i czwarte. Wspólne jądro zawiera wszystkie wektory Δ=(r,−r,−r,r). Taką zmianę nazywamy niewidoczną dla obu reguł, ale tylko w określonym modelu. Jeżeli Δ dodamy do karty, trzeba jeszcze sprawdzić, czy nowe pełne pola pozostają dopuszczalne w zadaniu. Nie każda zmiana algebraiczna łączy dwie rzeczywiste karty z przyjętej dziedziny; zakres całkowity i nieujemność są dodatkowymi warunkami.

Identyfikowalność: gdy dwa różne pełne opisy mogą dać identyczne wszystkie dostępne odczyty, informacja o pełnym opisie jest niejednoznaczna. Jeżeli zestaw odczytów ma wspólne jądro zawierające tylko wektor zerowy, na przestrzeni liniowej nie istnieją dwa różne opisy o takim samym odczycie. To nie dowodzi jednak, że każdy dowolny zestaw liczb w odczycie pochodzi od karty dopuszczalnej w grze. Jednoznaczność oznacza co najwyżej jedno rozwiązanie; istnienie wymaga zgodności równań, a kompletna rekonstrukcja kart całkowitych wymaga również kontroli dziedziny.

Połączenie L i M dostarcza czterech liczb, jednak nie są one całkowicie niezależne, bo obie sumy ich par są tym samym a+b+c+d. Dodatkowa informacja o jednym z przeciwległych pól może usunąć niewidoczną zmianę r. W przeciwieństwie do tego odczyt R łączy się z L inaczej: suma i różnica dwóch liczb ustalają każdą z nich oddzielnie. Takie połączenie może wskazać dokładnie jedną czwórkę rzeczywistą, lecz np. przy niezgodnej parzystości może nie istnieć żaden dozwolony kod całkowity. Nie chodzi o liczbę wierszy w raporcie, lecz o ich treść oraz warunki dziedziny.

### Mapa pojęć

![A i B to cztery kody dające równe L oraz M; zmiana jednej reguły odsłania różnice; dodatkowa liczba usuwa wspólne jądro; zgodność z dziedziną wymaga kontroli](../../materialy/59_1_rownowaznosc_dwoch_odczytow.svg)

```mermaid
flowchart TD
 A["🎴 Pełne cztery pola"] --> B["Reguła L lub M"]
 B --> C["Porównanie skrótów"]
 C --> D{"Czy różnica pełnych kodów znika?"}
 D -->|Tak| E["Równość w tym odczycie"]
 D -->|Nie| F["Różnica w tym odczycie"]
 E --> G["Sprawdź odrębną informację N lub R"]
 G --> H["Sprawdź jednoznaczność, zgodność i dziedzinę"]
```

Alternatywa tekstowa: najpierw ustal znaczenie operatorów, następnie policz każdą parę wartości z pełnego kodu. Równość pary po danym operatorze oznacza, że operator zeruje różnicę dwóch kodów. Inny operator może tę różnicę zachować. Dla próby odtworzenia pełnego kodu zbadaj, jakie różnice znikają we wszystkich dostępnych odczytach, czy równania są zgodne i czy rozwiązanie spełnia warunki wszystkich czterech pól.

## ✅ W. Przykład rozwiązany

Rozważmy X=(2,4,3,5) oraz Y=(3,3,2,6). Obie karty mają te same sumy wierszy L=(6,8) i kolumn M=(5,9). Różnica Y−X=(1,−1,−1,1) należy do wspólnego jądra. Można to sprawdzić wprost: 1−1=0, −1+1=0, a odpowiednie sumy kolumn również są zerowe. Nie ma żadnego uzasadnienia, by na podstawie tych dwóch zgodnych skrótów wybrać X zamiast Y.

Jeżeli zapis N wynosi (3,6), tylko Y daje taki odczyt spośród dwóch powyższych kart. Co więcej, z L=(6,8), M=(5,9) i a=3 możemy odtworzyć pełny kod bez ograniczania się do dwóch kandydatów: b=6−3=3, c=5−3=2, d=8−2=6. Druga kolumna M wynosi 3+6=9, a N daje (3,6), więc pełna czwórka jest zgodna.

Nie zawsze będzie potrzebny drugi składnik N, gdy znamy wszystkie wartości L i M oraz pierwsze pole a. Jeżeli odczyt N podaje d=7 przy a=3 i pozostałych wcześniejszych wartościach, powstaje sprzeczność: nie istnieje karta spełniająca wszystkie warunki. Nie wolno zmieniać cyfry 7 na 6 w fikcyjnym raporcie tylko po to, aby rozwiązać równania. Wniosek jest następujący: z dostępnego zakresu wynika warunkowo jedna czwórka, ale dodatkowy wpis wymaga wyjaśnienia, ponieważ nie jest z nią zgodny.

## 🧩 Stacja A. Dwie zgodności i trzecia różnica

| Karta | a | b | c | d |
|---|---:|---:|---:|---:|
| X | 2 | 4 | 3 | 5 |
| Y | 3 | 3 | 2 | 6 |
| Z | 4 | 2 | 3 | 5 |
| W | 2 | 4 | 4 | 4 |
| T | 2 | 5 | 3 | 4 |

A1. Uzupełnij tabelę L, M i N dla wszystkich pięciu kart. Przy każdym obliczeniu wpisz parę w kolejności zdefiniowanej w instrukcji. Nie zmieniaj kolejności kolumn, jeżeli w jednym odczycie większa liczba jest na drugim miejscu. Znaczenie pierwszej i drugiej liczby jest częścią skrótu.

A2. Zaznacz wszystkie karty dające ten sam L co X; osobno wszystkie dające ten sam M co X; na końcu znajdź część wspólną obu zestawów. Opisz, które karty pozostają nierozróżnialne dla obu operatorów i czy pomimo tego ich pełne wpisy są identyczne.

A3. Dla pary X i Z pokaż różnicę kodów oraz oblicz L(Δ) i M(Δ), przyjmując Δ=Z−X. Wykaż, że różnica może zniknąć w L, lecz zachować się w M. Nie opisuj tego jako zmiany samego operatora w czasie: obie karty są różne, operatorzy pozostają jawnie zdefiniowani.

A4. Dla pary X i T pokaż przeciwne zjawisko: zgodność M i różnicę L. Wskaż, której konkretnej sumy dotyczy różnica oraz dlaczego nie wolno wnioskować o pełnej zgodności na podstawie samego M. Jeśli podasz wektor X−T zamiast T−X, oznacz jawnie kierunek odejmowania i zachowaj spójność znaków.

A5. Skonstruuj szóstą kartę U=(a,b,c,d), nieidentyczną z X, zgodną z L i M dla X, lecz odmienną od Y i od wszystkich pozostałych wydruków z tabeli. Zachowaj nieujemne liczby całkowite. Udowodnij poprawność obu odczytów, a następnie oblicz N dla U i X. Pokaż, który odczyt rozróżnia te dwa kody.

A6. Przygotuj podpis katalogowy dla pary X,Y, odpowiadając osobno na pytanie o równość L i M oraz o identyczność pełnego kodu. Dodaj informację, że dopiero wskazanie dodatkowej cechy pozwala odróżnić oba zapisy. W podpisie nie nazywaj dwóch zgodnych odczytów pełnym dowodem tożsamości.

## 🧩 Stacja B. Rodzina rozwiązań zamiast jednej zgadywanej karty

W zagadce ujawniono L=(6,8), M=(5,9), a pełna karta nie jest widoczna. Dopuszczone są tylko liczby całkowite nieujemne. Przyjmij t=a.

B1. Wyraź b, c i d za pomocą t, korzystając kolejno z pierwszej pary L, pierwszej pary M i drugiej pary L. Sprawdź również drugą liczbę w M. Zapisz, czy dostarcza nowego warunku na t. Nie traktuj jej jako dowodu, że pełen układ musi mieć jedno rozwiązanie.

B2. Odkryj wszystkie dopuszczalne całkowite t, stosując warunek nieujemności osobno w każdym polu. Wypisz co najmniej trzy konkretne karty, w tym obie skrajne, i dla każdej oblicz L i M. Zapisz też rzeczywisty przedział t, gdyby dopuszczono liczby niecałkowite. Zaznacz, gdzie użyłeś dodatkowej konwencji dotyczącej dziedziny liczb.

B3. Ustal, czy pomiędzy dowolnymi rozwiązaniami z B2 występuje różnica r·(1,−1,−1,1). Pokaż na wybranych dwóch kartach wartość r. Wyjaśnij, dlaczego jeden rodzaj różnicy wystarcza do opisania całej rodziny rozwiązań, mimo że cztery pola mogą przyjmować różne wartości.

B4. Dołącz N=(3,6). Wyznacz t, sprawdź oba składniki N, wszystkie sumy L i M oraz przynależność do dziedziny. Następnie osobno rozważ N=(3,7): który warunek zostaje naruszony? Nie przedstawiaj niezgodnego układu jako przypadku „wielu rozwiązań”, jeśli w rzeczywistości nie ma żadnego.

B5. W innym katalogu podano L=(6,8), M=(5,10). Skontroluj możliwość pełnego kodu, zanim zaczniesz zgadywać cztery pola. Użyj sum wszystkich pól zapisanych na dwa sposoby, a potem wskaż, czy brak zgodności dotyczy niejednoznaczności rozwiązania czy jego istnienia.

B6. Redaktor sugeruje „mamy cztery liczby w odczytach L i M, a cztery niewiadome, więc wystarczy rozwiązać cztery równania”. Użyj B2 i B3 jako kontrprzykładu, wyjaśnij zależność między równaniami, a potem wskaż jedną dodatkową informację, która usuwa niewidoczną różnicę. Nie musisz używać algorytmu macierzowego; wystarcza rozumowanie symboliczne.

## 🧩 Stacja C. Inny odczyt: suma i różnica

W tym katalogu zamiast M podano operator R=(a−b,c−d). L i R dotyczą tej samej fikcyjnej karty.

C1. Wyprowadź wzory na a i b z pierwszych składników L i R, a na c i d z drugich. Zapisz dwie pary równań i pokaż, dlaczego dodawanie sumy i różnicy daje podwojone pole a, a odejmowanie daje podwojone pole b. Nie zakładaj, że dane są automatycznie zgodne z dziedziną.

C2. Rozwiąż zagadkę L=(7,9), R=(3,−1). Sprawdź odtworzony kod w obu operatorach oraz dziedzinie kart. Oblicz również M wynikający z odtworzonego kodu, lecz oznacz go jako wartość wyprowadzoną z modelu, a nie odrębny odczyt z nowego źródła.

C3. Rozważ L=(7,9), R=(2,−1). Wylicz wszystkie pola w dziedzinie rzeczywistej. Czy istnieje karta w całkowitych nieujemnych polach? Wskaż dokładny warunek arytmetyczny, który nie jest spełniony w pierwszym wierszu, i wyjaśnij, dlaczego zaokrąglenie nie naprawia problemu.

C4. Rozważ L=(7,9), R=(9,−1). Ponownie odtwórz kod, sprawdź dwa operatory, a potem sprawdź dziedzinę. Jak różni się problem C4 od C3? Zapisz właściwy komunikat o istnieniu rozwiązania tylko w rozszerzonej przestrzeni rzeczywistej.

C5. Pokaż, że wspólne jądro L i R składa się tylko z wektora zerowego: zadaj L(Δ)=(0,0), R(Δ)=(0,0), rozwiąż oba wiersze. Porównaj z wektorem (1,−1,−1,1) z B3. Czy ta różnica pozostaje ukryta pod działaniem R? Podaj odczyt R tej różnicy.

C6. Przygotuj porównawczą notatkę dla dwóch zespołów: jeden korzysta z L i M, drugi z L i R. Opisz, który zestaw ma niezerowe wspólne jądro, który może jednoznacznie odtworzyć kod rzeczywisty, oraz dlaczego nawet przy jednoznaczności trzeba sprawdzić istnienie dozwolonej karty. Nie nazywaj drugiej metody uniwersalnie lepszą; obie mają zdefiniowane cele w grze.

## 🧩 Stacja D. Niepełny odczyt a warunkowe odtworzenie

W ostatniej serii karta ma układ L i R, ale część liczb w wydruku została zasłonięta. D oznacza wariant opisu, nie cechę żadnego realnego obiektu.

| Opis | L_1 | L_2 | R_1 | R_2 |
|---|---:|---:|---:|---:|
| D1 | 6 | 8 | 2 | ? |
| D2 | 6 | 8 | ? | 2 |
| D3 | 6 | 8 | ? | ? |

D1. Dla D1 odtwórz parę a,b. Opisz wszystkie dopuszczalne pary c,d przy podanym L_2, nie zgadując R_2. Wypisz dwa różne przykłady pełnych kart, które spełniają odczyt D1. Oblicz ich niepokazane wartości R_2, określając je jako hipotetyczne.

D2. Dla D2 odtwórz parę c,d i wskaż niejednoznaczność a,b. Podaj dwa pełne kody odpowiednie dla tego opisu. Następnie sprawdź, czy te dwa kody muszą dawać jednakowy M; wskaż przykład, w którym M różni się, mimo że obie karty realizują wszystkie ujawnione liczby.

D3. Dla D3 wyznacz liczbę możliwych całkowitych nieujemnych kart. Skorzystaj z faktu, że a może być od zera do 6, c od zera do 8, zaś b i d są wyznaczone przez sumy. Wytłumacz, co oznacza niezależność wyboru a i c w tym **zbiorze możliwości**. Nie utożsamiaj jej ze stochastyczną niezależnością ani nie przypisuj wszystkim kartom prawdopodobieństw.

D4. Dla D1 w podsumowaniu dodatkowo podano N=(4,3). Wyznacz pełną kartę, a z niej R_2. Rozróżnij wartość R_2 otrzymaną jako dedukcję od informacji przeczytanej z wydruku. Czy podanie tej dodatkowej pary może rozstrzygnąć niejednoznaczność, mimo że nie ujawniono R_2?

D5. Osoba przygotowująca zbiór pomocniczy wypełnia wszystkie puste miejsca R zerem. Dla D3 utworzyłaby jedną kartę. Wypisz ją, a następnie skonstruuj drugą dopuszczalną kartę o tym samym oryginalnym L, lecz co najmniej jednej niezerowej różnicy R. Wyjaśnij, dlaczego uzupełnienie zerem ukrywa wielość rozwiązań i zmienia znaczenie zapisu.

D6. Przygotuj notatkę końcową w trzech wierszach: „ujawniony odczyt”, „warunkowa rekonstrukcja” oraz „nierozstrzygnięte pole”. Posłuż się D1 i wyjaśnij, co zmienia dodanie N. Zadbaj, aby osoba czytająca tylko tekst, bez grafiki, odtworzyła zarówno dopuszczalne możliwości, jak i fakt, że w oryginalnym wydruku R_2 nie było widoczne.

## 🎬 H5P i źródła

Pakiet H5P zawiera oryginalną interaktywną mapę czterech hotspotów, suwak czterech etapów, niemą animację GIF 300×160 (cztery klatki po 1,8 sekundy, bez pętli), tekstową alternatywę i trzy pytania z feedback. Porównaj odczyty, odsłoń wspólny wektor różnicy, odtwórz kod z sum i różnic, sprawdź ograniczenia przy brakującym odczycie. Możesz całkowicie pominąć ruchomy obraz i wykonać te same działania dzięki nieruchomej planszy oraz tekstowi. Pakiet sprawdzono statycznie, nie importowano ani nie potwierdzono renderu lub nawigacji klawiaturą w Moodle.

- [CIE e-ILV 17-23-008](https://cie.co.at/eilvterm/17-23-008), międzynarodowy słownik CIE S 017:2020, EN, pojęcie metameryzmu; nie jest to instrukcja rzeczywistej kolorymetrii.
- [MIT OpenCourseWare, Linear Algebra, Lecture 6](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-6-column-space-and-nullspace/index.html), Gilbert Strang, EN, 2010, jądro i obraz macierzy.
- [Uniwersytet Gdański, Przekształcenia liniowe](https://inf.ug.edu.pl/~mczechlewski/Przeksztalcenia_liniowe.pdf), PL, publiczne notatki, zadania jądra i obrazu; data dokumentu niepotwierdzona.
- [Uniwersytet Jagielloński, Lectures on Linear Algebra](https://chaos.if.uj.edu.pl/~karol/linear_algebra/), PL/EN, program wykładów, powiązanie wymiaru jądra i rzędu.

Multimedia, linki do publicznych stron, tylko metadane; nie kopiowano materiałów ani nie potwierdzono praw do ponownego użycia:
1. Gilbert Strang, MIT OpenCourseWare, [Lecture 6: Column space and nullspace](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-6-column-space-and-nullspace/index.html), EN, 2010, publiczny wykład; licencja serii MIT OCW z ograniczeniami, nie wykorzystano nagrania.
2. Antonio Sala, Universitat Politècnica de València, [Matrices, inversas, espacio nulo, pseudoinversas](https://personales.upv.es/asala/YT/V/matrix.html), ES, data niepodana, publiczna strona z wykładem; bez kopiowania, licencja niepotwierdzona.
3. Prof. Premananda Bera, IIT Roorkee/NPTEL, [Lecture 11: Linear Transformations](https://nptel.ac.in/courses/111107164/lesson/80371), EN, data niepodana, publiczna strona wykładu z jądrem i obrazem; dostęp do odtwarzania i licencja niepotwierdzone.

Diagramy i łamigłówki są autorskie. Nie uczymy realnej identyfikacji kosmetyków, skóry, właściwości optycznych ani oceny człowieka.

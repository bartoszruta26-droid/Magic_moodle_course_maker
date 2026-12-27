# 4.2. Praktyka formująca: różnica dyskretna i suma teleskopowa

## 🎯 Cel i granice

Rozdział 4.2 w planie kursu rozróżnia między innymi reprezentacje zależności dwóch wielkości. Ten niezależny zestaw uczy wyłącznie matematycznego związku między listą wartości na kolejnych kartach, różnicami tych wartości i informacją utraconą przy skróceniu zapisu. Nie posługujemy się rzeczywistymi krzywymi, badaniem, urządzeniem, jednostkami fizycznymi ani danymi medycznymi. Wszystkie liczby odnoszą się do fikcyjnych indeksów katalogu wystawy. Nie są przykładowymi wynikami badania. Nie wolno ich interpretować klinicznie, przeliczać na parametry fizjologiczne ani traktować jako instrukcji uzyskiwania lub oceny wyników. Zadanie nie jest oceniane stopniem.

Po pracy uczestnik powinien potrafić otrzymać różnicę między sąsiednimi zapisami, odtworzyć pełną listę z różnic i podanego wpisu początkowego, wyjaśnić skracanie sumy teleskopowej, wskazać brakujące założenie przy odtwarzaniu wnętrza listy oraz odróżnić poprawny rachunek od potwierdzenia pochodzenia danych.

## 📖 Dwie reprezentacje i warunek startowy

Przyjmijmy, że plansza katalogowa ma ponumerowane wiersze od zera do n. Wiersz i ma przypisaną umowną liczbę C(i), oznaczającą tutaj wyłącznie ocenę graficzną podaną przez autora planszy. Liczba nie opisuje zasobu, transferu przedmiotów ani ruchu osoby. Nie wprowadzamy modelu procesów biologicznych. Z tej ukończonej listy tworzymy drugą listę D(i) = C(i) − C(i−1). D(i) jest wartością różnicy przypisanej do przejścia między dwiema sąsiednimi pozycjami, a nie do samej pozycji. W szczególności istnieje pięć wpisów C przy czterech poprawnie zdefiniowanych różnicach. Pierwszej różnicy nie można utworzyć bez wskazania poprzednika.

Odjęcie kolejnych wartości usuwa wspólną stałą: jeśli wszędzie dodamy do C liczbę 7, różnice pozostaną identyczne. Odtworzenie oryginału z D wymaga więc dodatkowej informacji. Jeżeli znamy C(0), to kolejne C wyznacza wzór C(i)=C(0)+D(1)+...+D(i). Jeżeli znamy tylko jeden inny pełny wpis, możemy odzyskać pozostałe na lewo i na prawo, o ile wszystkie różnice i kolejność są znane. Nie wolno zakładać, że pierwsza widoczna liczba jest zerem. 

Suma wszystkich różnic ma szczególną postać:

(C(1)−C(0)) + (C(2)−C(1)) + ... + (C(n)−C(n−1)) = C(n)−C(0).

Każdy wewnętrzny składnik znosi się ze swoim odpowiednikiem o przeciwnym znaku. Dlatego nazywamy sumę teleskopową. Równość zachodzi dla dowolnej skończonej listy liczb ze znaną kolejnością. Nie stwierdza, jaki był kształt listy pomiędzy końcami. Można otrzymać taką samą sumę przy wielu listach i wielu zestawach różnic. Wniosek o sumie jest mocny, wniosek o drodze pomiędzy końcami pozostaje ograniczony.

![Cztery kroki: lista liczb, sąsiednie różnice, skrócenie składników i rekonstruowanie z początkiem](4_2_praktyka_roznica_teleskopowa.svg)

```mermaid
flowchart TD
 A["Pełna lista C"] --> B["Różnice sąsiednie D"]
 B --> C["Suma D = koniec minus początek"]
 B --> D{"Czy jest pełny wpis brzegowy?"}
 D -->|Tak| E["Odtwórz listę z różnic"]
 D -->|Nie| F["Pozostaw rodzinę list"]
```

Alternatywa: najpierw policz różnice, potem ich sumę. Znając jedną wartość listy i wszystkie poprawnie przypisane różnice, odzyskasz całą listę. Bez wartości kotwiczącej odzyskasz jedynie względne położenia. [Wizualne ćwiczenie H5P](../h5p/4_2_praktyka_roznica_teleskopowa.h5p) zawiera mapę z czterema punktami, serię faz, animację bez dźwięku i zadania z wyjaśnieniem. Wersja papierowa poniżej daje równoważną możliwość nauki bez animacji.

## 📝 Przykład rozwiązany krok po kroku

Fikcyjna redaktorka widzi pięć kart A–E, każda ma ustalony umowny indeks. Kolejność jest określona przez identyfikatory, nie przez sortowanie liczb. Oryginał podaje odpowiednio 8, 11, 6, 9, 14.

| Przejście | Lewy wpis | Prawy wpis | Różnica |
|---|---:|---:|---:|
| A–B | 8 | 11 | 3 |
| B–C | 11 | 6 | −5 |
| C–D | 6 | 9 | 3 |
| D–E | 9 | 14 | 5 |

Redaktorka sprawdza rachunek sumując 3−5+3+5=6. To tyle samo co 14−8. Nie dodaje wszystkich indeksów, ponieważ pyta o zmianę pomiędzy skrajnymi zapisami. Następnie rekonstruuje listę: z 8 otrzymuje 11, po dodaniu −5 otrzymuje 6, później 9 i na koniec 14. Gdy ktoś skopiuje wyłącznie D do innego katalogu i zacznie od 20, otrzyma listę 20,23,18,21,26. Jest arytmetycznie zgodna z tą samą listą różnic, lecz nie odtwarza oryginalnych indeksów. Brak wartości startowej tworzy wiele możliwych rozwiązań.

Zauważmy też, że druga lista 8,9,10,12,14 ma taką samą zmianę pomiędzy końcami, ale różnice 1,1,2,2. Suma różnic jest nadal 6. Zatem zarówno suma końcowa, jak i pełna lista różnic są poprawnymi sposobami opisu, lecz mają różną zawartość informacyjną. Zapis „te same różnice” jest silniejszy od „ta sama suma”, a „te same różnice i ta sama kotwica”, przy ustalonej kolejności, wystarcza do identyczności list.

## 🧩 Sześć stacji papierowych

Przygotuj kartkę do każdego zadania. Oznaczenie „?” oznacza brak informacji, nie liczbę zero. Przy każdej stacji zapisz oryginalne identyfikatory, wynik i jedno ograniczenie wniosku. Nie używaj rzeczywistych zbiorów, programów do urządzeń ani pomiarów. Takie podejście ma ćwiczyć język opisu i kontrolę matematycznej spójności.

### Stacja 1. Od wartości do różnic

Katalog Alfa podaje dla A,B,C,D,E,F wartości 15,21,18,18,10,17. Drugi wydruk ma te same identyfikatory, ale wartości 18,24,21,21,13,20. Oblicz i podpisz wszystkie różnice w obu wydrukach, używając konwencji prawa minus lewa. Na marginesie zapisz liczbę oryginalnych wpisów i liczbę różnic. Ustal, czy obydwa wydruki mają ten sam początek, koniec, sumę różnic oraz pełną listę różnic. Zapisz, jaka informacja znika przy przejściu do drugiej reprezentacji. Następnie pokaż trzeci możliwy wydruk z identycznymi różnicami, ale początkiem 4. Wyjaśnij różnicę między stwierdzeniem „identyczne liczby” a „identyczne zmiany”. Odpowiedź powinna zawierać zarówno konkretne wyliczenia jak i słowne uzasadnienie, dlaczego żadne różnice nie wykryją wspólnego przesunięcia.

### Stacja 2. Odzysk z dowolnej kotwicy

Dostajesz pięć kart G,H,I,J,K. Wiesz, że różnice w tej kolejności wynoszą −3, 5, 0, −2. Jedynym zachowanym pełnym indeksem jest I=12. Narysuj tabelę z pięcioma pustymi komórkami, wpisz kotwicę i odtwórz liczby zarówno w lewo, jak i w prawo. Za każdym razem nazwij operację i jej kierunek. Sprawdź odtworzony wynik przez ponowne liczenie różnic i przez skróconą sumę. Czy zapisanie tylko sumy różnic i I=12 wystarczyłoby do takiego odtworzenia? Zaproponuj alternatywną listę z tą samą kotwicą i sumą, ale innymi różnicami. Nie przedstawiaj wymyślonej alternatywy jako oryginału. Opisz, dlaczego znajomość kotwicy w środku nie stanowi problemu, gdy pozostałe łącza są dokładnie znane.

### Stacja 3. Jedna suma, różne wnętrze

Redaktor porównuje trzy kompletne listy oznaczone P,Q,R,S,T:

| Lista | P | Q | R | S | T |
|---|---:|---:|---:|---:|---:|
| M | 2 | 9 | 4 | 12 | 8 |
| N | 2 | 3 | 5 | 7 | 8 |
| O | 5 | 12 | 7 | 15 | 11 |

Porównaj sumy różnic, poszczególne różnice i wartości. Przy każdej parze list wskaż, co się zgadza, a czego nie można utożsamić. Dla każdej listy wyznacz środkowy składnik R i sprawdź, czy można go poznać z samej sumy i punktów skrajnych. Utwórz jeszcze jedną listę o skrajnych wartościach 2 i 8, zawierającą co najmniej jedną różnicę równą zero i co najmniej jedną dodatnią. Dla takiej listy pokaż własne skracanie teleskopowe, zapisując składniki ze znakami. Zakończ krótkim komentarzem redakcyjnym: które twierdzenie można zweryfikować z zestawienia końców, a które wymaga pełnej treści.

### Stacja 4. Przerwa w sąsiedztwie

Oryginał zawiera siedem pozycji U,V,W,X,Y,Z,AA. Zachowana lista to 3, 8, ?, ?, 11, 14, 9. Dla których przejść rzeczywiście można obliczyć różnice? Oblicz znaną zmianę pomiędzy V i Y, podając, że dotyczy łącznie trzech przejść. Zapisz dwa różne warianty wartości W i X, które zgadzają się z zachowanymi wpisami. Dla każdego podaj trzy różnice wewnątrz brakującego fragmentu. Czy znalezienie jednego rozwiązania potwierdza, że jest to pierwotna lista? Zapisz najkrótszy uzupełniony raport, który zachowuje zarówno znane wartości, jak i nieznane wnętrze fragmentu. Nie zastępuj nieznanych wartości arbitralnymi zerami. Odpowiedź powinna wyjaśniać, dlaczego różnica pomiędzy niesąsiednimi zachowanymi wierszami jest prawidłowa, ale nie jest różnicą pojedynczego przejścia.

### Stacja 5. Zmiana kolejności i znaku

Wersja archiwalna ma kolejność A,B,C,D o indeksach 10,7,13,9. Drugi pracownik posortował identyfikatory w kolejności D,C,B,A. Trzeci zachował A,B,C,D, ale odjął prawą liczbę od lewej. Oblicz listę różnic każdej wersji. Napisz, czy lista drugiego pracownika jest dokładnie odwrotną listą pierwszego, czy wymaga także zmiany znaków. Oblicz sumy różnic trzech wersji. Następnie porównaj drugi i trzeci wydruk: czy identyczność ich sum oznacza zgodność poszczególnych przejść? Oznacz każdą różnicę parą identyfikatorów, żeby sprawdzić, czy porównywane są te same przejścia. Zaproponuj jasną legendę, którą trzeba umieścić obok listy różnic, aby uniknąć cichego mieszania konwencji.

### Stacja 6. Zgodność lokalna i globalna

W papierowym katalogu zachowano oryginalne wpisy K,L,M,N,O: 5,7,4,10,13. W kopii listy różnic podano 2,−1,4,3. Najpierw porównaj sumę kopii z różnicą skrajnych wartości oryginału. Potem ponownie policz każdą różnicę z oryginalnej listy. Zaznacz pozycje niezgodne i określ, jak ich błędy wiążą się ze sobą w sumie. Odtwórz listę na podstawie kopii oraz K=5, porównaj każdy wpis z oryginałem. Wskaż, czy zgodność początku i końca wystarczyła do wykrycia problemu. Napisz dwuzdaniowy raport: najpierw wskaż, jaka globalna kontrola zakończyła się prawidłowym wynikiem, następnie opisz, czego ona nie potwierdza. Oddziel arytmetykę od pytania, który dokument ma potwierdzone pochodzenie. 

## 📚 Źródła i multimedia

- OpenStax, [Calculus Volume 2, Key Equations, rozdział 1](https://openstax.org/books/calculus-volume-2/pages/1-key-equations), EN, 2016, podręcznik akademicki. Powiązanie wartości początkowej, przyrostu i końca w twierdzeniu o zmianie netto. Tutaj używamy wyłącznie skończonego rachunku algebraicznego; nie utożsamiamy danych dyskretnych z ciągłą funkcją.
- [Suma de series telescópicas](https://www.youtube.com/watch?v=y5uGmF_8vQk), Maria José Martínez Uso, Universitat Politècnica de València, Hiszpania, ES, 03.11.2019. Materiał wideo pokazuje znoszenie składników w szeregach; dla naszej skończonej listy nie są potrzebne warunki zbieżności.
- [Telescoping sums](https://www.youtube.com/watch?v=lD0ST5ta3_Q), Lorenzo Sadun, EN, 23.12.2012, wideo. Pojęcie skracania składników; nie wykorzystuj opisu filmu jako źródła naszych znaków, sprawdź je własnym rachunkiem. Region afiliacji niepotwierdzony.
- [Introducing the fundamental theorem of calculus and accumulation functions](https://en.khanacademy.org/v/fundamental-theorem-of-calculus), Khan Academy, USA, EN, data niepotwierdzona, wideo edukacyjne rozszerzające ideę akumulacji. 

Zweryfikowano publiczne metadane odsyłaczy 27.12.2026; nie potwierdzono odtwarzania, dostępności regionalnej, napisów ani praw do kopiowania. W materiale nie użyto cudzych obrazów ani nagrań. Zobacz [osobny klucz](4_2_praktyka_roznica_teleskopowa_klucz.md) i [samosprawdzenie](4_2_praktyka_roznica_teleskopowa_samosprawdzenie.md).
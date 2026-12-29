# 6.4. Pracownia pojęciowa: zależność od miejsca i od kierunku

> Samodzielne, nieoceniane ćwiczenie uzupełniające słownictwo teoretyczne związane z punktem „Powięzi” w module 6. Nie stanowi pełnej lekcji badania tkanek miękkich.

## 🎯 Zakres i cele

W tekstach o strukturach przestrzennych pojawiają się pojęcia jednorodności, niejednorodności, izotropii i anizotropii. Dwa z nich dotyczą odniesienia do położenia, a dwa do orientacji. W codziennym języku słowo „jednakowy” może opisywać dowolne z tych odniesień. Aby zrozumieć argument teoretyczny, trzeba więc ustalić, **co pozostaje stałe i co porównujemy**. Ta pracownia pokazuje, że jednolity rozkład przestrzenny nie gwarantuje jednakowego opisu w różnych kierunkach, a jednakowy opis w każdym kierunku nie gwarantuje jednakowości między miejscami.

Materiał dotyczy całkowicie fikcyjnych papierowych plansz wystawy. Nie przedstawia rzeczywistych tkanek, powięzi, mięśni, obrazów anatomicznych, materiałów biologicznych, przypadków pacjentów, urządzeń, sił, manipulacji, palpacji lub pomiarów. Żadne liczby nie mają jednostek fizycznych i nie są danymi eksperymentalnymi. Nie przewidujemy reakcji organizmu, nie uczymy procedur, terapii, rozpoznawania zaburzeń ani oceny człowieka. Terminologia naukowa służy wyłącznie czytaniu tekstów teoretycznych. Przed wykorzystaniem w rzeczywistym nauczaniu wymagana recenzja specjalisty.

Po ukończeniu pracy potrafisz:

- rozróżniać porównanie w dwóch miejscach przy tej samej orientacji od porównania w jednym miejscu przy odmiennych orientacjach;
- odczytać wszystkie cztery możliwe kombinacje w jawnie określonym modelu;
- oddzielić zgodność w podanym zbiorze orientacji od twierdzenia o wszystkich możliwych kierunkach;
- wykazać na kontrprzykładach, że średnia lub wybrana przekątna tabeli nie zachowuje pełnej informacji;
- formułować zdania ograniczone do definicji, wybranej cechy, obszaru i informacji zawartej w modelu.

## 1. Fundament: dwie osie niezależne pojęciowo

W mechanice ośrodków ciągłych jednorodność odnosi się do niezależności określonych własności od miejsca, zaś izotropia do niezależności od orientacji w punkcie. Rozróżnienie opisuje między innymi materiał dydaktyczny Texas A&M University o relacjach konstytutywnych oraz podręcznik akademicki University of Alberta. Teoria materiałów rzeczywistych jest znacznie bogatsza niż nasz dyskretny model. Nie będziemy rozpatrywać żadnych rzeczywistych własności mechanicznych; zamiast nich autor scenariusza umieszcza na kartce arbitralne etykiety liczbowe według określonej reguły.

Niech F(p,k) oznacza przypisaną wartość papierowego symbolu w polu p dla umownego kierunku k. Pole nie jest punktem rzeczywistego ciała, a kierunek nie oznacza działania siły; są to dwa niezależne indeksy tabeli. Rozróżniamy dwie własności idealnie opisanego zbioru.

| Symbol | Warunek w modelu | Co pozostaje stałe podczas porównania? |
|---|---|---|
| J — jednorodność względem miejsca | w każdym ustalonym kierunku wszystkie pola mają tę samą etykietę | kierunek |
| H — niejednorodność względem miejsca | w co najmniej jednym ustalonym kierunku istnieją dwa pola z różnymi etykietami | kierunek |
| I — izotropia w zakresie kierunków modelu | w każdym ustalonym polu wszystkie podane kierunki mają tę samą etykietę | pole |
| A — anizotropia w zakresie kierunków modelu | w co najmniej jednym ustalonym polu dwa podane kierunki mają różne etykiety | pole |

Nie utożsamiamy izotropii pełnej własności fizycznej z równością w kilku kierunkach. Jeśli tabela obejmuje tylko poziom i pion, równość tych dwóch kolumn nie pozwala ustalić, co dzieje się po przekątnej. Jeżeli autor definiuje wszystkie dopuszczalne orientacje jako dwa symbole H i V, możemy mówić o niezależności względem tych dwóch symbolicznych orientacji **w tym modelu**. Jeżeli autor tylko pokazał dwa kierunki, inne pozostają nieopisane. Rozdzielamy własność zadanej reguły od ograniczenia opisu dostępnego dla czytelnika. 

### Cztery możliwości

Można skonstruować cztery proste papierowe tabele. W każdej są dwa pola P i Q oraz dwa kierunki U i V. Liczby są arbitralnymi etykietami.

| Model | P/U | P/V | Q/U | Q/V | Opis w zakresie tabeli |
|---|---:|---:|---:|---:|---|
| X | 5 | 5 | 5 | 5 | J oraz I |
| Y | 2 | 6 | 2 | 6 | J oraz A |
| Z | 2 | 2 | 6 | 6 | H oraz I |
| W | 2 | 6 | 4 | 8 | H oraz A |

W Y każda kolumna ma jednakowe wartości między polami; jednak w każdym pojedynczym polu U różni się od V. W Z każdy wiersz jest stały względem kierunku, ale w tej samej kolumnie różnią się pola. Zatem pojęcia nie są synonimami. W W odmienności dotyczą obu osi, a w X żadnej. W tych czterech konstrukcjach porównuje się te same rodzaje znaków przy identycznej konwencji określania orientacji.

Nie jest to klasyfikacja kliniczna ani model właściwości jakiejkolwiek tkanki. Wartość 2 nie jest „gorsza” niż 6. W zadaniach nie ma oczekiwanych wartości, odchyleń od normy, zaleceń i progów. Równość oraz różnica są po prostu matematycznymi relacjami pomiędzy etykietami.

![Cztery odrębne kombinacje: stałość obu osi, zmiana kierunku, zmiana położenia, obie zmiany.](mapa.svg)

~~~mermaid
flowchart TD
 F["🧩 F: papierowa tabela"]
 F --> P["📍 Porównaj miejsca, zachowaj kierunek"]
 F --> K["↔️ Porównaj kierunki, zachowaj miejsce"]
 P --> J["J lub H w zadanym zakresie"]
 K --> I["I lub A w zadanym zakresie"]
 J --> X["Zapis dwóch niezależnych odpowiedzi"]
 I --> X
~~~

Alternatywa tekstowa: najpierw ustalamy, czy porównywane wartości różnią się między miejscami przy tym samym kierunku. Osobno pytamy o różnice między kierunkami w tym samym miejscu. Zapis dwóch odpowiedzi jest potrzebny, ponieważ jedna nie wyznacza drugiej. Diagram nie przedstawia żadnego badania materiału ani człowieka.

## 2. Rozwiązany przykład

Autor podał pełną tabelę modelu z trzema polami P, Q, R i trzema kierunkami X, Y, Z.

| Pole | X | Y | Z |
|---|---:|---:|---:|
| P | 3 | 7 | 5 |
| Q | 3 | 7 | 5 |
| R | 3 | 7 | 5 |

Wybierz kierunek X i porównaj P, Q, R: wszystkie mają 3. W kierunku Y wszystkie mają 7; w Z wszystkie mają 5. Zatem w pełnym zakresie tej papierowej tabeli zachodzi J. Wybierz teraz pole P: X=3 i Y=7 różnią się. Różnica wystarcza do wykazania A w podanym modelu. Nie potrzebujemy informacji o średniej. Z tabeli wynika więc J/A. Jeżeli ktoś policzy wspólną średnią w wierszach i otrzyma 5, to nie oznacza, że każdy kierunek ma wartość 5.

Zmodyfikujmy jedynie opis R na (4,8,6). Teraz w kolumnie X nie wszystkie pola mają tę samą wartość. W modelu pojawiło się H, a A nadal zachodzi. Zmiana jednego aspektu nie gwarantuje zmiany drugiego. Przykład przygotowano od początku jako opowieść o tabeli. Nie jest rezultatem zadania pomiarowego ani próbą ustalenia własności rzeczywistych struktur.

## 3. Sześć stacji papierowych

Pracujemy na podanych tabelach i regułach. Nie wprowadzamy dodatkowych orientacji, jeżeli nie zawiera ich zadanie. Gdy wymagane jest podanie kontrprzykładu, tworzymy tylko symboliczną tabelę zgodną z warunkiem matematycznym. Nie naśladujemy danych rzeczywistych.

### Stacja I — cztery klasy bez hierarchii

Każdy z czterech wymyślonych katalogów zawiera pełny zbiór trzech pól i dwóch kierunków.

| Katalog | P/U | P/V | Q/U | Q/V | R/U | R/V |
|---|---:|---:|---:|---:|---:|---:|
| A | 4 | 4 | 4 | 4 | 4 | 4 |
| B | 1 | 9 | 1 | 9 | 1 | 9 |
| C | 1 | 1 | 5 | 5 | 9 | 9 |
| D | 1 | 9 | 5 | 6 | 9 | 3 |

Dla każdego katalogu zapisz po jednej literze z J/H oraz I/A. W razie różnicy podaj konkretną parę wartości. Przy stałości wskazuj, który zbiór porównujesz. Na koniec ułóż tabelę 2×2, w której każda komórka odpowiada jednej kombinacji. Umieść w niej właściwy katalog, nie uznając żadnej komórki za wyższą lub lepszą. 

Porównaj B z C. Czy w obu istnieją pewne równości i pewne różnice? Dlaczego klasyfikacja mimo tego jest odwrotna? W B zwróć uwagę na stałość położenia oraz zmienność kierunku, a w C odwrotnie. Zapisz dwa zdania, które nie używają słowa „równomierny” bez dopowiedzenia zakresu. 

### Stacja II — pełna reguła a ograniczona tabela

Autor podał wartości dla trzech kierunków X, Y, Z oraz dwóch pól P, Q. W katalogu A część danych nie jest opisana.

| Katalog | P/X | P/Y | P/Z | Q/X | Q/Y | Q/Z |
|---|---:|---:|---|---:|---:|---|
| A | 3 | 3 | ? | 3 | 3 | ? |
| B | 3 | 3 | 7 | 3 | 3 | 7 |
| C | 3 | 3 | 7 | 3 | 3 | 8 |
| D | 3 | 3 | 3 | 3 | 3 | 3 |

Dla B, C i D klasyfikuj pary J/H oraz I/A. Dla A zachowaj pytanie o Z. Czy stwierdzenie „P i Q są zgodne we wszystkich podanych kierunkach” ma inne znaczenie niż „P i Q są zgodne we wszystkich trzech dopuszczalnych kierunkach”? Sformułuj ograniczony wniosek, który jest prawdziwy przy każdej z trzech przedstawionych opcji uzupełnienia A. 

Porównaj B z C: czy sama zmiana jednego nieopisanego pola może wpływać na odpowiedź o jednorodności? Porównaj B z D i wyjaśnij, jak nieujawniona wartość wpływa na odpowiedź dotyczącą orientacji. Wymień wniosek, którego nie wolno wyciągnąć z samej równości X i Y. Zadanie nie polega na planowaniu dodatkowych pomiarów; brakujące liczby podano wyłącznie jako fikcyjne alternatywy.

### Stacja III — utrata informacji w średniej

Przygotowano trzy kompletne tabele, każda ma dwa pola P i Q oraz kierunki U i V. 

| Katalog | P/U | P/V | Q/U | Q/V |
|---|---:|---:|---:|---:|
| X | 5 | 5 | 5 | 5 |
| Y | 1 | 9 | 1 | 9 |
| Z | 1 | 9 | 9 | 1 |

Dla każdej oblicz dwie średnie wierszowe, a potem dwie średnie kolumnowe. Nie traktuj średniej jako nowej obserwacji. Porównaj X i Y: czy średnie dla P oraz Q odróżniają te modele? A czy takie średnie wystarczają do wykazania niezależności od kierunku? W Z średnie wierszowe i kolumnowe są równe 5. Sprawdź jednak konkretne wartości w wierszach i kolumnach. 

Sformułuj jeden argument pokazujący, że jednakowe średnie kolumnowe nie dowodzą J, i drugi pokazujący, że jednakowe średnie wierszowe nie dowodzą I. Użyj tabeli Z. Wyjaśnij, dlaczego poprawna średnia nie jest „błędna”, a mimo to nie rozstrzyga odrębnego pytania o strukturę. Nie oceniamy dokładności przyrządu, tylko to, co traci się podczas zastąpienia tabeli skrótem.

### Stacja IV — przekątna zmienia dwa czynniki naraz

Poniższa tabela jest kompletnym opisem dwóch pól i dwóch orientacji.

| Pole | U | V |
|---|---:|---:|
| P | 2 | 8 |
| Q | 5 | 2 |

Wypisz wszystkie cztery porównania, w których zmienia się jeden indeks: P/U z Q/U, P/V z Q/V, P/U z P/V oraz Q/U z Q/V. Zaznacz, które porównują miejsca, a które kierunki. Napisz, czy różnice występują na obu osiach.

Teraz rozważ porównanie P/U z Q/V. Obydwie wartości są równe 2. Czy ta para pozwala wykazać stałość wobec miejsca przy tej samej orientacji? Czy pozwala wykazać stałość względem orientacji w tym samym miejscu? Wyjaśnij, że w porównaniu zmieniły się dwa indeksy jednocześnie. Zbuduj drugi kontrprzykład, w którym wartości P/U i Q/V są różne, lecz cały model jest J i A. Możesz skorzystać z modelu Y z rozwiązania. Dlaczego sama różnica na przekątnej nie dowodzi H? W zakończeniu opisz dwa niezależne rodzaje porównań z podanej tabeli zamiast wnioskować z jednej przekątnej.

### Stacja V — zamiana symboli orientacji i pola

Autor opisał model:

| Pole | U | V |
|---|---:|---:|
| P | 2 | 6 |
| Q | 2 | 6 |

Redaktor zmienia jedynie nazwy orientacji w całej tabeli: kolumna U otrzymuje nazwę V, a V nazwę U. Nie zmienia żadnej relacji w tabeli. W osobnym wariancie redaktor zmienia nazwy pól P i Q. 

Zapisz obie tabele po zmianie nazw. Czy klasyfikacje J/H i I/A zmieniają się? Czy zmieniła się wartość zapisana pod nazwą U? Wyjaśnij, dlaczego trzeba odróżnić zmianę oznaczeń od zmiany relacji między symbolami. W zadaniu nie obracamy rzeczywistego materiału ani przyrządu. Przepisujemy tylko etykiety.

W trzecim, odmiennym wariancie zmień nazwy U i V wyłącznie w wierszu Q i rozpatrz powstałą tabelę jako inny papierowy opis z niespójną konwencją. Czy nadal można bez dodatkowych założeń porównać obie kolumny jako ten sam kierunek? Zapisz, czego brakuje, aby przywrócić wspólne znaczenie oznaczeń. Nie utożsamiaj pozornej różnicy w niespójnie podpisanej tabeli z faktem o rzeczywistym obiekcie. 

### Stacja VI — precyzyjne streszczenie

Redaktor wystawy otrzymał zapis P: X=4, Y=8, Q: X=4, Y=8, R: X=4, Y=8. Kierunek Z nie jest opisany, a szerszy obszar poza P, Q, R pozostaje poza scenariuszem. 

Sporządź krótką kartę z pięcioma polami: cecha opisywana, zbiór miejsc, zbiór kierunków, wniosek względem obu osi, granice. Zapisz dwa wnioski o tym, co faktycznie zawiera tabela, i dwa o tym, czego nie ustala. Następnie popraw cztery zdania: „Wzór jest wszędzie jednakowy, więc orientacja nie ma znaczenia”, „Wszystkie kierunki są opisane”, „Średnia 6 dowodzi niezależności”, „Brak wartości Z oznacza, że jej wartość wynosi zero”. W każdym przypadku wskaż konkretny kontrprzykład z wcześniejszej stacji.

Ostatnie zdanie powinno podkreślać, że symboliczna tabela nie jest opisem właściwości biologicznych lub mechanicznych. Nie uczymy w tym zadaniu metod oceny tkanek ani czynności terapeutycznych. Zamiast tego ćwiczymy język zrozumienia teoretycznych odrębności, z pełnym poszanowaniem nieznanych informacji.

## 4. Słownik i materiały

**Położenie** — umowne miejsce na planszy. **Orientacja** — odrębny indeks papierowej tabeli. **Jednorodność** — w określonym modelu niezależność opisu od miejsca. **Izotropia** — niezależność od kierunku w punkcie; w ćwiczeniu sprawdzamy tylko podane symboliczne kierunki. **Niejednorodność** i **anizotropia** — odpowiednie zależności, dla których można podać konkretną różnicę w ramach modelu. **Zakres danych** — wskazane elementy i ich znaczenie, a nie wszystkie możliwe wartości.

[H5P: cztery kombinacje](kombinacje.h5p) zawiera punkty interaktywne, cztery etapy i animację oraz pytania z feedbackiem. Alternatywa statyczna to powyższe tabele i [klucz](klucz-miejsca.md). Pakiet sprawdzono statycznie, nie zaimportowano do Moodle.

Źródła terminologii: [Texas A&M University, Constitutive relations](https://mechanics.tamu.edu/wp-content/uploads/2016/10/Lecture-07-constitutive-relations-1.pdf), [University of Alberta, Classification of Material Mechanical Response](https://engcourses-uofa.ca/books/introduction-to-solid-mechanics/constitutive-laws/classification-of-material-mechanical-response/). Wartości i ilustracje są autorskimi fikcyjnymi modelami. Źródła służą wyłącznie zrozumieniu definicji, nie stosowaniu mechaniki do tkanek ani wykonywaniu prób. [Karta źródeł i mediów](media-miejsca.md).

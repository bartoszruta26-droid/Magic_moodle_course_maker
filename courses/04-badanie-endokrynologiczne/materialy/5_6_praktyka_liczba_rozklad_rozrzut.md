# 5.6 — Papierowa loteria znaków: liczba zdarzeń, oczekiwanie i rozrzut

🧩 **Materiał formujący, nieoceniany do samodzielnej pracy** w module 5, temat 5.6. Powiązanie edukacyjne: zrozumienie, że pojedyncza liczba zliczonych znaków nie jest tym samym co rozkład możliwych liczb, a zmienność może występować nawet przy niezmienionej regule zliczania. Nie odnosimy liczb do żadnego badania, obrazu, urządzenia, promieniowania, preparatu, ciała ani rzeczywistych danych. Nie omawiamy procedur, ustawień, diagnoz, leczenia, progów ani decyzji klinicznych. Wszystkie przykłady to hipotetyczne papierowe naklejki w pracowni graficznej. Nie trzeba niczego losować fizycznie. Wystarczy wypisać możliwe ciągi i policzyć je według podanej abstrakcyjnej reguły.

Czas orientacyjny 155 minut, w tym 115 minut pięciu samodzielnych pracowni. Wystarczą papier i ołówek. Litery zastępują kolor. Nie jest wymagany komputer ani aplikacja. Klucz służy wyłącznie samodzielnej informacji zwrotnej, nie ocenie ani zaliczeniu. Zadania nie stanowią instrukcji pomiarowej.

## Cele kształcenia

- Odróżniać pojedynczą możliwość, uporządkowany ciąg wyników oraz liczbę wystąpień wskazanego znaku w całym ciągu.
- Wyznaczać rozkład liczby wystąpień dla prostego, skończonego papierowego modelu, w którym jawnie zadano niezależność oraz stałe prawdopodobieństwo.
- Rozumieć wartość oczekiwaną jako wynik modelu wielu powtórzeń, a nie obietnicę wyniku w konkretnej próbie.
- Porównywać rozrzut liczb i rozrzut udziałów przy różnej liczbie prób, nie mieszając jednostek ani nie ustanawiając progów interpretacji.
- Rozpoznać, kiedy warunek niezależności lub stałości prawdopodobieństwa nie jest spełniony; przygotować odmienny model o tej samej wartości oczekiwanej.

## 📐 Teoria — zdarzenie i liczba zdarzeń

Wyobraź sobie pracownię projektującą serie naklejek. Każda hipotetyczna pozycja w arkuszu otrzymuje jeden z dwóch znaków: A albo B. Reguła zabawy stanowi, że na każdej pozycji A jest tak samo prawdopodobne jak B, wynik jednej pozycji nie determinuje drugiej, a liczba pozycji w arkuszu jest z góry ustalona. Nie jest to opis żadnego fizycznego generatora; wszystkie możliwości są zdefiniowane matematycznie. Jeśli arkusz ma trzy pozycje, uporządkowane ciągi to AAA, AAB, ABA, ABB, BAA, BAB, BBA, BBB. Każdy ma dokładnie trzy znaki. Liczba A w danym ciągu może wynosić zero, jeden, dwa lub trzy.

Ciągi AAB, ABA i BAA są trzema odmiennymi możliwościami o tej samej liczbie A. Gdy widzimy jedynie liczbę dwa, nie możemy odtworzyć położenia znaków. Gdy mamy pełny ciąg, możemy obliczyć liczbę A. Taka utrata informacji następuje przy przejściu od bogatszego zapisu do agregatu. Z drugiej strony, jeśli pytanie dotyczy tylko liczby A, to nie ma potrzeby zachowywania pełnego ciągu w odpowiedzi. Najważniejsze jest zrozumienie, jak zdefiniowano zmienną, nie przypisywanie agregatowi dodatkowych cech.

W tradycyjnej terminologii rozkładu dwumianowego nazywa się jeden wynik „sukcesem”, a drugi „porażką”. Tutaj unikamy tej językowej oceny: A i B są dwoma równorzędnymi znakami w grze, żaden nie jest lepszy. Wybór A jako liczonej kategorii jest umowny. OpenStax przedstawia rozkład dwumianowy jako model ze stałą liczbą prób, dwoma wynikami, stałym prawdopodobieństwem określonej kategorii i niezależnością. Wykorzystujemy wyłącznie te matematyczne definicje, nie przykłady z rzeczywistych badań. 

Przy n niezależnych pozycjach oraz prawdopodobieństwie A równym p prawdopodobieństwo konkretnego uporządkowanego ciągu zawierającego k liter A wynosi p do potęgi k razy (1−p) do potęgi n−k. Liczba możliwych miejsc dla k znaków A wynosi „n nad k”, inaczej liczbę kombinacji. Prawdopodobieństwo liczby k jest sumą prawdopodobieństw rozłącznych ciągów dających tę liczbę. W równoprawdopodobnym przypadku p=1/2 można po prostu policzyć wszystkie 2 do potęgi n ciągi i podzielić przez tę liczbę liczbę interesujących możliwości. Dla p różnego od 1/2 nie wszystkie ciągi mają jednakową wagę, choć ciągi o tej samej liczbie A mają tę samą wagę w tym modelu.

### Oczekiwanie i zmienność

Wartość oczekiwana to suma iloczynów możliwej wartości liczby A i jej prawdopodobieństwa. W modelu dwumianowym jest równa np. Może być niecałkowita pomimo że każda realizacja liczby A jest całkowita. Na przykład n=3 i p=1/2 daje oczekiwanie 3/2, a przecież arkusz nie może zawierać pół naklejki. Oczekiwanie opisuje model, a nie jeden konkretny arkusz. Nie zaokrąglamy go do całkowitej wartości i nie stwierdzamy, że taki wynik musi wystąpić. 

Wariancja jest średnią ważoną kwadratów odchyleń od wartości oczekiwanej. W modelu dwumianowym wynosi np(1−p), a odchylenie standardowe jest jej pierwiastkiem. W zadaniach korzystamy głównie z wariancji, aby nie potrzebować przybliżonych rachunków. Wariancja ma jednostkę kwadratu jednostki zliczania. Jeśli zamiast liczby pojawień A obliczamy udział tej liczby w n próbach, wartości oczekiwanej udziału odpowiada p, natomiast wariancja udziału wynosi p(1−p)/n. Wynika to ze skalowania: dzielenie zmiennej przez n dzieli jej odchylenia przez n, a ich kwadraty przez n². 

W bezwzględnych liczbach rozrzut może zatem wzrastać, podczas gdy w liczbach względnych maleje. To nie jest twierdzenie o rzeczywistym urządzeniu ani decyzja o pożądanej liczbie prób. To wynik określonej reguły matematycznej. W modelu z inną zależnością pomiędzy pozycjami powyższa zależność może nie obowiązywać. Nie wolno automatycznie korzystać z wzoru na wariancję liczby, jeśli nie ma przesłanek do przyjęcia rozkładu dwumianowego.

| Wielkość | Co oznacza w grze |
|---|---|
| n | ustalona liczba pozycji |
| p | zadane prawdopodobieństwo A w jednej pozycji |
| k | konkretna możliwa liczba A |
| p(k) | prawdopodobieństwo liczby k we wszystkich ciągach |
| E(X) | oczekiwana liczba, średnia modelowa |
| Var(X) | oczekiwany kwadrat odchylenia |
| X/n | udział A w pojedynczym arkuszu |

![Cztery warstwy liczby znaków: ciąg, liczność, rozkład, oczekiwanie](../assets/5_6_praktyka_liczba_rozklad_rozrzut.svg)

*Diagram własny, tekstowo: dwa znaki A/B, trzy pozycje, osiem ciągów; liczby A 0–3 z wagami 1/8,3/8,3/8,1/8. Oczekiwanie wynosi 3/2. Nie jest to symbol zliczeń urządzenia.*

```mermaid
flowchart TD
 A[🅰️ A albo B w jednej pozycji] --> B[🗂️ Uporządkowane ciągi]
 B --> C[🔢 Liczba A w ciągu]
 C --> D[📊 Rozkład liczby A]
 D --> E[📏 Oczekiwanie]
 D --> F[📐 Rozrzut]
 E --> G[📝 Opis założeń modelu]
 F --> G
```

Alternatywa: najpierw ustal możliwości w każdej pozycji; wypisz uporządkowane ciągi; zlicz A w każdym; utwórz rozkład liczby A; oblicz wartość oczekiwaną i rozrzut; opisz założenia.

## Rozwiązany przykład

Trzy pozycje, p=1/2, niezależność. Osiem możliwych ciągów:

| Liczba A | Ciągi | Prawdopodobieństwo |
|---:|---|---:|
| 0 | BBB | 1/8 |
| 1 | ABB, BAB, BBA | 3/8 |
| 2 | AAB, ABA, BAA | 3/8 |
| 3 | AAA | 1/8 |

Suma prawdopodobieństw wynosi 1. Oczekiwanie: 0×1/8+1×3/8+2×3/8+3×1/8=12/8=3/2. Wariancję można policzyć ze wzoru 3×1/2×1/2=3/4. Sprawdzenie z tabeli: skrajne 0 i 3 są oddalone od 3/2 o 3/2, każde waży 1/8. Środkowe 1 i 2 są oddalone o 1/2, każde waży 3/8. Łącznie 2×(9/4)×(1/8)+2×(1/4)×(3/8)=3/4.

Jeżeli w osobnym arkuszu zaobserwowano BBB, jest to możliwy wynik tego modelu. Nie dowodzi on, że p=0 ani że regułę zmieniono. Jeżeli otrzymano AAA, również jest to możliwe. Model nie wyznacza konkretnej kolejności wyników. Oczekiwanie 3/2 nie musi nigdy wystąpić jako pojedyncza liczba A. 

## 🛠️ Pracownia 1. Cztery pozycje i wszystkie ciągi (20 minut)

Arkusz ma cztery pozycje, p=1/2, niezależność. Wypisz wszystkie ciągi A/B jako czteroliterowe zapisy. Uporządkuj je według liczby A, tworząc pięć grup od 0 do 4. Możesz zastosować tabelę z jednym wierszem na ciąg. Policz wielkość każdej grupy, następnie zapisz jej udział we wszystkich szesnastu ciągach. Sprawdź, czy suma prawdopodobieństw wynosi 1.

Oblicz wartość oczekiwaną z tabeli i sprawdź przez wzór np. Oblicz wariancję jako średnią ważoną kwadratów odchyleń od wartości oczekiwanej. Rozdziel końcowe wyniki od wartości konkretnego ciągu. Wskaż przykładowy ciąg, w którym liczba A jest najmniejsza i największa. Czy brak A w jednym możliwym arkuszu narusza regułę gry? Uzasadnij na podstawie listy możliwości.

Na koniec wyobraź sobie, że odczytano jedynie liczbę dwa. Ile uporządkowanych ciągów jest z nią zgodnych? Czy możesz jednoznacznie ustalić pierwszą literę? Wypisz dwa różne ciągi spełniające ten sam warunek, o odmiennym pierwszym znaku. Znając liczbę nie odzyskasz automatycznie wzoru przestrzennego czy kolejności.

## Pracownia 2. Zmienione wagi, niezmieniona lista (25 minut)

Arkusz teraz ma trzy pozycje, ale modelowe prawdopodobieństwo A wynosi 1/4, B wynosi 3/4. Niezależność pozostaje. Lista ośmiu ciągów jest identyczna jak w rozwiązanym przykładzie, lecz zmieniają się ich wagi. W pierwszej tabeli wpisz prawdopodobieństwo każdego uporządkowanego ciągu jako ułamek o mianowniku 64. Następnie zsumuj wagi według liczby A. 

Porównaj prawdopodobieństwo ciągu AAB z prawdopodobieństwem dowolnego ciągu zawierającego dokładnie dwa A. Czy oba pytania mają ten sam licznik? Wyjaśnij różnicę między wskazanym położeniem znaków i samą liczebnością. Następnie oblicz oczekiwane X i wariancję wzorem oraz z tabeli. Zachowaj dokładne ułamki. 

Przypuśćmy, że ktoś błędnie przypisał każdemu ciągowi po 1/8, ponieważ ich liczba nie zmieniła się. Wskaż dwa konkretne ciągi, których rzeczywiste wagi modelowe są różne, i zapisz różnicę w ułamkach. Czy samo wypisanie przestrzeni możliwości wystarcza do ustalenia ich wag? 

## Pracownia 3. Więcej pozycji, dwa rodzaje rozrzutu (25 minut)

Porównaj trzy modele A, B i C, wszystkie z p=1/2 oraz niezależnością. Liczby pozycji wynoszą odpowiednio n=4, n=16, n=36. Dla każdego wyznacz oczekiwaną liczbę A, wariancję liczby, odchylenie standardowe liczby, oczekiwany udział, wariancję udziału i odchylenie standardowe udziału. Wyniki można podać jako dokładne ułamki.

Na dwóch osobnych wykresach papierowych zaznacz oczekiwanie i odchylenie standardowe: najpierw dla liczby, potem dla udziału. Nie traktuj odcinka jednego odchylenia jako gwarantowanego zakresu, przedziału ufności ani normy. Wskaż, dlaczego oczekiwanie liczby i udziału mają inne skale. Czy wzrost odchylenia liczby jest zgodny ze spadkiem odchylenia udziału? Zapisz krótki wniosek odnoszący się wyłącznie do założeń modelu.

W każdym modelu wypisz konkretną możliwą wartość X o udziale równym 3/4. Porównaj liczby A. Następnie wypisz dla dwóch pierwszych modeli możliwą wartość X równą dokładnie oczekiwaniu. Czy wystąpienie takiej liczby jest pewne? Jak można pokazać istnienie innego wyniku bez obliczania całego rozkładu?

## Pracownia 4. Ta sama średnia, inne zależności (25 minut)

Arkusz ma cztery pozycje. Zamiast niezależnej reguły wprowadzamy dwa odrębne hipotetyczne modele. Model W: cały ciąg jest AAAA lub BBBB, każdy z prawdopodobieństwem 1/2. Model R: ciąg jest AABB lub BBAA, każdy z prawdopodobieństwem 1/2. W obu każda pozycja osobno ma prawdopodobieństwo A równe 1/2. Wypisz rozkłady X dla obu modeli i oblicz wartość oczekiwaną oraz wariancję z definicji. Porównaj z dwumianowym modelem czteropozycyjnym z pracowni 1.

W modelu W, kiedy pierwsza pozycja jest A, jakie znaki muszą znajdować się na dalszych pozycjach? W modelu R, kiedy pierwsza pozycja jest A, które pozycje koniecznie są B? Czy prawdopodobieństwo A w pojedynczej pozycji wystarcza, aby ustalić prawdopodobieństwo całego ciągu? Wykaż brak niezależności na konkretnym porównaniu prawdopodobieństwa dwóch pierwszych pozycji jednocześnie A z iloczynem dwóch prawdopodobieństw brzegowych.

Zapisz, które modele mają tę samą wartość oczekiwaną oraz które różną wariancję. Wyjaśnij, dlaczego wzór np(1−p) dla dwumianowego nie powinien być stosowany bezpośrednio do W ani R. Uczymy się rozpoznawać zakres formuły, nie rekonstruować fizycznych mechanizmów.

## Pracownia 5. Hipotetyczny zapis a model (20 minut)

W notatniku zapisano wyniki pięciu niezależnie rozważanych papierowych arkuszy po cztery pozycje: liczby A równe 0,2,1,4,3. Liczby zostały wymyślone na potrzeby zadania. Nie wiadomo, czy powstały w modelu dwumianowym, czy według innej reguły. Oblicz sumę A, średnią liczby A, średni udział A oraz rozkład liczebności obserwowanych pięciu wyników. Porównaj średnią z oczekiwaniem dla modelu n=4,p=1/2. 

Czy zgodność tych średnich dowodzi niezależności i stałości p? Wyjaśnij, dlaczego nie wolno rozstrzygać reguły powstawania znaków z samych pięciu liczb. Wymyśl model, który daje z góry dokładnie wskazany ciąg pięciu wyników, i drugi model, w którym takie wyniki są możliwe, ale niepewne. Odróżnij konstrukcję ilustracyjną od wniosku na podstawie danych.

W osobnej notatce „wszystkie próby miały liczbę A równą 2” również rozważ różnicę pomiędzy modelem R z pracowni 4 a modelem dwumianowym. Przygotuj krótkie streszczenie, które podaje opis wyników, jawnie wskazuje brak informacji o regułach i nie przypisuje przyczyn. Nie wyznaczaj żadnego progu, nie rozwiązuj zadania jako testu statystycznego ani oceny klinicznej.

## 🎬 Materiały uzupełniające

- [OpenStax Introductory Statistics 2e: Binomial Distribution](https://openstax.org/books/introductory-statistics-2e/pages/4-3-binomial-distribution), EN, Rice University, definicje matematyczne i wariancja.
- [OpenStax Introductory Business Statistics 2e, podręcznik](https://assets.openstax.org/oscms-prodcms/media/documents/Introductory_Business_Statistics_2e_-_WEB.pdf#page=324), EN, przeliczenie wariancji proporcji.
- [Khan Academy: Expected value of binomial distribution](https://www.youtube.com/watch?v=SqcxYnNlI3Y), EN, USA, 2009, dokładny dzień niepotwierdzony.
- [Universitat Politècnica de València: Binomial distribution 31/71](https://www.youtube.com/watch?v=lpEpH_QxGBs), EN, Hiszpania, Andrés Camacho García, 30.09.2019; matematyczne przykłady kostek.
- [Matma Z Pasją: Schemat Bernoulliego](https://www.youtube.com/watch?v=JoPXb8aLGro), PL, 21.11.2023, materiał matematyczny.

Sprawdzono publiczne metadane 27.12.2026, nie odtwarzano materiałów. Licencje filmów niepotwierdzone; tylko linki bez kopiowania. Źródła dotyczą matematyki, nie medycyny.

[Klucz i samoocena](5_6_praktyka_liczba_rozklad_rozrzut_klucz.md) • [12 pytań samosprawdzenia](5_6_praktyka_liczba_rozklad_rozrzut.gift) • [H5P cztery warstwy liczby](../h5p/5_6_praktyka_cztery_warstwy_rozkladu.h5p).
Cztery hotspoty, cztery fazy przewijane, opcjonalna krótka jednokrotna animacja GIF, trzy pytania i sprzężenia zwrotne. Tekst i klucz są pełną alternatywą bez grafiki ani myszy. Weryfikacja statyczna pakietu, bez importu do Moodle i bez potwierdzenia renderu. Materiał do recenzji dydaktycznej.

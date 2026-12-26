# 5.3. Praktyka formująca: strzałka, składowa, zwrot osi i niepełny opis

**Kurs badania endokrynologicznego, moduł 5 – diagnostyka obrazowa, temat 5.3.** Samodzielna pracownia matematyczna odnosząca się do ograniczeń przedstawiania kierunku w obrazie. W zadaniach nie ma rzeczywistych przepływów, naczyń, tkanek, aparatów, parametrów badań, wyników medycznych ani zaleceń. Wszystkie strzałki są liniami na kartce, liczby oznaczają jednostki kratki, nie prędkość, dawkę czy inną miarę kliniczną. Nie wykonujemy żadnego badania. Ćwiczenie nie uczy ustawiania urządzeń, korekcji kątowej ani interpretacji rzeczywistych obrazów Dopplera.

🎯 **Cel:** wyjaśnić różnicę między całą strzałką a jej podpisaną składową w ustalonym układzie, pomóc rozpoznać zmianę znaku po odwróceniu samej osi oraz niejednoznaczność opisu, gdy widoczna jest tylko jedna składowa. To bezpieczna umiejętność czytania reprezentacji geometrycznej. Przydaje się szczególnie w nauce, że wynik opisany jako składowa zależy od konwencji przedstawienia, a brak jednej informacji nie oznacza zera. Nie pozwala jednak wnioskować o rzeczywistym przepływie krwi czy sprawności jakiegokolwiek narządu.

Przygotuj kartkę w kratkę, ołówek, linijkę (opcjonalnie) i opis dwóch prostopadłych osi. Wystarczą zwykłe dodawanie, odejmowanie i twierdzenie Pitagorasa. [Klucz do samodzielnej pracy](5_3_praktyka_strzalka_skladowa_klucz.md) i [samotest](5_3_praktyka_strzalka_skladowa_samotest.md) pozwalają sprawdzić wynik bez wpisywania oceny. [H5P](../h5p/5_3_praktyka_mapa_skladowych.h5p) przedstawia cztery pola odkrywane interaktywnie, cztery fazy, krótką jednorazową animację i trzy pytania wraz z informacją zwrotną. Opis tekstowy pozwala wykonać pracę bez oglądania animacji; nie ma testu w realnym Moodle.

## 1. Cztery odrębne informacje

OpenStax w podręczniku *University Physics*, §2.2, opisuje składowe wektora poprzez różnice współrzędnych początku i końca. Na płaszczyźnie z osią x w prawo i y w górę strzałka od (1,2) do (4,6) ma składowe (3,4). Długość geometryczna wynosi 5 jednostek kratki, a nie 7, ponieważ składowe są prostopadłe. Opis „+3 na osi x” nie zawiera informacji o składowej y. Strzałka o składowych (3,0) i strzałka (3,4) mają taką samą wartość x, ale różnią się długością i kierunkiem. Podręcznik rachunku różniczkowego OpenStax §2.3 omawia rzut jako przedstawienie części wektora w określonym kierunku. W naszym ćwiczeniu ograniczamy się do osi prostopadłych i neutralnego papierowego przykładu. Nie przenosimy zależności na pomiar medyczny.

Przyjmij cztery oznaczenia: **V** – cała geometryczna strzałka (od początku do końca); **S** – składowa względem określonej osi; **Z** – zwrot dodatni tej osi; **B** – brak składowej lub opisu orientacji. Jeżeli patrzymy na tę samą strzałkę, ale oś x nazwiemy dodatnią w lewo, wartość składowej poziomej zmieni znak. Sama strzałka się nie odwróciła, a jej długość jest niezmieniona. Jeżeli natomiast przy tym samym układzie zamienimy punkt początkowy i końcowy, obie składowe zmienią znak, a sama strzałka rzeczywiście ma przeciwny zwrot. To dwa różne przekształcenia. W modelu, w którym zmieniono jednocześnie oś i samą strzałkę, znak jednej składowej może wrócić do tej samej wartości mimo obu zmian.

Niepełny zapis należy odróżnić od składowej równej zero. Jeżeli strzałka jest pionowa, jej pozioma składowa w przyjętym układzie wynosi zero. Jeżeli zapisano wyłącznie wartość pionową, pozioma jest nieustalona, niekoniecznie zerowa. Przy jednej znanej składowej można narysować wiele strzałek. Obliczenie całej długości wymaga dodatkowej informacji, np. obu składowych w tym samym układzie. Na rysunku wykonanym w umownym układzie nie zgaduj, że brakujące dorysowanie to fizyczna zmiana. Wszystkie wnioski ograniczamy do matematyki papierowych figur.

![Autorska mapa V, S, Z, B: strzałka, rzut na oś, odwrócenie zwrotu osi i niepełny opis](../assets/5_3_praktyka_mapa_skladowych.svg)

```mermaid
flowchart TD
 V["↗ V: początek i koniec strzałki"] --> S["S: odczyt względem osi"]
 S --> Z["Z: gdzie jest zwrot dodatni?"]
 Z --> B{"Znane obie składowe?"}
 B -->|tak| D["Pełny opis geometryczny"]
 B -->|nie| U["Nie wyprowadzaj pełnej długości"]
```

Alternatywa: najpierw ustal początek i koniec strzałki. Zapisz, względem której osi odczytujesz składową i gdzie jest jej zwrot dodatni. Sprawdź, czy obie składowe są znane, zanim obliczysz pełną długość. Gdy brakuje metadanej, ogranicz wniosek. Diagram nie dotyczy naczyń, krwi ani urządzeń.

## 2. Przykład rozwiązany 🧩

Strzałka P od punktu (2,1) do punktu (5,5) w układzie standardowym R ma składowe (3,4). Długość wynosi pierwiastek z (9+16), czyli 5. W układzie L ta sama kartka ma oś x dodatnią w lewo, a y nadal w górę. Składowe tej samej strzałki to teraz (−3,4), długość nadal 5. Możemy zachować punkty źródłowe w układzie R i opisać transformację, albo przepisać współrzędne punktów w układzie L z odpowiednimi znakami. Nie wolno mieszać współrzędnych początku z układu R i końca z L.

Jeżeli odwrócimy strzałkę P w układzie R, otrzymamy (−3,−4), a nie (−3,4). Zmiana samego znaku składowej poziomej nie wystarcza do ustalenia, który z opisów otrzymano. Jeśli odbiorca zobaczy tylko „−3”, nie zna pełnego położenia. Może to być składowa pozioma dowolnej strzałki z góry lub z dołu. Nie można z niej odzyskać drugiej składowej bez dalszej informacji. W tym modelu R i L to umowne nazwy rysunków, nie oznaczenia urządzeń medycznych.

## 3. Pięć zadań samodzielnych

### Zadanie 1. Od punktów do składowych (10 minut)

Sześć kartek zawiera papierowe strzałki w tym samym układzie R. W każdej oś x dodatnia jest w prawo, y w górę. Współrzędne podano w jednostkach kratki.

| Karta | Początek | Koniec |
|---|---|---|
| A | (1,1) | (4,5) |
| B | (3,2) | (0,6) |
| C | (2,5) | (2,1) |
| D | (0,0) | (3,0) |
| E | (4,3) | (0,0) |
| F | (1,1) | (1,1) |

Dla każdej oblicz składowe jako koniec minus początek, a następnie długość geometryczną. Ustal, które karty mają równą długość, lecz odmienne składowe. Które mają składową x=0, które y=0, a która ma obie równe zero? Narysuj A i B na oddzielnych układach oraz opisz strzałki słowami. Zaznacz, że jednakowa długość nie oznacza identycznej strzałki. W przypadku F zwrot nie jest określony, bo długość jest zerowa. Nie przypisuj F kierunku „na prawo” wyłącznie dlatego, że rysunek jest standardowo opisany osią x.

### Zadanie 2. Zmiana układu a zmiana strzałki (12 minut)

Ustal składowe czterech strzałek w R, w L oraz po faktycznym odwróceniu strzałki w R. Wszystkie liczby odnoszą się do tych samych papierowych punktów.

| Strzałka | Składowe w R |
|---|---|
| G | (4,3) |
| H | (−4,3) |
| I | (0,5) |
| J | (−3,−4) |

R→L zmienia zwrot osi x, a y pozostaje bez zmian. Dla każdej karty zapisz L=(−x,y), odwrócona R=(−x,−y) oraz odwrócona L=(x,−y). Sprawdź, czy długość pozostaje taka sama. Ustal, kiedy zmianie R→L nie odpowiada zmiana zapisanego x, i uzasadnij wynik przy I. Zapisz przykład dwóch różniących się opisów, które odnoszą się do tej samej strzałki, oraz dwóch różnych strzałek. Opisz, czemu składowa x sama nie rozróżnia L od odwróconej R. Nie traktuj tych przekształceń jako ustawienia parametru urządzenia; to wyłącznie zmiany podpisu papierowych osi.

### Zadanie 3. Jedna składowa, wiele długości (10 minut)

Pięć kartek ma x=3 w układzie R. Pierwsze trzy mają odpowiednio y=0,4,−4, czwarta ma y=?, a piąta ma y=8. Oblicz długości kart z pełnymi danymi. Wskaż parę o takich samych długościach, ale innym zwrocie w pionie. Czy z samego x=3 można rozstrzygnąć, że strzałka ma długość 3? Jaki dodatkowy warunek jest potrzebny, aby długość wynosiła 3? Dla kartki z brakiem y zaproponuj dwa matematycznie możliwe uzupełnienia wraz z długościami, wyraźnie zapisując, że nie są odczytane. Nie wpisuj średniej y ani domyślnego zera. Narysuj karty (3,0) i (3,4) i zaznacz na obu tę samą składową poziomą.

### Zadanie 4. Mieszanie osi w tabeli (12 minut)

Fikcyjna tabela eksportu zawiera składowe z dwóch umownych układów. Obie kolumny powinny opisywać tę samą strzałkę, a znak „?” oznacza brak podstawy.

| Karta | x | układ x | y | układ y |
|---|---:|---|---:|---|
| K1 | 3 | R | 4 | R |
| K2 | −3 | L | 4 | L |
| K3 | −4 | L | 3 | R |
| K4 | 4 | ? | −3 | R |
| K5 | 0 | L | 5 | L |
| K6 | −3 | R | ? | L |

Przepisz wszystkie pełne, ocenialne pary do R (y nie zmienia znaku między R/L). Nie zmieniaj znaku w kolumnie y. K4 nie ma opisu osi x, K6 nie ma wartości y, więc zachowaj odpowiednie braki. Dla K4 pokaż dwa warunkowe opisy w R, zależnie od tego, który układ byłby właściwy. Dla K6 wyjaśnij różnicę między brakiem y a y=0. Podaj, ile par da się bezpośrednio ujednolicić na podstawie zapisanych warunków oraz które karty mają identyczne składowe po ujednoliceniu. Nie korzystaj z informacji o długości do wymyślania brakującej orientacji.

### Zadanie 5. Opis wykresu bez nadinterpretacji (12 minut)

Fikcyjna tablica ma dwa obrazy: A opisuje strzałkę (3,4) w R, a B jedynie składową x=−3 w układzie L. Podpis autora brzmi „wektor B zmienił zwrot i ma długość 3”. Wykaż, dlaczego żaden z tych dwóch wniosków nie wynika z opisu. Przelicz znaną składową B do R, lecz zachowaj brak y. Zaproponuj co najmniej trzy strzałki zgodne z tą samą wartością x w R, w tym strzałkę identyczną z A oraz dwie odmienne. Dla każdej podaj pełną długość geometryczną. Przygotuj nowy podpis porównawczy zawierający V/S/Z/B, a także pytanie do fikcyjnego autora o brakującą informację. Napisz drugi podpis, który stanowi tekstową alternatywę dla grafiki, bez konieczności widzenia koloru, samej strzałki lub legendy. Zakończ zdaniem, w którym ograniczysz wniosek do modelu i wykluczysz interpretację kliniczną. Nie wykonuj pomiaru na obrazach medycznych.

## 4. Źródła i materiały wielojęzyczne

- [OpenStax, University Physics Volume 1, Coordinate Systems and Components of a Vector, §2.2](https://openstax.org/books/university-physics-volume-1/pages/2-2-coordinate-systems-and-components-of-a-vector), 2016, EN; definicja składowych i osi. [Polskie wydanie Fizyka dla szkół wyższych, tom 1](https://assets.openstax.org/oscms-prodcms/media/documents/Fizyka_dla_szko%C5%82_wyzszych_Tom_1.pdf), PL; rozkład na składowe, wydanie dostępne w bibliotece OpenStax.
- [OpenStax, Calculus Volume 3, The Dot Product, §2.3](https://openstax.org/books/calculus-volume-3/pages/2-3-the-dot-product), EN, 2016; pojęcie składowej w określonym kierunku.
- [Khan Academy, Introduction to vector components](https://www.youtube.com/watch?v=hJkKADcQWj0), 28.04.2021, EN, film matematyczny o różnicach współrzędnych.
- [Khan Academy, Vector components from magnitude and direction](https://www.youtube.com/watch?v=MkFbisCyjFc), 13.01.2016, EN, film edukacyjny o składowych.
- [KhanAcademyPoPolsku, Rozkład wektora na składowe](https://www.youtube.com/watch?v=0eUxZkRSMDU), Katarzyna Kowalczyk-Murynka, Centrum Fizyki Teoretycznej PAN, 26.07.2018, PL; opis deklaruje CC NC-BY-SA bez podanej wersji. Link bez kopiowania.

Metadane i opisy zweryfikowano 26.12.2026, nie potwierdzono odtworzenia filmów, napisów ani pełnego zakresu licencji. Nie kopiowano materiałów, grafik ani chronionej muzyki. Oryginalny schemat i H5P stanowią autorskie ilustracje geometrii papierowej. Pakiet wymaga recenzji dydaktycznej i weryfikacji technicznej, nie był importowany do Moodle.

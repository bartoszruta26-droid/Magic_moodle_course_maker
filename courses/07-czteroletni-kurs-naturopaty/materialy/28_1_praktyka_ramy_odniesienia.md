# 🧭 28.1 — Warsztat: położenie znaku a zmiana układu odniesienia

**Ćwiczenie formujące, bez oceniania**, samodzielna praktyka po temacie 28.1. Cel całego pakietu: 3500 słów. To nie jest instrukcja badania neurologicznego. Wszystkie kwadraty, litery i liczby oznaczają wyłącznie wymyśloną planszę z wystawy edukacyjnej. Nie opisują człowieka, części ciała, obrazu medycznego, wyniku badania ani lokalizacji uszkodzenia. Nie wykonujemy żadnych prób na osobach. Zadaniem jest nauczenie się precyzyjnego przekazywania informacji przestrzennej na papierze.

## 🎯 Umiejętność

Po warsztacie potrafisz zachować tożsamość nieruchomego znaku mimo zmiany początku lub kierunku osi, obliczyć współrzędne w dwóch uzgodnionych opisach i rozpoznać, kiedy podpis nie rozstrzyga wybranej orientacji. Wspólny opis ma umożliwić innemu uczniowi samodzielne odtworzenie układu. Kompetencja łączy się z porządkowaniem obserwacji i bezpiecznym przekazywaniem informacji określonym w programie 28.1. Nie rozszerza uprawnień klinicznych.

Zapis współrzędnych jest umową. Liczby bez podpisanej osi nie wskazują samodzielnie miejsca. Wyobraź sobie makietę wystawy: tabliczka A stoi na przecięciu dwóch linii siatki. Oryginał makiety ma osie x i y, początek O, oraz jednostkę jednego pola. Można narysować drugi arkusz z początkiem P, gdzie w pierwszym arkuszu P=(2,1). Kierunki osi pozostają identyczne. W nowym arkuszu A ma liczby mniejsze o odpowiednie współrzędne początku. To nie jest przemieszczenie A. Zmieniło się miejsce, od którego liczymy.

Jeszcze inny arkusz może ustawić dodatnią oś u w kierunku starej osi y, a dodatnią v w kierunku przeciwnym do starej osi x. Przy wspólnym początku współrzędne znaku (x,y) stają się (u,v)=(y,-x). Nie musisz zapamiętywać wzoru mechanicznie: odtwórz strzałki i odczytaj liczbę kroków zgodnie z podpisem. Jeśli nowy początek leży w P=(a,b), najpierw ustal odległości ze znakami od P, następnie zapisz zgodnie z nowymi osiami. W omawianej konwencji u=y-b i v=-(x-a).

| Pojęcie | Co zachowujesz w opisie |
|---|---|
| Identyfikator | A pozostaje A nawet po zmianie liczb |
| Początek | O albo P, współrzędne P w uzgodnionym arkuszu |
| Oś i znak | Kierunek dodatni oraz kolejność podania pary |
| Jednostka | Jedno umowne pole, bez wielkości fizycznych |
| Stan makiety | Wersję planszy i informację o ewentualnym faktycznym przesunięciu |

Własna infografika: ![Cztery karty układów: oryginał, początek P, obrócone osie i kontrola odwrotna](28_1_praktyka_ramy_odniesienia.svg).

~~~mermaid
flowchart LR
 A["Znak w planszy A"] --> B["Początek i osie"]
 B --> C["Oblicz nowy opis"]
 C --> D["Odtwórz stary opis"]
 D --> E{"Zgodność i właściwy identyfikator?"}
 E -->|tak| F["Dwa opisy jednego znaku"]
 E -->|nie| G["Sprawdź ramę i wersję"]
~~~

Alternatywa tekstowa: najpierw ustal znak i wersję planszy, potem początek oraz kierunki obu osi, wykonaj zmianę opisu, a na końcu odtwórz opis pierwotny. Niezgodność oznacza konieczność wyjaśnienia umowy lub stanu makiety, nie automatycznie ruch znaku.

## 📝 Przykład rozwiązany (przesunięty początek i obrót)

Makieta v1 zawiera trzy nieruchome znaczniki A=(4,3), B=(1,3), C=(4,-1) w arkuszu O. W arkuszu P początek leży w O=(2,1), osie zachowują kierunek. Zapisujemy A=(2,2), B=(-1,2), C=(2,-2). Aby sprawdzić, dodajemy do każdej pary (2,1). Otrzymujemy z powrotem wszystkie trzy położenia. Uczniowie nie mogą wyciągnąć wniosku, że A przemieściło się o dwa pola: wszystkie znaki pozostają na tej samej makiecie.

W arkuszu R o tym samym początku P przyjmujemy osie u zgodną z y, v przeciwną do x. A daje (2,-2), B=(2,1), C=(-2,-2). Zapis C pokazuje, że dwa ujemne znaki w R nie muszą oznaczać dwóch ujemnych liczb w O. Kontrola odwrotna: x=a-v, y=b+u. Dla B x=2-1=1, y=1+2=3. Wspólny identyfikator i numer wersji planszy pozwalają zestawić zapis z oryginałem.

Zauważ relację A i B: w O różnica A-B wynosi (3,0); w P ta sama różnica; w R wynosi (0,-3). Odległość trzech pól jest zachowana. Kierunek składowych uległ zmianie, ale układ punktów nie. Położenie względem początku i relacja między punktami to różne informacje.

Wersja H5P: cztery odkrywane warstwy oraz pytania z feedbackiem. Jeśli odtwarzanie nie jest dostępne, użyj opisów oraz kart poniżej; wszystkie obliczenia są równoważne bez obrazu. Animacja nie zastępuje legendy.

## 🧩 Stacje samodzielnej pracy

Wystarczy papier w kratkę lub zapis tabelaryczny. W każdej stacji przygotuj własny zapis, a klucz otwórz dopiero po samodzielnym wykonaniu. Nie oceniaj innych osób. Każdy punkt jest okazją do sprawdzenia własnego rozumowania. Oprócz wyniku podaj krótki argument umożliwiający odtworzenie pracy. Jeśli treść jest podana tekstowo, rysowanie nie jest obowiązkowe.

### Stacja A — dwa początki na jednej makiecie

Na wersji V1 sali wystawowej O wyznacza początek w lewym dolnym punkcie siatki; dodatnie x w prawo, dodatnie y w górę. A=(3,2), B=(5,1), C=(0,4), D=(-1,0). Redaktor drugi wybiera początek P=(3,1), bez obrotu i bez przesuwania znaków. Obie dokumentacje mają jednostkę pola, tę samą wersję i podpisaną legendę.

1. W wypisanej tabeli podaj cztery pary w O oraz cztery pary w P. Dla każdego znaku użyj oddzielnego wiersza. Pomyśl, jak zestaw wyglądałby po przestawieniu kolejności liter w dokumencie: które pole pozwala nadal je rozpoznać?
2. Oblicz B-A w O i P. Czy zmiana początku zmieniła relację między A i B? Rozpisz odejmowanie, nie tylko ostateczny wynik. Wyjaśnij różnicę między położeniem B względem początku i położeniem B względem A.
3. Dwa arkusze pokazują cyfrę zero przy różnych znakach. W szczególności A w P ma pierwszą współrzędną równą zero. Czy jest w początku P? Który znak w O ma obydwie współrzędne zerowe? Rozważ także możliwość, że żaden wiersz nie opisuje początku; nie dopisuj brakującego znacznika.
4. Redaktor przesyła tylko tekst „A=(0,1)”. Napisz pełny podpis składający się z identyfikatora, wersji planszy, nazwy arkusza, początku, kierunków, jednostki i pary. Dodatkowo podaj krótką kontrolę odwrotną. Celem jest uniknięcie sytuacji, w której następny odczytujący musi zgadywać znaczenie zera.

### Stacja B — osie odwrócone lub zamienione

Druga makieta V2 ma O oraz znaki K=(2,1), L=(-2,1), M=(1,-3). Są trzy arkusze. X używa starego O i starych osi. Y używa O, dodatnia u biegnie przeciwnie do x, a v zgodnie z y. Z używa O, dodatnia u zgodnie z y, a v przeciwnie do x. Jednostki przyjmujemy identyczne.

1. Uzupełnij tabelę zawierającą wszystkie trzy znaki i współrzędne w X, Y, Z. Wypisz osobno zasady przeliczenia dla Y i Z. Traktuj znaki minus jako część opisu, nie jako wartości bezwzględne.
2. Dla każdej pary K-L podaj różnicę w X, Y i Z. Oblicz odległość jako liczbę pól wzdłuż wspólnego wiersza, po zmianie jako liczbę pól wzdłuż wspólnej kolumny. Kiedy zmieniła się nazwa osi, a kiedy odległość?
3. Ktoś przepisuje M z X do Z jako (-3,1). Sprawdź rachunek odwrotny względem deklarowanej orientacji. Jeśli jest niespójny, popraw tylko pochodną kartę, zachowując pierwotny zapis. Napisz, dlaczego odbicie oraz obrót to dwie różne konwencje.
4. Przygotuj krótką instrukcję dla kolegi, który korzysta wyłącznie z opisu tekstowego. Nie używaj „po lewej” bez określenia konkretnej osi i dodatniego kierunku. Wymagaj od niego podania jednego odtworzonego przykładu w X.

### Stacja C — przesunięcie i obrót jednocześnie

Makieta V3 zawiera R=(5,4), S=(2,-1), T=(-1,2) w O. P=(2,2), u zgodna z y, v przeciwna do x. Katalog cyfrowy hipotetycznie pokazuje współrzędne zapisane w porządku (u,v), ale karta papierowa ma je pod nagłówkiem (v,u).

1. Sporządź zapis trzech znaków najpierw w odniesieniu do P ze starymi osiami, następnie w u,v. Pokaż oba etapy, aby błąd można było zlokalizować. Nie sumuj obu operacji bez przypisania znaczenia poszczególnym liczbom.
2. W katalogu jest S=(-3,0); na papierze przy S widnieje (0,-3) pod podpisem v,u. Czy są różne? Przeczytaj każdy nagłówek osobno. Spróbuj podać przykład dwóch identycznych par liczb, które przy zamienionej kolejności oznaczają różne położenia.
3. Karta T jest nieczytelna w drugiej współrzędnej. Pierwsza wynosi zero. Podaj co najmniej dwa możliwe zapisy w O, zgodne z tym pojedynczym faktem z arkusza P. Czy sama informacja u=0 wystarcza do wyznaczenia x lub y? Zapisz zakres niepewności bez zgadywania wartości.
4. Uczniowie potwierdzili następnie pełny oryginalny zapis T=(−1,2). Oblicz brak w u,v i sporządź korektę oznaczoną jako pochodna z potwierdzonego źródła. Nie twierdź, że nieczytelna liczba wcześniej była już znana.

### Stacja D — dwie hipotezy o zmianie

Makieta V4 w starym arkuszu O ma U=(4,2), W=(4,5). Późniejszy odpis zawiera U=(2,1), W=(2,4), brak nagłówka o początku. Obie pary są przesunięte względem oryginału o identyczną liczbę pól.

1. Zaproponuj hipotezę H1, w której makieta pozostaje nieruchoma, a zmienia się wyłącznie początek. Oblicz jego położenie w O. Na papierze pokaż starą oraz nową legendę.
2. Zaproponuj hipotezę H2, w której początek pozostaje ten sam, a oba znaki rzeczywiście przesunięto o wspólny wektor w nowej wersji. Podaj ten wektor. Uzasadnij, dlaczego sam zapis liczb nie rozróżnia obu hipotez. Nie wybieraj tej, która brzmi prościej.
3. Dodatkowy znak Q w starej wersji miał (0,0). Odpis Q=(0,0) jest potwierdzony informacją „znak Q nie był przesuwany”. Przy założeniu niezmiennych osi i wspólnego arkusza nowego odpisu, sprawdź H1 i H2. Zastanów się, jaką rolę pełni niezależnie potwierdzony punkt orientacyjny.
4. Zapisz komunikat dla redakcji w dwóch zdaniach, oddzielając dane od wniosku warunkowego. Wskaż jedną dodatkową informację, która sama nie jest kolejnym współrzędnym znaku: np. numer arkusza, wersja planu, rodzaj operacji redakcyjnej. Nie zmieniaj wpisów pierwotnych.

### Stacja E — zadanie integrujące

W V5 O, X=(1,2), Y=(4,2), Z=(1,5), punkt P=(1,2). Nowy arkusz ma u zgodną z y i v przeciwną do x. W odpisie pojawia się tabela (u,v): X=(0,0), Y=(0,-3), Z=(3,0). Drugi uczeń odczytuje to jako „X przechodzi do środka, Y i Z zmieniają kierunek”. Przyjmij, że wszystkie trzy znaki są nieruchome, stan V5 pozostaje ten sam. Zadanie nie dotyczy racji żadnego uczestnika, tylko jednoznaczności opisu.

1. Sprawdź po kolei trzy wiersze z wykorzystaniem starej legendy, nowego początku i nowych osi. Wykonaj odtwarzanie wsteczne, nie zmieniając kolejności liter. Które zestawienie jest pełnym dowodem zgodności w tej makiecie?
2. Narysuj lub opisz dwie strzałki XY i XZ. Podaj pary różnic w O oraz w nowym układzie. Czy odległości są sobie równe wewnątrz tego modelu? Czy równość odległości sama wystarcza, aby ustalić kierunek strzałek w niepodpisanym arkuszu?
3. Opracuj informację dla czytelnika, który otrzymał tylko odpis. Rozpisz nagłówek i legendę; zaznacz, że zerowa para X oznacza nowe miejsce liczenia, a nie fizyczne przemieszczenie. Ustal sposób zgłoszenia i udokumentowania rozbieżności, jeśli oryginalny arkusz byłby nieznany.
4. Własny przykład: wybierz nowy początek P2 równy Y, zachowaj orientację u,v i oblicz nowe trzy pary. Poproś drugą osobę wyłącznie o odtworzenie arytmetyczne na kartce, bez żadnego badania. Porównaj oryginalny i odtworzony układ. Jeśli pracujesz sam, zasłoń tabelę pierwotną i kontroluj odtworzenie po zapisaniu wyniku.

## 📚 Źródła i multimedia

Źródła pojęć matematycznych (nie kliniczne): [OpenStax College Physics, 2.2 Vectors, Scalars, and Coordinate Systems](https://openstax.org/books/college-physics/pages/2-2-vectors-scalars-and-coordinate-systems), otwarty podręcznik; [ZPE, Zaznaczanie punktów w układzie współrzędnych](https://zpe.gov.pl/a/zaznaczanie-punktow-w-ukladzie-wspolrzednych/DoGINLDfY), PL; [ZPE, Symetrie w układzie współrzędnych](https://zpe.gov.pl/a/1-symetrie-w-ukladzie-wspolrzednych/D4COL95XC), PL. Treść warsztatu i rysunki autorskie; nie kopiowano ilustracji.

- [Pi-stacja Matematyka, Układ współrzędnych – wprowadzenie](https://www.youtube.com/watch?v=rjDyBauZG3A), PL, ok. 2019, metadane wskazują CC BY oraz ograniczenie dotyczące znaków graficznych. Uzupełnienie podstaw.
- [KhanAcademyCzech, Zakreslování bodů do soustavy souřadnic](https://www.youtube.com/watch?v=Ghq2O99X2tQ), CZ, 22.10.2018. Cztery ćwiartki.
- [KhanAcademyCzech, Úvod do soustavy souřadnic](https://www.youtube.com/watch?v=N1jR9eyueRs), CZ, 07.04.2020. Przejście od algebry do geometrii.

Linki zweryfikowane w wynikach wyszukiwania 27.12.2026, odtwarzanie i wyjątki licencyjne platform niezweryfikowane; nic nie osadzono ani nie pobrano. Jeśli link przestanie działać, tekst warsztatu pozostaje samodzielny. Przed wykorzystaniem w rzeczywistym kursie recenzja dydaktyczna i specjalistyczna; nie importowano do Moodle.

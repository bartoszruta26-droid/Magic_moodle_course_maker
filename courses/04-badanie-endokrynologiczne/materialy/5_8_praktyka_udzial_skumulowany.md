# 5.8 · Udział skumulowany i przecięcie krzywych
**Niezależna praktyka formująca; bez oceny i bez importu.** Powiązanie z metadanymi kursu: M5.8, rozróżnianie sposobów prezentacji informacji o wielkościach liczbowych. Ćwiczenie matematyczne, niezwiązane z rzeczywistymi badaniami densytometrycznymi, obrazami, parametrami, normami, procedurami, diagnozą ani leczeniem. Wszystkie wartości dotyczą papierowych opraw i arbitralnych żetonów. Nie opisują osób, populacji, majątku, zdrowia, nierówności społecznych ani rzeczywistych obserwacji.

## Cel i instrukcja
Przygotuj kartkę i ołówek. Pracuj samodzielnie w dowolnym tempie, zwykle 45–60 minut. Nauczysz się odróżniać udział jednego elementu od profilu udziałów skumulowanych po uporządkowaniu, dostrzegać przypadki, w których uporządkowanie dwóch profili nie daje rozstrzygnięcia, oraz wyjaśniać, jak zakres i skala wpływają na wynik. Zamiast przypisywać znaczenie praktyczne arbitralnym liczbom, podaj jawne założenia matematyczne i sprawdź, czy podany wniosek z nich wynika. W ćwiczeniu nie wykonuje się żadnego pomiaru ani nie wykorzystuje danych dotyczących rzeczywistych obiektów. Przeliczamy wyłącznie predefiniowane, fikcyjne tabele.

### 📚 Wprowadzenie matematyczne
Przyjmijmy zamknięty katalog n papierowych opraw, z których każda ma zapisaną nieujemną liczbę żetonów. Suma T wszystkich liczb musi być dodatnia, żeby dało się obliczyć ich udział w całości. Każda oprawa liczy się jako jeden element katalogu. Układamy zapisane liczby rosnąco; nie jest to porządek tworzenia opraw, ich identyfikatorów ani miejsc w szafie. Nie wolno usunąć opraw mających zero żetonów, ponieważ zmieniłoby to zakres katalogu i udział liczby elementów.

Po posortowaniu zapisujemy punkty (k/n, L_k), gdzie L_k jest sumą k najmniejszych liczb podzieloną przez sumę T. Dla k=0 przyjmujemy punkt (0,0). Dla k=n otrzymujemy (1,1). Łącząc kolejne punkty odcinkami, dostajemy dyskretny profil udziałów, nazywany krzywą Lorenza. Nazwa odnosi się do znanej konstrukcji matematycznej, historycznie służącej innym celom; tutaj ćwiczymy jedynie jej algebraiczne własności. Oś pozioma dotyczy udziału liczby papierowych opraw, oś pionowa udziału sumy żetonów. Wartości są udziałami, nie pierwotnymi liczbami żetonów. Jeśli kolejny udział na osi pionowej wzrośnie o 1/6, oznacza to, że następna oprawa w porządku rosnącym wnosi 1/6 całej sumy, a nie że ma dokładnie 1/6 żetonu.

Kiedy wszystkie oprawy mają tyle samo żetonów, punkty leżą na prostej L=x. Odcinek od (0,0) do (1,1) jest więc matematycznym profilem równych ilości. Jeżeli przy tej samej liczbie opraw jeden profil ma wszystkie skumulowane udziały nie mniejsze od drugiego, można opisać porządek Lorenza: każdy odsetek najmniejszych opraw ma w pierwszym profilu co najmniej taki udział w puli, jak w drugim. Nie jest to ocena jakości, dobroci czy przydatności opraw. W tym ćwiczeniu wyższy profil oznacza wyłącznie bardziej równomierne rozłożenie nieujemnych liczb w przyjętym sensie. Gdy porównywane profile przecinają się, taki jednokierunkowy porządek nie zachodzi. Nie wyciągamy z tego ogólnej oceny żadnej oprawy. Dwa różne przejścia przez tę samą granicę mogą oznaczać to samo skumulowane pole lub inne pole; nie zastępujemy przebiegu arbitralną pojedynczą oceną.

Mnożenie wszystkich danych jednego katalogu przez tę samą dodatnią stałą nie zmienia wykresu: w każdym punkcie licznik i mianownik zmienią się w tej samej proporcji. Nie znaczy to, że bez znajomości całkowitej sumy znamy pierwotne ilości. Dodatkowe pole identyfikatora pozwala odróżnić fizycznie różne oprawy o takiej samej liczbie żetonów, ale sama krzywa tego pola nie zachowuje. W tym modelu abstrahujemy od wszelkich właściwości innych niż zapisane liczby. Nie ma pojęcia właściwego wyniku zdrowotnego ani klinicznego zakresu odniesienia.

![Autorski diagram: surowe liczby, rosnąca kolejność, udziały skumulowane oraz porównanie dwóch przecinających się profili.](5_8_praktyka_udzial_skumulowany.svg)

```mermaid
flowchart TD
 A["📄 Katalog: nieujemne liczby"] --> B["Sortowanie rosnące"]
 B --> C["T dodatnie; k/n oraz suma pierwszych k podzielona przez T"]
 C --> D["Punkty profilu"]
 D --> E{"Porządek na każdym odcinku?"}
 E -->|Tak| F["Opisuj odpowiedni porządek"]
 E -->|Nie| G["Wskaż przecięcie i odrębne zakresy"]
```

Alternatywa tekstowa: po zachowaniu wszystkich opraw sortujemy liczby, obliczamy dodatnią sumę, wyznaczamy udziały liczby opraw oraz sumy. W dwóch profilach o tym samym n sprawdzamy wszystkie punkty we wspólnych położeniach. Nie zastępujemy przecięcia rankingiem. [H5P: cztery fazy profilu](../h5p/5_8_praktyka_udzial_skumulowany.h5p) ma opisy, progresywne ilustracje i pytania; jego tekstowy odpowiednik stanowią instrukcja, tabele i klucz. Walidacja jest statyczna, nie jest to test działania na serwerze Moodle.

## Rozwiązany przykład
Katalog K ma liczby (2,2,4,8), suma 16. Katalog J ma (4,4,4,4), suma również 16. W obu katalogach n=4. Po uporządkowaniu:
| k | k/n | L_k K | L_k J |
|---|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 1/4 | 2/16 | 4/16 |
| 2 | 1/2 | 4/16 | 8/16 |
| 3 | 3/4 | 8/16 | 12/16 |
| 4 | 1 | 1 | 1 |

K i J mają identyczne średnie 4, ale nie identyczny rozkład. W J każdy punkt leży na prostej równego rozłożenia; w K najmniejsza połowa opraw ma jedynie 1/4 sumy. Twierdzenie „K ma połowę mniejszą pulę” byłoby fałszywe: suma jest taka sama. Punkt k/n=1/2 opisuje udział dwóch najmniejszych opraw i ich części sumy, nie całkowity zapas. Porządek udziałów dla tych dwóch katalogów jest jasny, ponieważ wszystkie odpowiednie wartości w J są co najmniej tak duże jak w K, a wewnętrzne są tutaj większe. Nie ma podstaw do oceny innych cech katalogów.

## 📝 Stacje papierowe
Zachowaj w każdej stacji osobną tabelę surowych danych, ich posortowaną wersję i opis wyniku. Nie przeliczaj ułamków na mniej dokładne zaokrąglenia przed porównaniem. Uzupełnij także punkt (0,0) i (1,1). Wyjaśniając przyczynę, odwołaj się do konkretnego punktu i nie stosuj pojęć klinicznych.

### 1. Suma równa, rozkład różny
Katalog A: (3,3,3,3). Katalog B: (6,2,0,4). Najpierw porównaj sumy i średnie, potem zapisz posortowane liczby. Ustal wszystkie cztery udziały skumulowane, zachowując pozycję zero. Wskaż wartość dla najmniejszej połowy opraw oraz dla najmniejszych trzech czwartych. Czy jeden profil jest na każdym wspólnym punkcie położony nie wyżej od drugiego? Jak interpretujesz zero w pierwszej pozycji B? Uzasadnij dlaczego nie wolno zamienić katalogu B na trzy oprawy tylko dlatego, że czwarta ma zero. Przygotuj zdanie, które poprawnie rozróżnia całkowitą pulę i sposób jej rozłożenia. Narysuj oba profile.

### 2. Skala i kolejność a tożsamość
Katalog C w kolejności identyfikatorów c1,c2,c3,c4: (6,2,0,4). Katalog D w kolejności d1,d2,d3,d4: (0,4,8,12). Katalog E: (0,2,6,4). Sprawdź, czy skumulowane profile C, D i E są jednakowe. Wskaż różnicę w sumie C i D. Zapisz osobno informację o identyfikatorze oprawy, która w C ma sześć żetonów, i o oprawie mającej tę samą liczbę w E. Pokaż, jakie dane znikają po posortowaniu. Wyprowadź w dwóch wierszach równanie dotyczące mnożenia przez 2. Czy z identycznej krzywej można odtworzyć pełny pierwotny katalog? Odpowiedz oddzielnie dla nieznanej sumy oraz dla sumy i liczby opraw znanych, lecz bez identyfikatorów.

### 3. Przecinające się profile
Katalog F: (0,4,4,4). Katalog G: (1,1,5,5). Obie sumy są równe. Zapisz wartości L_1,L_2,L_3 dla każdego. Rozstrzygnij, który profil jest wyżej w pierwszym punkcie wewnętrznym, który w drugim i który w trzecim. Narysuj przecięcie między dwoma wewnętrznymi punktami. Wskaż, czy można poprawnie napisać „F ma równomierniejszy rozkład w sensie porządku Lorenza od G”. A odwrotnie? Uzasadnij oba rozstrzygnięcia, korzystając z dwóch konkretnych punktów. Nie uśredniaj różnic arbitralnie i nie ustalaj dodatkowej skali preferencji. Dopisz zwięzłe zdanie o tym, co jednak można porównać, mimo braku pełnego porządku.

### 4. Powrót od udziałów do liczb
Archiwum X ma cztery oprawy, łączną sumę 24, a skumulowany profil zapisany jako (0,1/8,3/8,5/8,1). Oblicz posortowane liczby żetonów, odejmując kolejne udziały i mnożąc różnice przez T. Zbadaj, czy zapis jest zgodny z założeniem rosnącej kolejności. Zaproponuj dwa różne ciągi w kolejności identyfikatorów dające ten sam profil. Porównaj z domniemanym profilem Y=(0,1/4,3/4,7/8,1) dla czterech opraw i tej samej sumy. Czy sam fakt, że Y ma rosnące udziały i kończy się jedynką, wystarcza do zaakceptowania go jako krzywej Lorenza? Wyjaśnij różnicę między monotonicznością sum skumulowanych a rosnącym porządkiem ich kolejnych przyrostów.

### 5. Granice definicji
Katalog H: (0,0,0,0). Katalog I: (0,0,0,8). Katalog J: (0,2,?,6). Katalog L: (-2,2,4,8). Wskaż, dla których można wyznaczyć profil bez dodatkowych założeń według naszej definicji. Dla I policz wszystkie udziały. W przypadku J pokaż dwa możliwe uzupełnienia: 0 lub 4. Oblicz L_1 i L_2 w obu; zaznacz, że nie wybieramy żadnego jako prawdziwego. Wyjaśnij, dlaczego H nie ma w tym modelu wyznaczonych udziałów pomimo równości liczb, a L nie spełnia założenia nieujemności. Nie wprowadzaj stałej przesuwającej wartości L, by uzyskać pożądany wynik. Napisz raport rozróżniający nieokreśloność matematyczną, brak danych oraz naruszenie założenia.

### 6. Zgrupowane oprawy a te same żetony
Katalog P: (0,2,4,6). Na innym arkuszu zapisano sumy dwóch grup opraw. Podział I łączy pierwsze dwie najmniejsze oprawy i pozostałe dwie, co daje (2,10). Podział II łączy skrajne oprawy i środkowe oprawy, co daje (6,6). Oblicz profile dla czterech pierwotnych opraw i dla dwóch grup, każdorazowo z właściwym n i sumą. Porównaj punkty przy 1/2. Dlaczego profil grup w podziale II wygląda tak jak równy rozkład, choć katalog pierwotny nie jest równy? Czy zachowanie tej samej puli żetonów dowodzi zachowania profilu? Wypisz dwa raporty: jeden jasno opisujący profil grup i drugi dotyczący pojedynczych opraw. Nie mieszaj mianownika liczby opraw z mianownikiem liczby grup.

## Źródła i materiały
Konstrukcja matematyczna: [M.O. Lorenz, Methods of Measuring the Concentration of Wealth (1905)](https://www.tandfonline.com/doi/abs/10.1080/15225437.1905.10503443), strona bibliograficzna; [INSEE, Working paper G2015/04](https://www.insee.fr/en/statistiques/fichier/1381175/G2015-04.pdf#page=6), definicja krzywej i udziałów. Wykorzystujemy wyłącznie pojęcia matematyczne; nie badamy dystrybucji dochodu ani populacji.

Publiczne multimedia, metadane sprawdzone 27.12.2026, odtwarzanie i indywidualna licencja niepotwierdzone:
- [Gini Coefficient and Lorenz Curve](https://www.youtube.com/watch?v=y8y-gaNbe4U), Khan Academy, USA, EN, ok. 2019, definicja profilu; wskaźnik Gini nie jest częścią zadań.
- [The Lorenz Curve](https://www.youtube.com/watch?v=yKYyiDO7c78), Universitat Politècnica de València, Hiszpania, EN, ok. 2016, wykres; [strona UPV z opisem ES](https://www.upv.es/visor/media/fef17e87-f7f8-0241-84c0-d9e44fb1803e/c).
- [DeSTRESS Film 15: Lorenz Curves](https://www.economicsnetwork.ac.uk/statistics/videos/15_lorenz_curves), Ken Heather, University of Portsmouth, UK, EN, ok. 2012, kontekst statystyczny. 
Własne grafiki i tabele dotyczą fikcyjnych opraw, nie kopiują nagrań, przykładów ani danych z tych publikacji.

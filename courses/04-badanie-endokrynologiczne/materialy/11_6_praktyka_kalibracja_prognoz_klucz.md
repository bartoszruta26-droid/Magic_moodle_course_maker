# ✅ Klucz i rubryka: 11.6 kalibracja prognoz

Dane opisują wyłącznie fikcyjne koperty. Wszystkie odpowiedzi odnoszą się do wyznaczonych grup, definicji X i wersji danych. Nie interpretujemy ich jako skuteczności modelu klinicznego.

## Stacja 1

**a.** C: jedno X na cztery, 0,25; punkt (0,25;0,25), n=4. D: trzy X na cztery, 0,75; punkt (0,75;0,75), n=4. Współrzędna pionowa reprezentuje częstość grupową. Kolejność y w grupie nie wpływa na tę częstość, ale lista pozostaje potrzebna do sprawdzenia, co rzeczywiście zapisano.

**b.** C 0,25−0,25=0; D 0,75−0,75=0. Punkty zgodne z przekątną dla dwóch małych grup. Nie mówią o odpowiedzi dowolnej koperty. W C jedna zawiera X pomimo niższej prognozy, a w D jedna nie zawiera X mimo wyższej. Przy tylko czterech kopertach każda pojedyncza odpowiedź zmienia częstość o jedną czwartą.

**c.** W D drugi wynik y=0 i p=0,75 daje 0,5625; dla y=1 wynik wynosi 0,0625. Oba składniki opisują rozbieżność na poziomie koperty. Stwierdzenie zgodności średniej częstości z deklaracją nie polega na tym, że każda obserwacja jest numerycznie równa prognozie. Prawdopodobieństwo nie jest identyczne z binarnym wynikiem.

**d.** „W czterech fikcyjnych kopertach z p=0,75 odczytano trzy X i jeden brak X; prognoza odpowiada częstości w tym zbiorze, ale nie stanowi pewności dla pojedynczej koperty ani gwarancji dla nowego zbioru”. Nie nazywamy tego rozpoznaniem, poprawnością kliniczną ani dowodem bezpieczeństwa.

## Stacja 2

**a.** W obu listach każda koperta D jest wyżej niż każda C, a w obrębie grupy wszystkie p są jednakowe. Żadna koperta nie zmienia y. B2 poszerza różnicę wartości między grupami, lecz nie zmienia ich rankingu; rozdzielenie wyników nie staje się doskonałe.

**b.** A2: (0,25;0,25), (0,75;0,75). B2: (0;0,25), (1;0,75). Dla B2 C odchylenie +0,25 (za niska deklaracja względem częstości), D −0,25 (za wysoka deklaracja względem częstości). Im silniejsze deklarowanie pewności, tym ważniejsze jest sprawdzenie, czego dotyczą liczby. Nie mówimy, że p=1 jest wiarygodne z samej definicji.

**c.** A2 Brier = 0,1875, jak w rozwiązaniu. Dla B2 w C trzy składniki 0, jeden 1; w D trzy składniki 0, jeden 1. Średnia 2/8=0,25. Jej wartość większa od 0,1875 oznacza większe średnie kwadratowe odchylenie prognoz w tej samej kolekcji. Nie podawaliśmy żadnej reguły decyzji, więc nie interpretujemy 0,25 jako odsetka błędnych decyzji.

**d.** Ranking dotyczy kolejności, diagram dotyczy zgodności prognoz z obserwowaną częstością, a Brier to średnia kwadratów odchyleń na poszczególnych kopertach. Wyższe lub bardziej rozstrzelone liczby nie dowodzą lepszego rozróżniania. Rzeczywista ocena narzędzia wymaga niezależnych informacji poza tym modelem, nie można jej tutaj przeprowadzić.

## Stacja 3

**a.** W K cztery X na osiem, p=0,5, punkt (0,5;0,5). Wszystkie p identyczne; model nie porządkuje kopert względem siebie. Przestawienie kopert zmienia tylko kolejność odczytu, nie ranking prognoz. W szczególności nie wiemy z K, która koperta ma X.

**b.** Dla y=0 i y=1 składnik K wynosi (±0,5)²=0,25. Średnia jest 0,25. A2: 0,1875. Obie listy mają punkty na przekątnej w tej kolekcji przy swoim grupowaniu, lecz A2 ma różne prognozy dla grup i mniejsze średnie kwadratowe odchylenie. Wynik Briera nie jest równoważny wyłącznie ocenie kalibracji. Sama zgodność K nie dowodzi rozróżnienia.

**c.** W nowej ósemce częstość łączna nadal 4/8=0,5, więc K ma (0,5;0,5). A2 ma (0,25;1) i (0,75;0). Zmieniły się y w grupach fikcyjnych, nie prognozy. Punkty A2 nie odpowiadają nowym częstościom. Nie można utożsamić dawnego wyniku z parametrem obowiązującym w każdej możliwej kolekcji.

**d.** „K opisuje częstość łączną, lecz wszystkie koperty mają remis; nie pozwala ich porządkować. A2 zachowała wartości p, ale nowa umowna kolekcja ma inne częstości warunkowe”. W artykule należałoby znać definicję zdarzenia, zakres zbioru oceny, sposób jego doboru, wersję modelu i niepewność oszacowań. To pytania do lektury, nie instrukcja budowy systemu.

## Stacja 4

**a.** E: 3/4=0,75, różnica +0,25; F: 1/4=0,25, różnica −0,25. Punkty (0,5;0,75) i (0,5;0,25) różnią się położeniem pionowym pomimo tego samego p. Różnice mają przeciwne znaki, więc przy agregacji mogą się znosić.

**b.** E+F: 4/8=0,5, punkt (0,5;0,5). Pozornie idealna zgodność w połączonym zbiorze nie usuwa różnic między partiami. W tej konstrukcji każda partia ma równą liczebność, dlatego średnia dwóch częstości jest również częstością łączną. Nie utożsamiamy wyniku łącznego z wynikiem każdej partii oddzielnie.

**c.** E: 7/8=0,875; F: 1/4=0,25; razem 8/12=2/3≈0,6667. Prosta średnia partii = (0,875+0,25)/2=0,5625; nie jest równa 2/3, bo partie różnią się liczebnościami. W V2 część E wzrosła, dołożono również X w E. Oba zdarzenia są określonymi zmianami tego fikcyjnego zbioru. Żadna zmiana p nie nastąpiła.

**d.** „V1: E n=4, częstość 3/4, F n=4, częstość 1/4; po połączeniu 4/8. V2: E n=8, częstość 7/8, F n=4, częstość 1/4; łącznie 8/12. Prognozy 0,5 zachowano; wynik łączny nie reprezentuje wszystkich partii oddzielnie”. Zachowujemy osobne wersje, by nie opisać nowego składu jako zmiany samego modelu.

## Stacja 5

**a.** G: X=1 na trzy znane, 1/3; cztery potencjalne, jedna nieznana. H: X=2 na trzy znane, 2/3; cztery potencjalne, jedna nieznana. Są to częstości w obrębie odczytanych, nie definicje prawdopodobieństwa dla pełnych grup. Mianowniki nie obejmują kopert o nieznanym y.

**b.** G przy ?=0: 1/4, przy ?=1: 2/4. H przy ?=0: 2/4, przy ?=1: 3/4. Możliwe skrajne częstości G=0,25–0,5; H=0,5–0,75. Jest to zakres dwóch hipotetycznych uzupełnień jednej nieznanej koperty, nie przedział ufności i nie oszacowanie kliniczne. Nie wybieramy uzupełnienia w celu osiągnięcia zgodności z p.

**c.** G: dwie znane odpowiedzi 0 dają po 0,0625, jedna 1 daje 0,5625; suma 0,6875. H: dwie 1 dają po 0,0625, jedna 0 daje 0,5625; suma również 0,6875. Średnia dla sześciu znanych =1,375/6=11/48≈0,22917. W rozwiązaniu pełna ósemka daje 0,1875. Porównujemy różne zbiory o różnej dostępności y, dlatego różnica średnich nie oznacza sama w sobie zmiany jakości modelu. Po otwarciu nieznanych kopert otrzymalibyśmy inne pełne wyniki zależnie od ich y.

**d.** „X oznacza dowolną naklejkę biblioteczną. W G i H odczytano po trzy z czterech kopert, po jednej pozostaje nieznanej. Obserwowane częstości 1/3 i 2/3, a zakresy pełne zależne od braków. Wyniki są opisem małej, fikcyjnej kolekcji, nie dowodem bezpieczeństwa, przydatności klinicznej ani zasadą podejmowania decyzji”.

## 🪞 Rubryka samodzielnej pracy

| Kompetencja | Potrafię sam | Wracam do |
|---|---|---|
| Diagram | Podaję p, częstość, liczebność i definicję X | Stacja 1 |
| Ranking | Rozróżniam kolejność od deklarowanej pewności | Stacja 2 |
| Średnia kwadratowa | Obliczam ją, nie nazywając czystą kalibracją | Stacja 3 |
| Agregacja | Zachowuję partie, wersje i liczebności | Stacja 4 |
| Nieznane wyniki | Zachowuję ?, opisuję zakres możliwości | Stacja 5 |

Jeśli potrzebujesz powtórki, przygotuj własne dwie grupy po cztery papierowe koperty i jawnie przypisz im znane y, bez zbierania danych innych osób. Porównaj jedną listę stałych prognoz z inną listą o tym samym rankingu. Wyjaśnij, dlaczego zmiana wartości p bez nowej informacji o y nie stanowi dowodu zmiany samego zdarzenia. W razie pomyłki zachowaj swoje wcześniejsze obliczenie i zanotuj, który krok wymagał korekty. Nie jest to ocenianie ani walidacja narzędzia klinicznego.

Źródła: [scikit-learn](https://scikit-learn.org/stable/modules/calibration.html), [Guo i wsp.](https://arxiv.org/abs/1706.04599); materiały wideo i ograniczenia licencji w instrukcji. Klucz nie jest bankiem ocen.

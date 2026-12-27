# 4.5. Klucz: warstwy, obwiednia i rzut

**Nieoceniana samokontrola, bez wysyłania wyników.** Powróć do [arkusza praktyki](4_5_praktyka_warstwy_obwiednia.md), jeśli potrzebujesz danych. Cały model dotyczy wyłącznie wymyślonych komórek jednostkowych, bez danych fizjologicznych, aparatury i pomiarów. Żadne rozwiązanie nie służy ocenie rzeczywistej osoby ani interpretacji wyniku.

## A. Zgodne agregaty i odmienne układy

| Karta | K | Z | P | R |
|---|---:|---:|---:|---:|
| A1 | 12 | 7 | 5 | 4 |
| A2 | 12 | 7 | 5 | 4 |

Obwiednia 2×2×3 zawiera dwanaście komórek. W obydwu kartach zajęte są 4+2+1=7 komórek. W rzucie obecne są wszystkie cztery kolumny. Jednak w poziomie 2 A1 ma a,b, A2 c,d, a w poziomie 3 A1 ma a, A2 d. W A1 kolumna a ma zajęte wszystkie trzy poziomy, d tylko pierwszy. W A2 kolumna a jest zajęta tylko na poziomie pierwszym, d na wszystkich trzech. Pozostałe wartości także zależą od konkretnej kolumny. Dane pokazują, że nawet zgodność obwiedni, liczby zajętych, pustych i rzutu nie pozwala stwierdzić identyczności układów.

Przykładowa A3: poziom 1 a,b,c, poziom 2 b,c,d, poziom 3 d. Liczniki 3,3,1 sumują się do 7. R obejmuje a,b,c,d, a obwiednia wciąż liczy 12. To jeden z możliwych układów, nie rekonstrukcja poprzedniego. Zadanie nie nakazuje, aby wszystkie kolumny były zapełnione od dołu; model komórek jest matematyczny. Jeśli dodałeś inne założenie o układaniu obiektów fizycznych, trzeba je odróżnić od treści zadania. Własny przykład sprawdź przez policzenie liczników warstw i unikatowych kolumn.

Raport: „A1 i A2 mają K=12, Z=7, P=5, R=4, ale odmienne zajęcie drugiego i trzeciego poziomu. A3 ma te same sumy, a inne liczebności warstw”. Nie zapisuj „karty są takie same” bez wskazania, jaką właściwość porównujesz.

## B. Granica obwiedni i udział

| Karta | K | Z | P | Z/K |
|---|---:|---:|---:|---:|
| B | 12 | 8 | 4 | 8/12 = 2/3 |
| B′ | 18 | 8 | 10 | 8/18 = 4/9 |
| B″ | 12 | 5 | 7 | 5/12 |

B′ ma dodatkowy znany pusty poziom, zatem K i P wzrastają o 6, lecz Z nie zmienia się. W B″ obwiednia jest identyczna z B, ale trzy wcześniej zajęte komórki są teraz puste. Dlatego Z zmniejsza się o 3 i P wzrasta o 3. W obu porównaniach udział zajęcia maleje, lecz z odmiennych powodów. Sam udział nie wyjaśnia, czy zmieniła się liczba zajętych, czy wielkość obwiedni.

Przykład obwiedni K=24: 3×2×4, Z=16, P=8. Udział 16/24=2/3, identyczny jak w B, lecz liczba Z jest dwukrotnie większa. Nie wiemy, gdzie znajdą się zajęte komórki, ponieważ zadano jedynie ich liczebność. Bez danych o warstwach nie możemy podać dokładnego rzutu R. W tej nowej obwiedni jedna kolumna ma cztery poziomy; żeby zmieścić 16 zajętych, potrzeba co najmniej czterech kolumn, ale nie znamy rzeczywistego układu. Nie zamieniaj takiego rachunku możliwości w dokładny opis. Model nie podaje, w których kolumnach są komórki i czy wszystkie cztery poziomy są wykorzystane.

Poprawny raport B′: „Zmiana obwiedni z 12 na 18 komórek; liczba zajętych pozostała 8, pustych wzrosła z 4 do 10”. Poprawny raport B″: „Ta sama obwiednia 12; zajęte 8→5”. Każdy opis podaje osobno granicę i zawartość.

## C. Niepełne warstwy

Na poziomie 1 znamy cztery zajęte i dwie puste. Na poziomie 2 trzy zajęte, jedną pustą i dwie nieopisane. Na poziomie 3 sześć nieopisanych. Stąd:

- K=3×2×3=18,
- znane Z=4+3=7,
- znane P=2+1=3,
- nieopisane 2+6=8.

Sprawdzenie: 7+3+8=18. Jeżeli wszystkie komórki mogą być wyłącznie zajęte albo puste, najmniejsza całkowita liczba Z wynosi 7, największa 15. W tym modelu każdą nieopisaną komórkę można niezależnie przypisać do jednego z dwóch stanów, dlatego cały zakres wartości całkowitych od 7 do 15 jest możliwy. To nie jest oszacowanie probabilistyczne ani przedział pomiarowy. Gdyby dodatkowe reguły ograniczały możliwe kombinacje, trzeba byłoby je osobno uwzględnić; nie zadano takich reguł.

Nie znamy dokładnego R, ponieważ znamy tylko liczby w poszczególnych poziomach, nie identyfikatory zajętych kolumn. Cztery zajęte na poziomie 1 dają co najmniej cztery zajęte kolumny. Trzy na poziomie 2 mogą znajdować się w ich podzbiorze lub obejmować nowe kolumny. Dodatkowe nieopisane komórki także mogą wpływać na rzut. Potrzebny jest opis położeń, a nie tylko sum.

Po uzupełnieniu: Z=4+4+0=8, P=2+2+6=10, K=18. Wcześniejsze siedem oznaczało sumę znanych zajętych, nie całą wartość. Raport przed: „Znane zajęte 7, puste 3, nieopisane 8; całkowite K=18, Z w modelu może wynosić 7–15”. Po: „Komplet wszystkich poziomów: zajęte 8, puste 10”. Nie wolno zgłosić zwiększenia pełnej objętości z 7 na 8 bez uwzględnienia różnicy między częściową i kompletną informacją.

## D. Przekroje, rzut i utrata szczegółu

Pełna karta D ma na każdym poziomie dwie zajęte komórki, więc Z=6; łącznie zajęte kolumny a,b,c,d, zatem R=4. D1 zachowuje R=4, ale nie zachowuje liczby zajętych poziomów. Z D2 znamy Z=2+2+2=6, lecz nie tożsamość kolumn. Karty zgodne z D2:

- D3: poziomy 1,2,3 mają zawsze a,b. Z=6 i R=2.
- D4: poziom 1 a,b; poziom 2 c,d; poziom 3 a,d. Z=6 i R=4.

Oba przykłady spełniają warunek dwóch zajętych na poziom. Sam zestaw liczników nie daje pełnego rzutu. W D1 znamy cztery unikatowe kolumny, ale nie liczbę zajętych w każdej; D2 daje odwrotny rodzaj informacji. Nawet przy znajomości obu agregatów nie musimy znać pełnego układu, jak pokazuje stacja A.

Dla dwóch pierwszych poziomów D mamy zbiory a,b oraz b,c. Ich rzut jest a,b,c, R=3 w tym ograniczonym zakresie, podczas gdy Z=2+2=4. Kolumna b w rzucie liczy się raz, ale na różnych poziomach istnieją dwie odrębne komórki. To ważne rozróżnienie między sumą komórek a zbiorem unikatowych położeń płaskich. Podpis D1: „Rzut zajętych kolumn ze wszystkich trzech poziomów; cztery pozycje płaskie. Liczba zajętych komórek przestrzennych nie wynika z samego rzutu”. W przypadku braku legendy należy opisać jej brak, a nie przyjąć, że rysunek przedstawia pełną objętość.

## E. Skala modelu i wydruku

Pierwsza obwiednia 2×3×2: K=12, pole podstawy=2×3=6. Druga 4×6×4: K=96, pole podstawy=4×6=24. Trzy wymiary drugiej obwiedni są podwojone, więc liczba komórek w identycznej siatce jednostkowej zwiększa się osiem razy. Pole podstawy rośnie czterokrotnie, ponieważ ma tylko dwa wymiary. Nie wolno podwajać objętości tylko dlatego, że podwojono każdą długość. 

W parze wydruków tego samego modelu, gdzie jedynie przedstawienie graficzne jest powiększone, dane pozostają 2×3×2, K=12. Zwiększenie rozmiaru grafiki nie powiększa umownego modelu. Różna wielkość ilustracji może być istotna dla czytelności, ale nie stanowi nowej informacji o obiekcie. 

Z=8 w pierwszej obwiedni nie oznacza z konieczności Z=64 w drugiej. Tak byłoby np. przy zdefiniowaniu matematycznej konstrukcji, w której każda pierwotna zajęta komórka zostaje zastąpiona blokiem 2×2×2 zajętych komórek, każda pusta blokiem o takim samym wzorze pustym. Zadanie nie podaje tej reguły; druga obwiednia może mieć zupełnie inny rozkład. Podpis pierwszej ilustracji: „Model 2×3×2; powiększony wygląd, K=12”. Druga: „Odrębny model 4×6×4; K=96; brak danych o zajęciu”. Nie mieszamy jednostki rysunku i jednostki modelu. Nie przenosimy geometrii do interpretacji rzeczywistych badań.

## Samoocena bez punktów

| Umiejętność | Jeszcze ćwiczę | Samodzielnie |
|---|---|---|
| Obwiednia | K utożsamiam z Z | Podaję odrębne K i Z |
| Warstwy | Mylę pozycje płaskie z przestrzennymi | Sumuję komórki rozłącznych poziomów |
| Rzut | R uznaję za objętość | Odróżniam R od Z |
| Brak danych | Wpisuję puste | Zapisuję stan nieopisany |
| Skala | Wielkość ilustracji = dane | Rozdzielam wydruk i model |

Wybierz kryterium do powtórzenia i wróć do odpowiedniego zadania. Nie ma progu zaliczenia, oceny ani interpretacji medycznej.

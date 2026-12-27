# 5.1 — Klucz i informacja zwrotna do drukarskiego kodu

🔎 Materiał formujący do samodzielnej pracy, bez zaliczenia, bez progu. Wszystkie ciągi stanowią wymyślone cyfry drukarskie. Nie jest to ćwiczenie analizy genomów, projektowania sekwencji biologicznych, interpretacji zmian genetycznych ani oceny człowieka. Odpowiedzi można przedstawiać tekstowo, w tabeli lub za pomocą symbolicznych kartek. Liczy się zgodność z założoną definicją bloku, początkiem oraz wersją słownika.

## 1. Trzy początki

| Początek | Pełne jednostki | Reszta | Nazwy D1 |
|---|---|---|---|
| 1 | 123 / 211 / 312 / 333 | brak | Fala / Liść / Góra / Koło |
| 2 | 232 / 113 / 123 | 33 | brak przypisania / brak przypisania / Fala |
| 3 | 321 / 131 / 233 | 3 | Koło / brak przypisania / brak przypisania |

W pierwszym wierszu cztery pełne jednostki, wszystkie opisane. W drugim i trzecim są po trzy pełne jednostki, ale tylko po jednej opisanej. Reszty mają odpowiednio dwie i jedną cyfrę. Przy badaniu tych grup nie korzystamy z żadnych reguł poza D1. Brak przypisania nie oznacza, że nie wiemy, jakie cyfry tworzą blok; wiemy na przykład, że jednostka 232 jest pełna i znana, a jedynie jej nazwa nie została ustalona przez D1. Fragment 33 jest natomiast niepełny. Odczyt byłby inny, gdyby dokument przewidywał dodatkową regułę dla końcówki, lecz w zadaniu jej nie ma.

Przy numerowaniu od 1 trzy pierwsze bloki obejmują pozycje 1–3, 4–6, 7–9. Przy numerowaniu od 0 obejmują 0–2, 3–5, 6–8. Zmieniło się oznaczenie pozycji, a nie rzeczywiste granice na taśmie. Wynik nazw nadal jest Fala, Liść, Góra, Koło. Gdy zaczynamy faktycznie od drugiej cyfry, odczyt obejmuje inne trójki. W podpisie należy podać początek w określonym systemie współrzędnych; sama cyfra „2” nie jest jednoznaczna bez wskazania numeracji. W żadnym z tych wariantów pierwotna taśma nie została zmieniona.

## 2. Operacje na taśmie Y

| Wariant | Ciąg | Długość | Bloki lub reszta | Nazwy |
|---|---|---:|---|---|
| Początek | 112121213321 | 12 | 112 / 121 / 213 / 321 | Słońce / Fala / Liść / Koło |
| Podmiana | 111121213321 | 12 | 111 / 121 / 213 / 321 | Słońce / Fala / Liść / Koło |
| Dołożenie 3 | 1123121213321 | 13 | 112 / 312 / 121 / 332 / 1 | Słońce / Góra / Fala / brak przypisania / niepełny |
| Dołożenie 231 | 112231121213321 | 15 | 112 / 231 / 121 / 213 / 321 | Słońce / Góra / Fala / Liść / Koło |

Podmiana zmienia pierwszą jednostkę, nie zmienia jej nazwy, a wszystkie inne jednostki pozostają identyczne. Wariant dołożenia jednej cyfry zachowuje kolejność wszystkich pierwotnych znaków, ale przesuwa pozycje cyfr występujących po dołożonym znaku. Dlatego dawna jednostka 121 odczytana zostaje razem z cyfrowym otoczeniem inaczej, dawne trójki nie muszą odpowiadać tym samym grupom. Pojawiają się zarówno opisana jednostka 312, jak i nieopisana 332 oraz niepełna reszta 1.

Dołożenie całego bloku na granicy nie zmienia przynależności późniejszych znaków do ich pierwotnych trójek. Pojawia się dodatkowe przypisanie Góra. Własny przykład podmiany prowadzącej do innej opisanej nazwy: 111→121, Słońce→Fala, zmienia się druga cyfra. Przykład przejścia do pełnej jednostki nieopisanej: 111→113, zmienia się tylko ostatnia cyfra. Obie czynności są w tej grze wyłącznie edycją napisu. Wniosek o nazwie zależy od słownika D1, a nie od samego faktu zmiany cyfry. 

## 3. Odtwarzanie zapisu z nazw

| Nazwa | Możliwe jednostki D1 |
|---|---|
| Słońce | 111 lub 112 |
| Fala | 121 lub 123 |
| Liść | 211 lub 213 |
| Góra | 231 lub 312 |

Dwa wybory dla każdego z czterech bloków dają 2×2×2×2=16 różnych pełnych ciągów. Przykładowe cztery: 111121211231, 112121211231, 111123213231, 112123213312. Każdy zachowuje taką samą listę nazw, mimo że różni się co najmniej jedną pełną jednostką. Nie przypisujemy prawdopodobieństwa konkretnej opcji. W modelu istnieją wszystkie kombinacje, lecz nie podano zasady, według której wybrano tę jedną.

Warunek ostatniej cyfry 2 w pierwszym bloku wybiera 112, a ostatniej cyfry 3 w drugim wybiera 123. Trzeci i czwarty pozostają dwuwariantowe. Są więc cztery możliwe taśmy: 112123211231, 112123211312, 112123213231, 112123213312. Przy znanej liczbie czterech bloków i długości każdego równej trzy znaki całkowita długość musi wynosić dwanaście; nie ustala to jednak kolejności wszystkich cyfr. Gdy znamy jedynie ostatnią nazwę Góra, wiemy jedynie, że ostatni pełny blok jest 231 albo 312, przy utrzymaniu D1. Nie znamy liczby wcześniejszych bloków ani długości taśmy. Nie należy zamykać całej możliwej reprezentacji do dwóch przykładów.

## 4. Nieznane cyfry

| Blok | Uzupełnienia | Nazwy w tej kolejności |
|---|---|---|
| 11? | 111,112,113 | Słońce, Słońce, brak przypisania |
| 2?1 | 211,221,231 | Liść, brak przypisania, Góra |
| ?12 | 112,212,312 | Słońce, brak przypisania, Góra |

Trzy możliwości każdej niewiadomej, więc 3×3×3=27 ciągów przed dodatkową informacją. Każdy blok ma dwie opisane jednostki; kompletnych ciągów z przypisaniami w D1 jest 2×2×2=8. Na przykład Słońce|Liść|Słońce może powstać z taśmy 111211112. Natomiast Fala|Liść|Góra nie jest możliwa, ponieważ pierwszy blok 11? nie daje Fali przy żadnym uzupełnieniu. W obu przypadkach uzasadnienie odwołuje się do listy, nie przypuszczeń.

Dodatkowa informacja „Słońce, Góra, Góra” wybiera pierwszy blok spośród 111 lub 112, drugi musi być 231, a trzeci 312. Pozostają dwie taśmy: 111231312 oraz 112231312. Pierwsza nieznana cyfra nadal może być 1 lub 2; druga musi być 3, trzecia 3. Są to wnioski warunkowe wobec prawdziwości dodatkowej informacji i niezmienionego D1. W przypadku późniejszego sprostowania nazwy lub wersji słownika wniosek należy ponownie sprawdzić. Nie wpisuj wybranej pierwszej cyfry jako faktu bez źródła.

## 5. Wersje słownika

Z = 112|123|312|321. D1 daje Słońce|Fala|Góra|Koło. D2 daje Koło|Fala|Liść|Koło. Granice oraz cztery źródłowe bloki nie uległy zmianie. Zmianę pierwszej i trzeciej nazwy wyjaśniają dwa zaktualizowane przypisania; Fala i ostatnie Koło pozostały. Z2 = 111|123|231|321. W D2 daje Słońce|Fala|Góra|Koło, czyli taką samą listę nazw jak Z z D1. Źródłowe taśmy mają różne pierwsze oraz trzecie bloki. Jest to konkretny kontrprzykład dla wnioskowania o identyczności taśmy z listy nazw w różnych słownikach.

Przykładowa notatka: „Ciąg drukarski, jego granice i nazwy obrazków to trzy różne warstwy. Początek odczytu wpływa na grupowanie; zmiana słownika może zmienić nazwy bez zmiany samych cyfr. Dwa różne napisy mogą nawet dać tę samą listę po zastosowaniu określonej reguły. Dlatego przy porównaniu podaję wersję taśmy i słownika oraz rzeczywisty początek. Przykład dotyczy tylko fikcyjnych cyfr drukarskich, nie funkcji genetycznych, biologii organizmu ani oceny zdrowia”. 

## Rubryka samooceny (12 punktów informacyjnych, bez zaliczenia)

- **2 pkt:** poprawny podział od trzech początków, rozróżnienie renumeracji i przesunięcia.
- **2 pkt:** poprawne taśmy trzech operacji oraz opis zachowanych lub zmienionych granic.
- **2 pkt:** odtworzenie 16 zgodnych ciągów jako liczby i czterech reprezentatywnych przykładów, poprawne dodatkowe ograniczenie.
- **2 pkt:** nieznane cyfry, liczba możliwych uzupełnień, brak przypisania i wniosek warunkowy.
- **2 pkt:** poprawne porównanie D1 i D2, rozdzielenie źródłowej taśmy i listy nazw.
- **2 pkt:** zrozumiałe oznaczenia, uzasadnienia, granice papierowego modelu bez wniosków medycznych lub biologicznej modyfikacji.

Możesz przyznawać 0–2 jako wskazówkę, do czego wrócić. W razie pomyłki zacznij od napisania całego ciągu i ponumerowania rzeczywistych pozycji, a dopiero później podstawiaj słownik. Pamiętaj, że żadna z tych operacji nie jest biologicznym eksperymentem.

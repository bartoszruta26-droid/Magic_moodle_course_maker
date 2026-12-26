# 4.8. Klucz formujący — wskazówki do porównania okna, odstępów i wzoru

🔑 Odpowiedzi do [warsztatu](4_8_praktyka_okno_i_okres.md). Dla samodzielnej pracy, bez oceny zaliczeniowej. Nie jest to materiał wykonywania badania ruchów mimowolnych. Nie wykorzystujemy osób, filmów klinicznych, pomiarów, progów, prób ruchowych ani muzyki. Wszystkie dane to znaki w skończonym oknie abstrakcyjnej osi. 

## A. Zliczanie zdarzeń i odstępów

| Karta | Zdarzenia | Pary kolejnych zdarzeń | Odstępy | Średnia | Min., maks. | Zdarzenia / długość okna |
|---|---:|---:|---|---:|---|---:|
| A1 | 4 | 3 | 4,4,4 | 4 | 4,4 | 4/16=1/4 |
| A2 | 4 | 3 | 1,1,10 | 4 | 1,10 | 4/16=1/4 |
| A3 | 4 | 3 | 4,4,4 | 4 | 4,4 | 4/16=1/4 |
| A4 | 2 | 1 | 4 | 4 | 4,4 | 2/8=1/4 |

W pierwszej i trzeciej karcie występują odstępy 4, jednak pierwszy znak A1 leży w pozycji 1, pierwszy znak A3 w pozycji 2. A2 ma tę samą liczbę zdarzeń jak A1 i A3, ale odstępy 1,1,10. Rozstęp odstępów w A2 wynosi 9, w A1 i A3 zero. A4 zawiera dwa znaki w oknie o długości osiem, więc ma taki sam iloraz liczby zdarzeń i długości okna jak trzy pozostałe karty. Nie oznacza to identyczności przebiegu.

Zwróć uwagę, że liczba odstępów pomiędzy kolejnymi zdarzeniami jest zawsze o jeden mniejsza od liczby zdarzeń, gdy co najmniej dwa zdarzenia są określone na osi. To wynika z ich uporządkowania. Średnia odstępów wynosi różnicę między ostatnią a pierwszą pozycją podzieloną przez liczbę tych odstępów. Dlatego w A1 i A2 ta średnia nie odróżnia regularnego układu od skupienia trzech znaków na początku.

Nie należy przyjmować, że cztery zdarzenia oznaczają cztery pełne cykle. W grze X jest pojedynczym znacznikiem, a cykl wymaga zdefiniowania powrotu do określonego stanu. Ustalona długość odstępu X–X odpowiada okresowi tylko wtedy, gdy definicja X i wzór faktycznie wyznaczają początek kolejnych powtórzeń. Nie wynika z niej żaden kliniczny typ zjawiska. 

## B. Wzór okresowy i pary

| Ciąg | Najkrótszy z 1,2,4 | k=1 | k=2 |
|---|---:|---:|---:|
| B1 (ABABABAB) | 2 | 0/7 | 6/6 |
| B2 (AABBAABB) | 4 | 4/7 | 0/6 |
| B3 (AAAAAAAA) | 1 | 7/7 | 6/6 |

W B1 każda para sąsiednia jest różna: A–B lub B–A. Pary oddalone o dwie pozycje są jednakowe, dlatego dla k=2 wynik zgodności wynosi 100%. Pełny wzór AB powtarza się co dwie pozycje. W B2 sąsiadujące pary jednakowe to pozycje 1–2, 3–4, 5–6 i 7–8. Pozostałe trzy są różne, dlatego 4/7, około 57,1%, par zgodnych. Dla k=2 każda para jest przeciwna, a pełny wzór AABB powtarza się co cztery pozycje. Gdy dodatkowo policzyć k=4, B2 ma cztery pary zgodne z czterech. 

B3 jest ciągiem stałym. Formalnie pasuje do okresu 1, 2 i 4; najkrótszy dopuszczalny w grze dodatni okres 1. Nie ma jednak zmienności symbolu, dlatego nie opisujemy go jako oscylacji pomiędzy różnymi stanami. Samo zliczanie identycznych par może dać maksymalną zgodność także dla ciągu stałego. To pokazuje, dlaczego prosta zgodność przy jednym przesunięciu nie rozstrzyga rodzaju zjawiska. Nie obliczaliśmy tutaj autokorelacji NIST, która jest odrębną miarą dla wartości liczbowych i uwzględnia m.in. ich średnią. Nasz wskaźnik jest tylko jawnym rachunkiem równości symboli.

Nie ma obowiązku obliczania procentów z tyloma miejscami po przecinku. Wystarczą ułamki. Ważniejsze jest to, żeby mianownik był prawidłowy: dla ośmiu pozycji przy k=1 mamy siedem par, przy k=2 mamy sześć. Nie zawijamy końca ciągu na początek, ponieważ instrukcja określiła liniową oś. Zawijanie byłoby innym modelem i wymagałoby jawnej zmiany założeń.

## C. Pokrycie i możliwe odstępy

Przy numerowaniu pozycji od 0: znane X są w 0,3,9, znane O w 1,2,5,7,8,10,11, a braki w 4 i 6. Mamy trzy X, siedem O, dwie pozycje bez zapisu. Udział X wśród dziesięciu znanych pozycji wynosi 3/10, czyli 30%. W pełnym oknie skrajne udziały wynoszą od 3/12 = 25% do 5/12 ≈ 41,7%. To zakres dopuszczalnych wartości pod konkretnym założeniem o typach brakujących znaków; nie jest to statystyczny przedział ufności.

W wariancie wszystkich braków O pozycje X pozostają 0,3,9 i odstępy wynoszą 3,6. Gdy wszystkie braki są X, pozycje to 0,3,4,6,9, z odstępami 3,1,2,3. Istnieją też warianty pośrednie. W szczególności gdy X wystąpi w 4, a w 6 O, odstępy wynoszą 3,1,5; gdy odwrotnie, w 4 O i 6 X, odstępy 3,3,3. W tym ostatnim wariancie uzyskujemy regularny wzór, którego oryginalny niepełny zapis nie potwierdza wprost. To pokazuje, że nie wolno domyślnie uzupełniać braków zgodnie z oczekiwanym wzorem.

Usunięcie znaków zapytania i przesunięcie wszystkich dalszych kart skróciłoby oś do dziesięciu pozycji. Zmieniłoby położenie X z 0,3,9 na 0,3,7, choć w źródłowym oknie ostatni X znajduje się w 9. Obliczone odstępy 3,4 opisywałyby nową ponumerowaną listę, nie położenie na pierwotnej osi. Właściwa dokumentacja zachowuje pozycje i jawnie oznacza nieznane wartości. Uczymy się na abstrakcyjnej siatce, nie metodologii odczytu pacjentów.

## D. Początek i przesunięcie

| Karta | Odstępy | Położenia X wspólne z D1 |
|---|---|---|
| D1 | 3,3,3 | 0,3,6,9 |
| D2 | 3,3,3 | brak |
| D3 | 3,3,4 | 0,3,6 |

D1 i D2 mają jednakowe odstępy, ale ani jeden znak nie znajduje się w identycznej pozycji na wspólnej osi. D1 i D3 mają trzy wspólne punkty i różnicę ostatniej pozycji o jedną kratkę. W D3 ostatni odstęp jest równy 4, nie 3. Jeżeli otrzymamy osobno D2 przesuniętą w lewo o jedną pozycję, nowy widok będzie miał pozycje 0,3,6,9, identyczne z D1. Jednak jest to zgodność po zadanym przekształceniu, nie dowód zgodności oryginalnego położenia znaków.

Poprawny opis: „D1 i D2 mają zgodny wykaz odstępów, ale pierwszy znak D2 pojawia się o jednostkę później. Po zadanym przesunięciu D2 o −1 wszystkie znaki są zgodne z D1, jednak jest to wynik nowej prezentacji”. Należy zachować oryginalną wersję, parametr przesunięcia i identyfikator nowego widoku. W ćwiczeniu nie dobieramy przesunięć do rzeczywistych sygnałów biologicznych; uczymy się tylko różnicy między zgodnością odstępu i umownego położenia.

## E. Okres a rozstęp

| Karta | Najkrótszy okres wzoru | Minimum | Maksimum | Rozstęp |
|---|---:|---:|---:|---:|
| E1 | 4 | −2 | 2 | 4 |
| E2 | 4 | −4 | 4 | 8 |
| E3 | 4 | 1 | 5 | 4 |

We wszystkich ciągach co cztery pozycje powtarza się pełny wzór. Nie można przyjąć okresu 2, ponieważ wartości w pozycjach 1 i 3 są różne, a podobnie wartości w pozycjach 5 i 7. E1 i E2 mają jednakowy okres, lecz rozstępy różnią się dwukrotnie. E3 powstał z E1 przez dodanie stałej 3 do każdej liczby. Minimum zmieniło się z −2 na 1, maksimum z 2 na 5, ale rozstęp nadal wynosi 4. 

Wszystkie wielkości to cechy liczbowego szeregu. Nie jest to fizyczna amplituda ruchu człowieka, ponieważ żadna liczba nie opisuje rzeczywistego położenia, czasu ani jednostki pomiarowej. W ogólnej fizyce amplituda oznacza maksymalne wychylenie względem określonego poziomu równowagi [1], a rozstęp to różnica maksymalnej i minimalnej wartości. Dla symetrycznego układu wokół zadanego środka oba pojęcia są matematycznie powiązane, niemniej w naszej grze podano jedynie wartości i definicję rozstępu. Nie trzeba zakładać mechanizmu fizycznego ani środka równowagi.

## F. Przykład raportu

„R i S obejmują pełne 12 pozycji. W obu zapisano cztery X. W R odstępy wynoszą 3,3,3, w S 1,1,7. R ma równe obserwowane odstępy, S nie, zatem liczby zdarzeń nie potwierdzają identyczności struktury. W T tylko trzy pozycje są odczytane i nie ma w nich X; dziewięć pozostałych pozycji ma stan nieznany. Nie rozstrzygamy liczby X w całym T ani wzoru poza odczytanym polem”. 

Uczestnik może dodatkowo napisać, że T może zawierać od 0 do 9 znaczników X w pełnym oknie, przy zadanej możliwości X/O każdej brakującej pozycji. Nie jest to jednak konieczne, aby prawidłowo zaznaczyć ograniczenie. Raport nie nazywa zjawisk klinicznych, nie ocenia ludzi ani nie wyprowadza przyczyn z modelu. 

## 📋 Rubryka samodoskonalenia

| Obszar | Jeszcze ćwiczę | Potrafię samodzielnie |
|---|---|---|
| A | mylę liczbę zdarzeń z liczbą odstępów | podaję obie miary |
| B | wnioskuję z jednej pary | liczę zgodność dla k i pełny wzór |
| C | przesuwam oś po usunięciu braku | zachowuję pozycje i granice |
| D | utożsamiam odstęp z położeniem | rozdzielam oryginał i transformację |
| E | utożsamiam okres z rozstępem | opisuję obie wielkości |
| F | uogólniam część okna na całość | ograniczam raport do danych |

Zaznacz aktualną umiejętność bez sumowania do oceny. Powtórz stację, w której rozbieżność jest największa. Możesz samodzielnie opisać dane słownie zamiast używać grafiki. Źródła: [OpenStax](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-1/pages/15-1-ruch-harmoniczny), [NIST](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35c.htm); filmy edukacyjne z Polski, Hiszpanii i kanału o niepotwierdzonym regionie opisano w instrukcji. Bez odtwarzania lub kopiowania cudzej muzyki, dźwięku i grafik. Materiał do recenzji dydaktycznej i specjalistycznej.
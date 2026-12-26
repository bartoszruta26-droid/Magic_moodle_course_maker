# 🗝️ Klucz samooceny: klasa i funkcja (1.4)

Rozwiązania dotyczą wyłącznie papierowego katalogu z [pracowni](1_4_praktyka_klasa_i_funkcja.md). Nie są oceną kompetencji zawodowych, nie zawierają wyników biologicznych. Zasada przewodnia: wyjaśniaj, co liczysz, z jakiego zbioru i w której wersji.

## Pracownia 1

**1.** A={K1,K2}; B={K3,K4,K8}; D={K5,K6}; C nieustalone={K7}. Liczby 2+3+2+1=8, zatem zachowano wszystkie identyfikatory. To rozłączny podział obiektów na potrzeby modelu. Warunek rozłączności jest regułą tej osi, a nie prawem obowiązującym każdy katalog chemiczny. Jeżeli ktoś umieści K1 w obu stosach A i B wyłącznie dlatego, że karta ma R i S, pomieszał regułę F z C.

**2.** Liczby udokumentowanych relacji F: K1=2, K2=1, K3=2, K4=1, K5=3, K6=0, K7=1, K8=?; łącznie 10 udokumentowanych par. Jest sześć kart z co najmniej jedną udokumentowaną rolą: K1,K2,K3,K4,K5,K7. Zauważ, że dodajemy tylko wartości udokumentowane; rzeczywista liczba relacji K8 w słowniku pozostaje nieznana. Nie wolno nazwać sumy 10 kompletną liczbą funkcji wszystkich ośmiu kart.

**3.** K6 ma C=D, Z=Y, a zbiór udokumentowanych etykiet F jest jawnie pusty w wersji V1 i granicach słownika. K7 ma Z=X, F zawiera S, lecz C pozostaje nieustalone; ta sama karta nadaje się do analizy F, ale jej nie przypisujemy do konkretnej klasy. K8 ma C=B oraz Z=Y, lecz F jest nieustalone. Gdy ktoś zapisuje obie karty K6 i K8 jako „F puste”, utracił informację o stanie wiedzy. W szczególności nie można przesądzać, że w F8 żadnej roli nie ma.

**4.** K5 ma trzy udokumentowane pary: K5–R, K5–S, K5–T, ale jest jednym obiektem katalogu. Zatem wiele par powstaje bez powielania kart. Poprawne zdania: „W wersji V1 katalog dokumentuje 10 relacji karta–rola; F8 jest nieustalone” i „Wersja V1 zawiera osiem kart, sześć z nich ma przynajmniej jedną udokumentowaną rolę”. Nawet gdyby liczba par była mniejsza niż osiem, nie świadczyłoby to automatycznie o brakujących kartach. Jednostki odpowiadają innym pytaniom.

## Pracownia 2

**1.** R={K1,K3,K5}, S={K1,K2,K5,K7}, T={K3,K4,K5}. R∩S={K1,K5}; R∪S={K1,K2,K3,K5,K7}; R bez S={K3}; R∩S∩T={K5}. Lista identyfikatorów jest pierwszym etapem, liczba wynika dopiero z listy. Przecięcie dwóch kategorii nie jest „nową kartą” ani nową klasą chemiczną. W, np. zestawieniu wspólnych ról, K1 i K5 zachowują własną tożsamość. K6 nie daje żadnej udokumentowanej etykiety, K8 nie pozwala ustalić przypisań. 

**2.** 3+4+3=10 udokumentowanych par, a suma wszystkich trzech zbiorów ma 6 elementów. K1 tworzy jedną dodatkową relację ponad pierwszą, K3 również jedną, K5 dwie; razem cztery dodatkowe przypisania. K2,K4,K7 mają po jednej roli. Podpis „10 kart w grupach R,S,T” byłby wieloznaczny: mógłby sugerować dziesięć odrębnych kart, podczas gdy jest ich sześć w udokumentowanej sumie. Użyj „10 udokumentowanych przypisań”.

**3.** K1,K2,K5 mają zarówno ustalone C, jak i S. K7 ma S i nieustalone C. Wynik wynosi trzy karty w podzbiorze znanej klasy oraz cztery w całym katalogu. To dwa różne zakresy pytania. Jeżeli zadanie prosi o liczbę kart z rolą S, to nie wykluczaj K7; jeżeli prosi o liczbę kart o znanej klasie z rolą S, wykluczenie K7 wynika z warunku. Nie przenoś takiego filtra do innego pytania automatycznie.

**4.** K1 w klasie A i K3 w B mają wspólną rolę R. K1 ma {R,S}, a K2 ma {S}, chociaż obie należą do A. Poprawne zdania: „W V1 rola R występuje w rekordach należących do różnych klas C” oraz „Karty w klasie A nie mają identycznego zbioru udokumentowanych etykiet F”. Wnioski są ostrożne i ograniczone do modelu. Nie da się na tej podstawie wywnioskować konkretnego mechanizmu działania prawdziwego hormonu.

## Pracownia 3

| C | R | S | T | F jawnie puste | F nieustalone |
|---|---|---|---|---|---|
| A | K1 (1) | K1,K2 (2) | 0 | 0 | 0 |
| B | K3 (1) | 0 | K3,K4 (2) | 0 | K8 (1) |
| D | K5 (1) | K5 (1) | K5 (1) | K6 (1) | 0 |
| ? | 0 | K7 (1) | 0 | 0 | 0 |

**2.** W B są trzy karty. W obrębie B udokumentowano trzy przypisania F: K3–R, K3–T i K4–T; dwie karty o co najmniej jednej znanej roli. S ma zero *udokumentowanych* przypisań w B, lecz K8 ma F nieustalone. Zatem nie wolno wykluczyć S dla K8. Wymóg wpisania zera do komórki jest regułą tabeli zliczającej udokumentowane pary, a nie stwierdzeniem o wszystkich możliwych wartościach. Zależnie od celu można zamiast zera używać opisanego symbolu „brak udokumentowanych par”, lecz nie wolno zmieniać zakresu bez wyjaśnienia.

**3.** Wariant pierwszy: „Udokumentowane przypisania karta–rola w V1: R=3, S=4, T=3; karta może wystąpić w kilku kolumnach. F8 nieustalone”. Wariant drugi: „Unikalne karty z co najmniej jedną udokumentowaną rolą w V1: 6 z 8”. Drugi odpowiada pytaniu o odrębne obiekty. Wariant pierwszy jest lepszy do pytania o rozkład przypisań. Podobieństwo wykresów nie wystarcza: podpis musi mówić, jaka jednostka stoi za wysokością słupka. 

**4.** W macierzy po transpozycji wiersz S i kolumna A zawierają K1,K2; wcześniej była to komórka wiersza A, kolumny S. Zamiana kierunku prezentacji nie zmienia listy. Zapis braków i statusów F pozostaje odrębną informacją w dodatkowych wierszach. Gdy ktoś przeniósł wartość A–S na B–S tylko dlatego, że kolumny zmieniły położenie, pomylił współrzędne z relacją. Nazwy osi i identyfikatory pozwalają sprawdzić poprawność.

## Pracownia 4

| Karta | Pole | V1 | V2 | Typ |
|---|---|---|---|---|
| K7 | C | ? | A | uzupełnienie |
| K8 | F | ? | {S} | uzupełnienie |
| K5 | F | {R,S,T} | {R,T} | korekta |

V2: A=3, B=3, D=2; C ustalone dla wszystkich ośmiu. R pozostaje {K1,K3,K5}; S zmienia się na {K1,K2,K7,K8}; T pozostaje {K3,K4,K5}. Suma udokumentowanych par pozostaje 10, ponieważ dodanie S do K8 równoważy usunięcie S z K5. Liczba kart z co najmniej jedną udokumentowaną rolą rośnie do siedmiu, ponieważ K5 nadal ma inne role, a K8 uzyskała S. Tak więc stała liczba par nie gwarantuje stałości liczby kart z rolą.
S w obu wersjach ma po cztery karty, ale część wspólna to K1,K2,K7; K5 wyszła, K8 weszła. Gdy ktoś zachowa jedynie liczebność, nie wykryje zmiany przynależności. Przejrzysta lista różnic chroni przed niezamierzoną podmianą zakresu. Propozycja komunikatu: „Obie tabele S mają po cztery rekordy, lecz nie te same identyfikatory. Chcemy podpisać podsumowanie wersją V2 i pozostawić odsyłacz do listy zmian, żeby nie interpretować równej liczebności jako braku korekt”.

## Pracownia 5

Przykładowy wybór to K1 (A,R+S), K2 (A,S), K3 (B,R+T), K5 (D,R+T w V2). K1 i K2 pokazują różne zbiory ról w tej samej klasie, K1,K3,K5 pokazują wspólną rolę R w trzech klasach. Znak „R” nie jest klasą, a znaki E nie opisują chemii. Przykładowa legenda E: trójkąt z literą I=ilustracja; kwadrat z literą W=tabela. K1=I,W; K2=W; K3=I; K5=I,W. Cztery karty, sześć relacji E; ponownie liczby te nie opisują rzeczywistej fizjologii. 
Pytanie własne: które karty mini-zestawu mają C=A i S? K1 i K2, czyli dwie z czterech. W pełnym V2 C=A i S mają K1,K2,K7, czyli trzy z ośmiu. Podpis „Klasa chemiczna opisuje budowę; role R,S,T są osobnym zbiorem etykiet modelowych; E to forma ilustracji”. Dobór kart nie jest reprezentatywną próbką populacji: uczniowie wybrali je ze względu na pokazanie relacji, więc nie wyciągamy z niego wniosków o częstości w świecie. 

## Rubryka samooceny i dalsze kroki

Powróć do pracowni, aż bez zaglądania do klucza potrafisz: zachować wszystkie ID, oddzielić ?, ∅ oraz 0, wypisać zbiory, odróżnić pary od obiektów, wymienić ID w zmienionej wersji i sformułować ograniczony zakresowo wniosek. Nie ma progu zaliczeniowego; przy każdej umiejętności zapisz „samodzielnie”, „z kluczem” lub „do powtórzenia”. Jeśli mylisz jednostkę, wróć do K5 w pracowni 1; jeśli mylisz status braku, porównaj K6 z K8; jeśli mylisz liczebność z tożsamością, ponownie rozpisz V1/V2. Na końcu otwórz [samotest](1_4_praktyka_klasa_i_funkcja_samosprawdzenie.md). Wskazówki źródłowe: [OpenStax §17.2](https://openstax.org/books/anatomy-and-physiology-2e/pages/17-2-hormones); [NPTEL, 2021](https://www.youtube.com/watch?v=K4T2p7WvdcY), metadane publiczne, jedynie link. 

# 49.1 · Klucz formujący: autokorelacja i opóźnienie

To nie jest klucz egzaminacyjny, model pogodowy ani instrukcja podejmowania decyzji zdrowotnych. Porównujemy jedynie fikcyjne sekwencje symboli. Uczestnik może używać innego zapisu par, gdy zachowuje ich kolejność, ustalone opóźnienie i wspólną konwencję r(k). Nie oceniamy osób, nie ustalamy progów istotności ani nie wykonujemy prognoz. Wszystkie wartości są bezwymiarowe.

## 🔎 Stacja 1

C = P P N N P P N N, D = N N N N P P P P. Obie mają P4 i N4, osiem kart i średnią zero przy kodowaniu P=+1, N=−1. Dla C pary na opóźnieniu jeden: PP, PN, NN, NP, PP, PN, NN. Iloczyny: +,−,+,−,+,−,+, suma jeden. r(1)=1/8. Na opóźnieniu dwa: PN, PN, NP, NP, PN, PN. Wszystkie są przeciwne, suma −6, r(2)=−6/8.

D na opóźnieniu jeden zawiera NN, NN, NN, NP, PP, PP, PP. Sześć dodatnich, jedna ujemna, suma pięć, r(1)=5/8. Na opóźnieniu dwa: NN, NN, NP, NP, PP, PP. Cztery dodatnie, dwie ujemne, suma dwa, r(2)=2/8. Mianownik osiem dotyczy obu opóźnień i obu serii, bo suma kwadratów każdej wynosi osiem. Nie dzielimy sumy przez siedem ani sześć; byłaby to inna miara. Widać, że C oraz D mają identyczne rozkłady, lecz wartości r(k) są różne. Nie można odzyskać sąsiedztw na podstawie samej liczebności. Mniejsza wartość C na k=1 i ujemna wartość na k=2 opisują wyłącznie określone relacje, a nie ogólną jakość zbioru.

## 🔎 Stacja 2

E = N P P P P N N N. Pary k=1: NP, PP, PP, PP, PN, NN, NN. Iloczyny −,+,+,+,−,+,+. Suma trzy, r(1)=3/8. Pary k=2: NP, PP, PP, PN, PN, NN. Iloczyny −,+,+,−,−,+. Suma zero, r(2)=0. Dodatkowo k=3: NP, PP, PN, PN, PN. Suma −3, r(3)=−3/8. Wszystkie trzy wartości odnoszą się do jednego szeregu, lecz do odmiennych odstępów.

Zero przy k=2 oznacza w tym przykładzie trzy dodatnie i trzy ujemne iloczyny. Nie jest dowodem, że pozostałe opóźnienia mają zerową autokorelację ani że źródłowy proces jest niezależny. Już pierwszy współczynnik dostarcza kontrprzykładu dla twierdzenia, że wszelkie opóźnienia są nieskorelowane. Nawet przy hipotetycznej zerowej autokorelacji wielu opóźnień nie wnioskujemy automatycznie o niezależności, ponieważ miara bada tylko określony rodzaj związku. Możemy wskazać, że dla k=2 sumy się równoważą, nie przedstawiamy zaś tego wyniku jako sprawdzianu losowości. Krótki, wymyślony szereg nie daje podstaw do badań statystycznych realnego procesu.

## 🔎 Stacja 3

Oryginalna lista P N P N P N P N ma cztery P i cztery N, tak samo posortowana P P P P N N N N. Obie mają średnią zero. W oryginale wszystkie siedem par k=1 ma iloczyn −1, r(1)=−7/8. Po posortowaniu sześć par daje +1, jedna −1, zatem r(1)=5/8. Nie zmieniono liczby kart, lecz zmieniono ich następstwo. Dlatego właściwość sekwencji nie została zachowana.

Jeżeli znamy oryginalne indeksy t na kartach, można ustalić pierwotny porządek i obliczyć współczynnik zgodnie z nim. Zadanie przekazuje, że kopia nie zachowała czasu. Nie można więc z samego zestawu czterech P i czterech N odzyskać naprzemiennej kolejności bez dodatkowej informacji. Sortowanie nie jest neutralne dla autokorelacji, chociaż jest neutralne dla zwykłej tabeli częstości. Opis powinien jasno wskazać, że drugi wynik dotyczy posortowanego napisu, nie pierwotnej serii czasowej. Nie jest to dowód, że jakiś proces stał się bardziej uporczywy podczas rzeczywistej obserwacji.

## 🔎 Stacja 4

Znamy pary k=1: t1–t2 (P,N), t4–t5 (P,N), t5–t6 (N,P), t6–t7 (P,N), t7–t8 (N,P). Nie można policzyć par t2–t3 ani t3–t4, ponieważ jeden składnik jest nieznany. Nie usuwamy pozycji t3 z osi czasu. Dla k=2 dostępne są t2–t4 (N,P), t4–t6 (P,P), t5–t7 (N,N), t6–t8 (P,P). Nieznane pary to t1–t3 oraz t3–t5. W tej tabeli nie ma zawijania ostatniej pozycji do pierwszej.

T2–t4 dzielą dwa kroki, więc nie stają się jedną parą po pominięciu zapisu t3. Ustalenie opóźnienia zależy od zadeklarowanego indeksu, nie od liczby pozostałych odczytanych kart. W pełnym modelu ośmiu znaków brakuje jednej wartości, więc nie ustalono średniej pełnej serii. Cztery jawne P i trzy jawne N nie dowodzą, że brakujące t3 to N, gdyż nie zadeklarowano obowiązku zrównoważenia tej serii. Nie używamy wzoru dla pełnych ośmiu zrównoważonych znaków bez dodatkowych założeń i nie imputujemy wartości. Można opisać zestaw kompletnych par, ale jest to odrębne zadanie od pełnej autokorelacji.

## 🔎 Stacja 5

H zawiera osiem kart, średnia zero, r(1)=5/8. J zawiera cztery karty P P N N z pozycji t3–t6, jego średnia również wynosi zero. Trzy pary to PP, PN, NN. Suma iloczynów wynosi jeden, mianownik w J to cztery, zatem r(1)=1/4. H tworzy siedem par, J trzy. Nie dodajemy do J pary t2–t3 ani t6–t7, ponieważ wykraczają poza ustaloną granicę. Wynik J różni się od H mimo braku zmiany treści którejkolwiek karty t3–t6.

Mniejsze okno nie musi być reprezentatywne dla pełnej serii. W zadaniu J obejmuje okolice zmiany z P na N, więc różnią się udział przejść i mianownik. Nie znamy zasad wyboru okna ani długości całej rzeczywistej historii poza tym fikcyjnym opisem. Wystarczy podać konkretny zakres t3–t6 i konwencję obliczenia. Wniosek: zmiana okna analizy może zmienić miarę bez zmiany pojedynczej wartości. Nie dowodzi to zmiany przebiegu zjawiska, a wybór okna nie jest dowolnym sposobem poprawiania oczekiwanego wyniku.

## 🔎 Stacja 6

K jest identyczne z C ze stacji pierwszej. Pary k=1: PP, PN, NN, NP, PP, PN, NN; r(1)=1/8. Pary k=2: PN, PN, NP, NP, PN, PN; r(2)=−6/8. Oba archiwa są identyczne w zadeklarowanym obserwowanym fragmencie, dlatego dają identyczne wartości. Jedno ma opisany mechanizm ręcznego ułożenia, drugie nie. Nie wynika z tego, że mechanizmy tworzenia były takie same. Różne mechanizmy mogłyby wytworzyć ten sam skończony zapis.

Nie znamy dziewiątej karty. Ujemna autokorelacja na opóźnieniu dwa w oknie 1–8 nie daje bezbłędnej prognozy punktu 9. Przykładowy uczciwy raport: „Oba ośmiopozycyjne szeregi mają ten sam rozkład i następstwo. W przyjętej konwencji r(1) wynosi 1/8, r(2) wynosi −6/8 dla pozycji 1–8. Identyczność tych wartości nie ustala mechanizmu drugiego archiwum ani wartości następnej karty”. Nie interpretujemy wyniku zdrowotnie i nie przypisujemy go rzeczywistemu klimatowi.

## 📋 Rubryka samodzielna

Każda stacja: 0 punktów za brak poprawnej reguły lub rachunku; 1, gdy część rachunku lub interpretacji jest poprawna, ale brak zakresu; 2 za poprawne pary, rachunek tam, gdzie jest wymagany, oraz ograniczenie wniosku. Maksymalnie 12. Bez progu zaliczenia.

- Stacja 1: odrębność rozkładu i następstw, poprawne opóźnienia.
- Stacja 2: zero na jednym opóźnieniu i brak dowodu niezależności.
- Stacja 3: zachowanie kart nie gwarantuje zachowania kolejności.
- Stacja 4: brak w osi czasu pozostaje na zajmowanej pozycji.
- Stacja 5: określenie okna i jego właściwego mianownika.
- Stacja 6: wynik opisowy nie ustala mechanizmu ani następnego zapisu.

Po stacji z jednym punktem zaznacz oś czasu, przygotuj listę par, a potem przelicz. W każdej wypowiedzi wymień okno i opóźnienie. Nie porównuj różnych konwencji bez wskazania mianownika. GIFT jest osobnym nieocenianym samosprawdzeniem. Źródła i ograniczenia licencji wskazano w karcie uczestnika.

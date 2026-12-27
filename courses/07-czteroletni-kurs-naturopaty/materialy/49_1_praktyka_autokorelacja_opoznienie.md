# 49.1 · Zależność czasowa: autokorelacja i uporczywość sekwencji

## 🎯 Samodzielna praktyka formująca

Moduł 49.1 obejmuje między innymi klimatoterapię i rozumienie kontekstu środowiskowego. Ten niezależny warsztat dotyczy jednego pojęcia statystycznego przydatnego do ostrożnego czytania opisów serii środowiskowych: autokorelacji czasowej. Wszystkie dane są wymyślonymi znakami na kartach fikcyjnego archiwum pogodowego. Nie są temperaturą, ciśnieniem, wilgotnością, danymi ze stacji meteorologicznej ani jakimikolwiek danymi o zdrowiu. Nie interpretujemy pogody, nie prognozujemy warunków, nie proponujemy zabiegów, ekspozycji termicznych ani wskazań. Zadanie nie zawiera progów, parametrów klinicznych lub realnych danych. Uczymy się odróżniać rozkład wartości od ich kolejności.

Po zakończeniu potrafisz zestawić pary zapisów dla opóźnienia jednego i dwóch kroków, obliczyć prosty współczynnik autokorelacji dla symetrycznej, umownej sekwencji, rozpoznać, kiedy identyczne rozkłady wartości dają różne wyniki, odróżnić zerową autokorelację na jednym opóźnieniu od braku zależności oraz poprawnie opisać pominięty punkt czasu. Potrafisz też odróżnić opis występującego wzorca od nieuzasadnionej prognozy. Do wykonania wystarczą kartka, ołówek i ewentualnie kalkulator. Nie wykonujemy żadnych rzeczywistych pomiarów.

## 📘 Kolejność jest informacją

Zwykła tabela częstości mówi, ile razy w zbiorze pojawiła się dana wartość. Nie mówi jednak, kiedy wystąpiła. W szeregach czasowych kolejność może mieć znaczenie. W fikcyjnym archiwum osiem kolejnych kart może mieć cztery znaki P oraz cztery znaki N. W jednym wariancie najpierw umieszczono wszystkie P, następnie wszystkie N. W innym występują naprzemiennie. Oba zbiory mają ten sam rozkład i średnią po ustalonym kodowaniu, lecz odmienne sąsiedztwo. Związek wartości z wcześniejszymi wartościami tej samej zmiennej na określonym opóźnieniu nazywamy autokorelacją. NIST udostępnia definicję i omówienie wykorzystania wykresów autokorelacji w analizie szeregów [1]. NOAA przy omawianiu korelacji klimatycznych zwraca uwagę, że zależność między kolejnymi obserwacjami może zmienić efektywną ilość informacji [2]. Nie używamy ich rzeczywistych danych ani praktyk prognostycznych.

Na kartach oznaczamy P jako umowne +1 i N jako umowne −1. W większości zadań mamy dokładnie cztery P i cztery N w ośmiu kolejnych pozycjach, zatem średnia całej serii wynosi zero. W tej szczególnej sytuacji można użyć prostego współczynnika r(k): sumujemy iloczyny x(t) × x(t+k) dla wszystkich par, które znajdują się w serii, a następnie dzielimy sumę przez sumę kwadratów całej serii. Mianownik wynosi osiem. Jest to szczególny przypadek konwencji próbnej autokorelacji z centrowaniem wokół wspólnej średniej całej serii. Gdy średnia nie wynosi zero, trzeba uwzględnić centrowanie; dziś nie uogólniamy skróconego rachunku poza zadeklarowany model. Wartości r(1) i r(2) są bezwymiarowymi współczynnikami opisującymi osiem fikcyjnych zapisów.

Iloczyn dwóch znaków o tym samym kodzie jest +1; dwóch różnych −1. Dla opóźnienia k=1 porównujemy pozycje 1 i 2, 2 i 3, 3 i 4, aż do 7 i 8. Mamy siedem par. Dla k=2 porównujemy 1 i 3, 2 i 4, aż do 6 i 8. Mamy sześć par. Nie zawijamy końca serii do jej początku. Obie sumy dzielimy przez osiem zgodnie z konwencją. Wskutek skończonego okna maksymalna możliwa wartość bezwzględna nie musi wynosić jeden dla dodatniego opóźnienia. To nie jest odsetek zgodnych par. Jeżeli ktoś podaje indeks zgodności, jego mianownikiem może być liczba par, ale jest to odrębna miara.

Po dodatnim wyniku r(1) w danej sekwencji wolno powiedzieć, że w tym oknie przeważają zgodne pary na opóźnieniu jeden. Po ujemnym wyniku przeważają pary przeciwnych znaków. Równość r(2) zero oznacza jedynie równoważenie się dodatnich i ujemnych iloczynów w tej konkretnej konwencji, na tym opóźnieniu. Nie jest dowodem niezależności, losowości, braku innych zależności lub bezpiecznego przewidywania następnej wartości. Krótka seria może wyglądać uporczywie, ale nie wystarczy do ustalenia mechanizmu zjawiska. Nie stosujemy testów ani progów istotności.

## 🧩 Rozwiązany przykład

| Pozycja t | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| A | P | P | P | P | N | N | N | N |
| B | P | N | P | N | P | N | P | N |

A: dla k=1 pary 1–2, 2–3, 3–4 są zgodne; 4–5 jest przeciwna; 5–6, 6–7, 7–8 są zgodne. Sześć dodatnich, jedna ujemna, suma pięć. r(1)=5/8. Dla k=2 pary 1–3, 2–4 są zgodne; 3–5 i 4–6 przeciwne; 5–7 i 6–8 zgodne. Suma cztery minus dwa wynosi dwa; r(2)=2/8.

B: wszystkie siedem par na opóźnieniu jeden jest przeciwnych; suma −7, r(1)=−7/8. Wszystkie sześć par na opóźnieniu dwa daje tę samą etykietę; suma sześć, r(2)=6/8. Rozkład P oraz N jest identyczny jak w A, średnia równa zero. To kolejność tworzy różnicę w wartościach. Zależność nie musi zachowywać tego samego znaku na kolejnych opóźnieniach. Nie wolno opisywać B jako ogólnie „niezależnej” dlatego, że r(1) jest ujemny.

A i B są dwoma konkretnymi, deterministycznie zapisanymi modelami papierowymi. Nie stanowią dwóch rzeczywistych historii klimatycznych. Możemy odtworzyć wszystkie pary na zadeklarowanym odcinku, ale nie mamy informacji o dalszych kartach. Nawet zauważenie długiej serii P lub naprzemienności nie jest podstawą do przypisywania przyczyn, prognozowania zjawisk środowiskowych czy wyprowadzania zaleceń zdrowotnych.

## 🖼️ Mapa pojęć

[Statyczna autorska infografika SVG](49_1_praktyka_autokorelacja_opoznienie.svg) · [Interaktywna mapa H5P](../h5p/49_1_praktyka_autokorelacja_opoznienie.h5p) · [Klucz do ćwiczeń](49_1_praktyka_autokorelacja_opoznienie_klucz.md) · [Samosprawdzenie](49_1_praktyka_autokorelacja_opoznienie_samosprawdzenie.gift).

```mermaid
flowchart TD
A["Zachowaj kolejność kart"] --> B["Wybierz opóźnienie k"]
B --> C["Zestaw istniejące pary t i t+k"]
C --> D["Zsumuj iloczyny z ich znakami"]
D --> E["Podziel przez sumę kwadratów"]
E --> F["Opisz wynik tylko dla tego okna i opóźnienia"]
```

Alternatywa: najpierw zachowaj kolejność kart, następnie ustal opóźnienie. Zestaw pary w danym oknie bez zawijania, zsumuj iloczyny z ich znakami, podziel przez ustalony mianownik i ogranicz wniosek do tego okna. W H5P odsłoń cztery obszary, przejrzyj nieruchome etapy albo jednorazową animację czterosekundową, odpowiedz na dwa pytania z feedback. Tekst i SVG zastępują animację. Nie potrzeba dźwięku, rozpoznawania barw ani odtwarzania automatycznego. Pakiet sprawdzono statycznie, bez importu do Moodle.

## 🧪 Sześć stacji papierowych

### 1 · Identyczny rozkład, odmienne następstwa

C zawiera P P N N P P N N, D zawiera N N N N P P P P. Obie serie mają osiem pozycji, żadnych luk, cztery P i cztery N. Porównujemy obserwacje wyłącznie w obrębie ich zdefiniowanego okna.

a) Podaj rozkład obu serii, ich średnią przy kodowaniu ±1. b) Zapisz siedem par dla k=1 oraz sześć dla k=2 w C i D. c) Oblicz obie wartości r(k). d) Porównaj znaczenie wyników na opóźnieniu jeden i dwa. Czy ten sam rozkład wartości umożliwia obliczenie autokorelacji bez ich kolejności? Uzasadnij na konkretnym kontrprzykładzie.

### 2 · Zero dla jednego opóźnienia

Seria E to N P P P P N N N. Wszystkie karty mają zadeklarowany indeks t, nie ma braków. Autor raportu twierdzi, że r(2) równe zero dowodzi, iż kolejne obserwacje są niezależne.

a) Zapisz iloczyny dla k=1 i k=2. b) Oblicz r(1) i r(2). c) Wskaż, dlaczego stwierdzenie autora nie wynika z rachunku. d) Oblicz dodatkowo r(3), jeśli chcesz: rozważ, czy wniosek zmienia się po wyborze kolejnego opóźnienia. Nie przeprowadzaj testu istotności ani nie orzekaj o losowości procesu.

### 3 · Przestawione karty

W katalogu F osiem kart ma kolejność P P P P N N N N. Osoba sporządzająca raport segreguje je według etykiety, lecz oryginalnie kolejność była P N P N P N P N. Nie utraciła żadnej karty, ale nie zachowała czasu w kopii. Nikt nie zmienił wartości na karcie.

a) Porównaj rozkłady wartości i średnią. b) Oblicz r(1) dla oryginalnej i posortowanej sekwencji według ustalonego wzoru. c) Uzasadnij, dlaczego zachowanie zestawu etykiet nie oznacza zachowania właściwości sekwencji. d) Wyjaśnij różnicę pomiędzy obliczeniem autokorelacji z oryginalnych indeksów i z uporządkowanej listy. Czy można z samej listy posortowanej odzyskać pierwotny porządek?

### 4 · Nieciągły zapis

W serii G zadeklarowano karty t1 P, t2 N, t3 niewiadoma, t4 P, t5 N, t6 P, t7 N, t8 P. Nie ustalono treści t3. Autor kopii pomija t3 i zestawia t2 bezpośrednio z t4 jako parę k=1. Zadanie nie wymaga obliczania współczynnika z niepełnej serii.

a) Wypisz wszystkie pary k=1, których obie treści znamy. b) Wypisz istniejące pary k=2 z dwiema znanymi wartościami. c) Dlaczego t2–t4 jest parą k=2 niezależnie od braku odczytu t3? d) Wyjaśnij, dlaczego ustalona wcześniej konwencja ośmiu zrównoważonych znaków nie może być automatycznie użyta do G. Nie wstawiaj domyślnej wartości.

### 5 · Okno i uporczywość

Seria H ma P P P P N N N N. Odrębny wykaz J dotyczy tylko środkowych czterech pozycji H, t3–t6, czyli P P N N. Nie kopiuje wszystkich danych. Używając dla J odpowiedniej sumy kwadratów czterech znaków (wciąż średnia zero), możemy obliczyć r(1) wyłącznie dla tego krótszego okna.

a) Oblicz r(1) dla H i J, odnotuj rozmiar i zakres obu serii. b) Podaj, dlaczego różne wartości nie muszą oznaczać, że ktoś zmienił któryś znak. c) Wskaż, ile par powstaje w każdym oknie i dlaczego nie wolno dopisywać par przekraczających jego granicę. d) Czy krótkie okno może być bezwarunkowo reprezentatywne dla całego szeregu? Wyjaśnij, od jakiej informacji zależy odpowiedź.

### 6 · Rachunek a wniosek o mechanizmie

Dwa fikcyjne archiwa mają tę samą sekwencję K, P P N N P P N N. Autor pierwszego dokumentu opisuje ją jako wzorzec złożony ręcznie. Autor drugiego nie podał mechanizmu powstania. Badacz wyliczył r(1) i r(2) i twierdzi, że identyczne współczynniki dowodzą identycznego sposobu tworzenia kart. Inna osoba mówi, że r(2) ujemne pozwala bezbłędnie powiedzieć, jaka będzie dziewiąta karta.

a) Zapisz oba współczynniki K, posługując się parami. b) Rozróżnij wynik opisowy od twierdzenia o mechanizmie tworzenia. c) Wskaż, dlaczego nie znamy dziewiątej karty obu archiwów. d) Zbuduj trzyzdaniowy komunikat: opis danych, zakres współczynnika i ograniczenie wnioskowania. Nie wyprowadzaj żadnej prognozy rzeczywistej pogody ani interpretacji zdrowotnej.

## 📚 Źródła i materiały

1. [NIST, Autocorrelation](https://itl.nist.gov/div898/handbook/eda/section3/eda35c.htm), USA, EN, podręcznik statystyczny, definicja i pojęcie opóźnienia; przykłady własne.
2. [NOAA Physical Sciences Laboratory, WRIT Seasonal Correlation: Caveats](https://www.psl.noaa.gov/data/atmoswrit/corr/caveats/), USA, EN, kontekst ostrożności w analizie zależności czasowych; nie pobierano danych klimatycznych.
3. [NIST, Autocorrelation Plot](https://itl.nist.gov/div898/handbook/eda/section3/autocopl.htm), EN, rozróżnienie braku autokorelacji od losowości.
4. [Peter Kempthorne, Lecture 12: Time Series Analysis](https://www.youtube.com/watch?v=qlytPllimpQ), MIT OpenCourseWare, USA, EN, 3.12.2025, fragmentaryczne pojęcia szeregów; metadane wskazują CC BY-NC-SA, lecz nie kopiujemy zasobów.
5. [NPTEL IIT Bombay, Lecture 13: ACF and PACF](https://www.youtube.com/watch?v=_YL_rVjzfLc), Indie, 24.03.2024, EN według metadanych, pojęcie opóźnienia i ACF.
6. [NPTEL-NOC IITM, Relaxing the Assumptions of CLRM: Autocorrelation](https://www.youtube.com/watch?v=mv8qp67z8NU), Indie, 8.06.2021, EN według opisu, dodatkowo wskazuje znaczenie założeń niezależności; nie wykorzystujemy opisanych testów.

Sprawdzono publiczne metadane, bez odtwarzania i bez kopiowania grafik lub nagrań. Z wyjątkiem wskazanej licencji MIT, licencje ponownego użycia nagrań nie były potwierdzone. Nie znaleziono równie trafnych sprawdzonych filmów PL/CZ/SK/RU/ZH/JA. Wszystkie liczby, oznaczenia i grafiki są autorskie, nie są danymi z żadnej stacji meteorologicznej. Materiał nie służy do prognozowania pogody ani podejmowania decyzji dotyczących zdrowia.

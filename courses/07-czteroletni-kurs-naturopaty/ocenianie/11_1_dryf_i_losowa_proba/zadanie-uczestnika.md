# 11.1 — Zadanie oceniane: losowa próba i neutralny dryf w kolekcji papierowych znaków

**Powiązanie:** [11.1 temat kursu](../../11_1_mikrobiologia_medyczna_i_parazytologia.md). Ćwiczenie ocenia rozumienie różnicy pomiędzy oczekiwaną proporcją, zrealizowaną próbą i systematycznie odmienną regułą wyboru. Nie przedstawia mikroorganizmów, genów, rzeczywistych zbiorów, ekspozycji ani danych klinicznych. Wszystkie znaki, kopie i liczby są fikcyjne. Nie stosować do wnioskowania o osobach, realnych zjawiskach medycznych, diagnozie, leczeniu czy badaniu. Nie wykonujemy żadnej rzeczywistej procedury. Praktyka wyłącznie na papierze.

## 🔍 Teoria potrzebna do zadania

W skończonym zbiorze papierowych ilustracji mogą występować dwa symbole: X i O. Przyjmijmy, że nie mają żadnego skutku poza odmiennym wyglądem. Różnice ich udziałów mogą powstać nawet wtedy, gdy żadna reguła nie preferuje jednej etykiety. Analogiczna własność w matematycznych modelach biologicznych jest opisywana jako neutralny dryf; przypadkowo ograniczona podkolekcja może mieć proporcję inną niż kolekcja macierzysta. Nie przenosimy tego analogicznego modelu na konkretne organizmy ani przypadki zdrowotne. Przedmiotem oceny jest poprawne rozumowanie na symbolicznych zbiorach.

Rozróżniamy trzy rzeczy: udział źródłowy p, czyli liczba oznaczeń X podzielona przez liczność wszystkich oznaczeń; liczność n nowych miejsc na fikcyjnej planszy; liczbę X w nowej planszy, K. Zrealizowany udział to K/n. W modelu, w którym każde miejsce jest niezależnie wypełniane ze stałego rozkładu o prawdopodobieństwie X równym p, K ma rozkład dwumianowy. Nie jest to opis czynności rzeczywistych, tylko założenie o rozkładzie prawdopodobieństwa fikcyjnych danych. W tym modelu wartość oczekiwana K wynosi np, a wartość oczekiwana K/n wynosi p. Wariancja udziału K/n to p(1−p)/n. Oczekiwany udział nie jest gwarantowanym wynikiem jednej planszy. Im mniejsze n przy ustalonym p, tym większa wariancja udziału, choć nie każdy pojedynczy mały zestaw musi być bardziej odległy od p niż każdy większy zestaw.

W takich warunkach prawdopodobieństwo dokładnie k znaków X w fikcyjnej kolekcji to liczba kombinacji n po k pomnożona przez p do potęgi k i (1−p) do potęgi n−k. W szczególności prawdopodobieństwo samego O wynosi (1−p)^n, a samego X wynosi p^n. To prawdopodobieństwa modelowe, nie prognozy kliniczne. Gdy p jest większe od zera i mniejsze od jedności, oba skrajne wyniki są możliwe mimo braku preferowania symboli. Gdy źródło zawiera wyłącznie O i model dopuszcza jedynie kopie jego etykiet, nowa plansza nie może zawierać X. Odwrócenie tej sytuacji wymagałoby zmiany modelu źródła, a nie tylko zwiększenia n.

Jeśli kolejna plansza używa jako p proporcji z poprzedniej planszy, nadal przy neutralnym modelu warunkowa wartość oczekiwana kolejnego udziału równa jest udziałowi bieżącemu. Nie oznacza to, że wszystkie ścieżki pozostają przy udziale początkowym. Mogą dojść do stanu skrajnego, a po jego osiągnięciu stan pozostaje skrajny w modelu bez możliwości wprowadzenia nowego znaku. Wiele miejsc na następnej planszy nie odzyskuje automatycznie utraconego typu znaku. Można to zilustrować tablicą stanów, bez przedstawiania jakiegokolwiek rzeczywistego procesu biologicznego.

Model z inną regułą wyboru odróżniamy przez inne prawdopodobieństwo q przy ustalonym p, na przykład przez jawnie zmienioną legendę. Jeśli p=1/2, a q=3/4, oczekiwany udział nowej planszy zmieni się z 1/2 na 3/4. Jedna plansza o udziale 3/4 może jednak pojawić się także przy neutralnej regule. Różnica pomiędzy udziałami nie rozstrzyga mechanizmu bez informacji o regule i kontekście. Analogicznie identyczny wynik końcowy nie dowodzi identycznego przebiegu.

Zapis „nieznany” nie jest symbolem O. Jeżeli znamy ogólną liczbę miejsc oraz część ich wypełnienia, możemy podać zakres możliwego udziału, ale nie punktową odpowiedź bez dodatkowych założeń. Kopia tej samej planszy nie jest niezależną realizacją losową. Rozkład dwumianowy wymaga stałego p i niezależności miejsc; odmienny model, w którym raz wybrany symbol wypełnia wszystkie miejsca, ma tę samą oczekiwaną proporcję, lecz inną wariancję i rozkład. Właśnie dlatego warunki modelu są równie ważne jak obliczenia.

## Przykład rozwiązany W

Katalog wzorcowy ma po cztery symbole X i O, p=1/2. Fikcyjna plansza S ma n=2; cztery jednakowo prawdopodobne zapisy uporządkowanych par to XX, XO, OX i OO. Podział K: 0 z prawdopodobieństwem 1/4, 1 z prawdopodobieństwem 1/2, 2 z prawdopodobieństwem 1/4. Wartość oczekiwana udziału wynosi 0·1/4 + 1/2·1/2 + 1·1/4 = 1/2. Mimo to połowa plansz ma udział różny od oczekiwanego. Wariancja udziału wynosi 1/8; prawdopodobieństwo skrajnego wyniku (0 albo 1) to 1/2.

Dla niezależnej planszy T z n=4 przy tym samym p, prawdopodobieństwo samego X wynosi 1/16, samego O również 1/16. Łącznie 1/8. Wariancja udziału wynosi 1/16. Oczekiwanie pozostaje 1/2. Gdyby na kartach T umieszczono cztery kopie jednego wcześniej wylosowanego symbolu, prawdopodobieństwo skrajnego wyniku wynosiłoby 1, nie 1/8. W obu wersjach oczekiwanie wynosi 1/2, ale druga nie spełnia założenia niezależności. Nie można pomylić czterech zapisanych znaków z czterema niezależnymi wynikami.

Przypuśćmy, że S=XX, czyli udział wynosi 1, i że następna fikcyjna plansza używa p=1 z S, n=4. Może zawierać wyłącznie XXXX. Nie jest to „otrzymanie nowej informacji” o pierwotnym katalogu. Zrealizowana proporcja małej planszy stała się rozkładem odniesienia kolejnego modelu. Jeśli zamiast tego T używa pierwotnego p=1/2, ponownie rozważamy wszystkie pięć możliwych wartości K. Ten sam rozmiar planszy nie przesądza, który model zastosowano. W dokumentacji musimy wskazać źródło p.

![Kolekcja odniesienia po cztery X i O, dwuznakowa realizacja, kolejna plansza oparta na niej i niezależna plansza z oryginalnego źródła](../../materialy/11_1_dryf_i_losowa_proba.svg)

Alternatywa: A katalog ma udział 1/2; B plansza XX ma udział 1; C model wykorzystujący wyłącznie B daje XXXX; D niezależny model odwołujący się do A może dać np. XOXO. To odrębne hipotetyczne ścieżki.

```mermaid
flowchart TD
    A["📝 Źródło p"] --> B["Niezależna plansza o n miejscach"]
    B --> C["Obserwowane K/n"]
    C --> D{"Czy nowa plansza zależy od poprzedniej?"}
    D -->|Tak| E["Warunkowe p to poprzedni udział"]
    D -->|Nie| F["Zachowaj pierwotne p"]
    E --> G["Porównaj oczekiwanie i możliwe realizacje"]
    F --> G
```

Alternatywa diagramu: odróżnij proporcję źródła od proporcji realizacji i sprawdź, czy kolejna plansza odwołuje się do poprzedniego udziału, czy do pierwotnej proporcji.

## ✍️ Cztery stacje oceniane

Za każdą z 24 odpowiedzi można zdobyć jeden punkt. Łącznie 24 punkty; nie ustalamy progu zaliczenia. Przy każdej stacji przedstaw obliczenia i jedno zdanie uzasadnienia. Nie wykonuj rzeczywistego losowania; używaj podanych hipotetycznych wyników i rozkładów.

### A — rozkład i udział

Źródło A ma p=1/2, a model zakłada niezależne miejsca.

A.1. Dla n=3 wypisz wszystkie osiem uporządkowanych zapisów X/O. Policz, ile zawiera K=0, 1, 2, 3. Zapisz prawdopodobieństwa i sprawdź ich sumę.

A.2. Oblicz oczekiwane K i oczekiwany udział. Wyjaśnij, dlaczego oczekiwana liczba znaków może nie być liczbą całkowitą i dlaczego żadna plansza o n=3 nie musi mieć udziału dokładnie 1/2.

A.3. Oblicz prawdopodobieństwo wyniku skrajnego dla n=3 i n=6. Porównaj liczby, nie utożsamiaj skrajnego wyniku z przewagą symbolu.

A.4. Oblicz wariancję udziału dla n=3 i n=6. Wskaż stosunek wariancji i uzasadnij, dlaczego dwukrotna liczność nie oznacza dwukrotnie mniejszego odchylenia standardowego.

A.5. Porównaj dwa fikcyjne zapisy: S ma n=3, K=2; T ma n=6, K=4. Czy udziały są identyczne? Czy prawdopodobieństwo konkretnej liczby K jest identyczne przy wspólnym p? Wyjaśnij.

A.6. W T znamy cztery X i jedno O, a ostatni znak jest nieznany. Podaj przedział możliwej proporcji X. Wskaż, czy można automatycznie zastąpić nieznany znak O.

### B — zmiana odniesienia po ograniczeniu kolekcji

| Hipotetyczna ścieżka | Udział źródłowy | Pierwsza plansza | Kolejna plansza |
|---|---:|---|---|
| B1 | 1/2 | XX | XXXX |
| B2 | 1/2 | OO | OOOO |
| B3 | 1/2 | XO | XXOO |

W każdej ścieżce druga plansza korzysta wyłącznie z udziału pierwszej i ma n=4.

B.1. Wyznacz p drugiej planszy w każdej ścieżce. Wskaż, które są stanami skrajnymi.

B.2. Oblicz warunkową oczekiwaną liczbę X drugiej planszy w każdej ścieżce. Porównaj ją z obserwowanymi K.

B.3. Podaj prawdopodobieństwa trzech wskazanych wyników drugiej planszy, licząc dokładnie odpowiednią wartość K, nie konkretną kolejność.

B.4. Przyjmij inny model B4: druga plansza odwołuje się ponownie do początkowego p=1/2 niezależnie od pierwszej. Oblicz prawdopodobieństwo K=4 przy pierwszej XX. Porównaj z B1.

B.5. Z pierwszej planszy OO sporządzono następną o n=12, nadal z p=0. Czy oczekiwanie i realizacja odtwarzają źródłowy udział 1/2? Podaj warunek, przy którym X mogłoby wystąpić w innym modelu, bez projektowania żadnego rzeczywistego procesu.

B.6. Napisz dwa możliwe opisy tablicy z widocznym jedynie XXXX. Jeden ma wskazywać źródło skrajne, drugi źródło mieszane. Wskaż, dlaczego jedna tablica nie rozstrzyga historii.

### C — reguła neutralna i inny rozkład

Mamy dwie jawne legendy dla źródła p=1/2. N mówi, że każda hipotetyczna pozycja ma q=1/2. Z mówi, że każda pozycja ma q=3/4. W obu model zakłada n=4 i niezależność.

C.1. Wyznacz oczekiwane K i udział dla N oraz Z. Wyjaśnij różnicę między p źródłowym i q związanym z regułą.

C.2. Oblicz prawdopodobieństwo K=3 w obu modelach. Czy obserwacja K=3 eliminuje jeden z nich?

C.3. Oblicz prawdopodobieństwo K=0 w obu modelach; sprawdź, czy jest zerowe w którymkolwiek. Odróżnij „mało prawdopodobne” od „niemożliwe”.

C.4. Na dwóch planszach wyniki to K=4 i K=2. Jeśli obie są niezależnymi realizacjami N o n=4, jaki jest wspólny udział? Czy dokładnie ten sam wspólny udział jest możliwy w modelu Z? Podaj uzasadnienie na podstawie dodatnich prawdopodobieństw.

C.5. W trzeciej legendzie V wszystkie cztery miejsca powtarzają jeden wspólny znak z q=1/2. Oblicz oczekiwany udział i jego wariancję. Porównaj z N, wyjaśnij wpływ zależności.

C.6. Sformułuj notatkę o ograniczeniu danych: zapisano tylko K=3, n=4, bez legendy. Wskaż, co można stwierdzić o proporcji i czego nie można stwierdzić o prawdopodobieństwie, regule lub niezależności.

### D — katalog powtórek i zrealizowane proporcje

| Identyfikator | n | K | Uwagi |
|---|---:|---:|---|
| A | 2 | 2 | źródło p=1/2 |
| B | 4 | 1 | źródło p=1/2 |
| C | 4 | 3 | źródło nieznane |
| A-kopia | 2 | 2 | kopia A |

D.1. Oblicz udziały A, B i C. Odróżnij udział A-kopia od nowej realizacji. Ile odrębnych plansz jest tu potwierdzone?

D.2. Oblicz wspólny udział A i B, ważony liczbą miejsc, oraz nieważoną średnią udziałów A i B. Wyjaśnij, które pytanie odpowiada każdej liczbie i dlaczego są różne.

D.3. Oblicz wspólny udział A, B, C z i bez błędnego dodania A-kopia. Wyjaśnij, dlaczego status kopii jest ważny, nawet jeśli prawidłowe K i n samej kopii nie budzą wątpliwości.

D.4. Odnotowano dodatkową planszę D o n=4, dla której K jest nieznane. Podaj zakres wspólnego udziału A, B, C, D przy założeniu, że są to cztery odrębne plansze. Nie zakładaj q, jeżeli go nie podano.

D.5. Porównaj hipotezy o C: pochodzi z tego samego pierwotnego źródła co A i B albo używa udziału A jako q. Czy C z K=3 jest zgodna z obydwoma hipotezami przy założeniu modelu bez dodatkowych symboli? Uzasadnij bez przypisywania prawdziwego pochodzenia.

D.6. Zaproponuj kartę metadanych zawierającą identyfikator, źródło p, regułę q, n, K, status niezależności oraz status kopii. Wytłumacz, która rubryka jest konieczna do rozstrzygnięcia warunkowego oczekiwania, a która chroni przed liczeniem tego samego dokumentu dwukrotnie.

## 📱 Materiał interaktywny

[Pakiet H5P](../../h5p/11_1_dryf_i_losowa_proba.h5p): cztery hotspoty, cztery fazy odkrywania plansz, własny czteroklatkowy GIF (po 1,8 sekundy, bez pętli) i trzy pytania z feedbackiem. Treść oraz diagram dostępne też bez animacji w powyższym tekście. Walidacja statyczna pakietu nie zastępuje testu renderu w Moodle.

## 📚 Źródła

- NIST/SEMATECH, [Binomial Distribution](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm), EN, podręcznik statystyczny, data strony niepotwierdzona.
- OpenStax, [Population Evolution](https://openstax.org/books/biology-2e/pages/19-1-population-evolution), EN, Biology 2e (2018); pojęcie neutralnego dryfu jako kontekst teoretyczny, bez zastosowań klinicznych.
- ZPE, [Dryf genetyczny](https://zpe.gov.pl/a/przeczytaj/DFcTBm5QK), PL, publiczny materiał edukacyjny, data strony niepotwierdzona.
- Khan Academy, [Genetic drift, bottleneck effect and founder effect](https://www.youtube.com/watch?v=IRTn0iNkAHI), EN, USA, 2016 wg metadanych.
- Universitat Politècnica de València, [Binomial Distribution](https://www.youtube.com/watch?v=ZR7iIlp_dAA), 2022 wg metadanych, Hiszpania; język materiału niepotwierdzony (opis EN).
- [DRYF GENETYCZNY – ewolucjonizm – KOREPETYCJE z BIOLOGII – 179](https://www.youtube.com/watch?v=px07vs307ow), PL, kanał Korepetycje z Biologii, 2019 wg metadanych; pomocniczy materiał edukacyjny, nie źródło decyzji zdrowotnych.

Publiczne metadane zweryfikowano 27.12.2026. Nie odtwarzano nagrań, nie pobierano chronionych fragmentów, nie potwierdzono licencji na reprodukcję, napisów ani dostępności regionalnej. Wszystkie grafiki zadania są oryginalne.

Wyniki przekaż jako cztery tabele i notatki. Odrębny [klucz prowadzącego](klucz-prowadzacego.md) oraz [bank pytań GIFT](../../question-bank/11_1.gift) stanowią materiały oceniania.

# 5.2. Praktyka formująca: interferencja, amplituda i jasność modelowego obrazu

🔷 **Cel:** poszerzyć wyobraźnię dotyczącą powstawania ziarnistego obrazu na podstawie dwóch niezależnych pojęć: sumowania wartości ze znakiem i przekształcenia sumy do nieujemnej miary prezentacji. Materiał niezależny do kompetencji z programu 5.2: echogeniczność, struktura i standaryzacja opisu. Nie zmieniamy ani nie odtwarzamy rozdziału. To ćwiczenie wyłącznie na kartach z liczbami bez jednostek fizycznych; nie obejmuje wykonywania USG, doboru parametrów aparatury, obrazów osób, diagnoz, progów klinicznych lub interpretowania rzeczywistych badań. 

## 📖 Teoria: znak, suma, miara

Ultrasonografia prezentuje informacje powstałe w wyniku złożonych zjawisk fizycznych. W szczególności ziarnisty wzór obrazu, określany jako *speckle*, może być następstwem interferencji nakładających się sygnałów. Praca Kremkau i Taylora [1] oraz badanie Cardoso i współautorów [2] opisują wpływ interferencji na wzór obrazu. Nie uczymy się na tej podstawie rozpoznawania jakiejkolwiek choroby. Chcemy zrozumieć prostą zależność matematyczną: różne składowe mogą wytworzyć tę samą widoczną wartość, a jednakowa liczba składowych może dać różne wyniki.

Zasada superpozycji w prostym modelu liniowym pozwala dodawać wychylenia ze znakiem [3]. W zadaniu posługujemy się dwiema liczbami a i b w każdej kratce. Ich znaki oznaczają zgodny lub przeciwny kierunek umownego wkładu w jednej chwili modelowej. Najpierw tworzymy S = a+b, a potem umowną miarę jasności J = S². Nie jest to fizyczna kalibracja jednostek USG. Nie odtwarza też logarytmicznej kompresji obrazu ani żadnego konkretnego toru przetwarzania. Kwadrat jest wybrany jako dydaktyczny przykład operacji nieliniowej. Pozwala zobaczyć, że kolejność operacji ma znaczenie.

| Pojęcie | Co oznacza w grze |
|---|---|
| a, b | dwa algebraiczne wkłady w tej samej kratce |
| S | suma ze znakiem |
| J | kwadrat sumy, nieujemna liczba prezentacji |
| P | suma kwadratów wkładów, inna umowna miara |
| Widok | karta zawierająca wartości J, bez dostępu do całej historii a i b |

Zależność J = a²+2ab+b² pokazuje, że J i P nie muszą być jednakowe. Składnik 2ab może być dodatni, zerowy lub ujemny. Dodatkowo J nie rozróżnia przeciwstawnych S o tej samej wartości bezwzględnej, np. 3 i −3. Nie jest więc możliwe odtworzenie dwóch pierwotnych składników z samego J bez dodatkowych założeń. 

![Od dwóch wkładów ze znakiem do jasności modelu](5_2_praktyka_interferencja.svg)

*Rycina 1. Autorski schemat liczb i znaków, bez obrazu medycznego.*

```mermaid
flowchart LR
 A["Wkład a ze znakiem"] --> C["S = a + b"]
 B["Wkład b ze znakiem"] --> C
 C --> D["J = S do kwadratu"]
 A --> E["P = suma kwadratów wkładów"]
 B --> E
 D --> F["Porównanie różnych miar"]
 E --> F
```

Alternatywa: obie liczby można najpierw dodać i podnieść sumę do kwadratu albo najpierw podnieść każdą do kwadratu i zsumować wyniki. Operacje te na ogół prowadzą do różnych wartości. 

## 🧩 Przykład rozwiązany

W kratce K1 a=2, b=2. S=4, J=16, P=8. W K2 a=2, b=−2. S=0, J=0, P=8. W obu przypadkach suma kwadratów wkładów jest taka sama, czyli 8. Liczba wkładów również jest taka sama, dwa. W pierwszej kratce znaki zgodne prowadzą do większej wartości J, druga pokazuje zerową sumę mimo dwóch niezerowych składników. Zero J nie jest dowodem, że nie było żadnych wkładów. 

W K3 a=3, b=−1, więc S=2 i J=4. W K4 a=1, b=1, więc także S=2 i J=4. Jeżeli otrzymamy wyłącznie ostatnią kartę z J=4, nie odróżnimy K3 od K4. Obie mają tę samą końcową miarę mimo odmiennych par liczb. Przykład nie służy obliczaniu rzeczywistej echogeniczności; przypomina, że widok jest informacją po przekształceniu, a nie bezpośrednim spisem obiektów.

## ✍️ Stacja A. Cztery pary i trzy miary

| Pole | a | b |
|---|---:|---:|
| A1 | 3 | 3 |
| A2 | 3 | −3 |
| A3 | −3 | −3 |
| A4 | 4 | 1 |

Oblicz S, J i P dla wszystkich pól oraz składnik 2ab. Zaznacz, gdzie J przewyższa P, gdzie jest mniejsze, gdzie dwa pola mają tę samą J. Wskaż dwie informacje, których nie odzyskasz z samego J. Zapisz, czy pole A2 nie zawiera wkładów. Wyjaśnij różnicę między zerową sumą, zerową prezentacją i brakiem danych. Wszystkie jednostki są abstrakcyjne; nie używaj wartości granicznych ani rzeczywistych jednostek echogeniczności.

## ✍️ Stacja B. Dwie mapy o tym samym P

W poniższych tabelach każda pozycja zawiera dwie liczby. Mapa M1: pierwszy wiersz (2,2), (2,−2); drugi (−2,−2), (−2,2). Mapa M2: pierwszy wiersz (2,−2), (2,2); drugi (−2,2), (−2,−2). Przyjmij identyczną liczbę wkładów i wspólną numerację pól.

Narysuj mapę S, J i P dla obu kart. Zaznacz, czy P zmienia się w którejkolwiek kratce, a następnie porównaj J. Oblicz średnią J w każdej mapie. Czy jednakowa średnia dowodzi jednakowej organizacji przestrzennej wartości? Wyjaśnij, dlaczego samo przestawienie znaków może zmienić wzór jasnych i ciemnych pól mimo niezmiennego P. Nie nazywaj wzoru prawdziwym obrazem tkanki.

## ✍️ Stacja C. Utrata informacji o znaku

Autor przekazał wyłącznie wartości J: 0, 1, 4, 9. Dla każdej wartości wskaż wszystkie dopuszczalne całkowite S. Dla J=9 podaj przynajmniej trzy różne pary całkowitych a,b prowadzące do tego samego wyniku (w tym przynajmniej jedną o przeciwnych znakach). Dla J=0 podaj jeden wariant z obiema liczbami zerowymi i jeden z niezerowymi liczbami wzajemnie się znoszącymi.

Następnie osoba ucząca się mówi „J=9 dowodzi, że były trzy wkłady”. Zapisz odpowiedź wyjaśniającą, że liczba wkładów w naszym modelu jest zdefiniowana przez instrukcję, niezależnie od wartości J. Czy każda karta o jasności 9 musi być sumą dwóch wkładów? Odpowiedz oddzielnie dla reguły naszej gry i dla ogólnej informacji o pojedynczej liczbie. 

## ✍️ Stacja D. Średnia i kwadrat

Rozpatrz cztery umowne wartości S: 2, −2, 4, −4. Oblicz średnią S i jej kwadrat, następnie średnią kwadratów J. Oblicz także średnią wartości bezwzględnej S. Wyjaśnij, dlaczego średnia S może być zerowa, chociaż wszystkie cztery liczby są niezerowe. Porównaj ze zbiorem 3, 3, 3, 3. 

W dalszej części uczestnik dostał dwie tabele. Pierwsza zawiera średnią S, druga średnią J. Obie podpisano „wartość średnia”. Zaproponuj dwa jednoznaczne tytuły. Nie przygotowuj zaleceń co do przetwarzania rzeczywistych obrazów, tylko przejrzysty opis operacji na dostarczonych liczbach.

## ✍️ Stacja E. Nierównoważność dwóch prezentacji

Karta E1 zawiera S = 1, 2, 3 i J = 1, 4, 9. Karta E2 pochodzi z tych samych trzech pól i przedstawia K = 2J + 5. Oblicz K dla każdego pola. Czy zmiana wyświetlanych wartości dowodzi zmiany składowych modelu? Autor E3 podaje nowy sposób prezentacji, który zamienia wszystkie J większe niż 4 na 4, pozostawiając pozostałe bez zmian. Oblicz E3 i wskaż, w którym miejscu utracono możliwość rozróżnienia dwóch pól.

Porównaj trzy mapy: czy zachowują kolejność wszystkich pól? Czy mają identyczne różnice wartości? Czy można odtworzyć pierwotne J po przekształceniu E2 przy znanej regule? Czy można jednoznacznie odzyskać każdą wartość z E3 przy znajomości jedynie nowej liczby i reguły? Przykład jest analizą abstrakcyjnych funkcji, nie instrukcją ustawiania aparatu.

## ✍️ Stacja F. Ostrożny opis mapy

Dwie mapy z ośmiu kratek przedstawiono jako osobne rysunki tego samego modelu. Pierwsza zawiera wartości J: 0, 4, 0, 4, 4, 0, 4, 0. Druga: 1, 1, 1, 1, 1, 1, 1, 1. Nie udostępniono a i b, nie podano zasady, według której stworzono mapę drugą. Uczestnik otrzymuje hasło „drugie pole jest bardziej jednorodne, zatem źródło stało się jednorodne”. 

Oblicz średnią, minimum i maksimum obu map. Zaznacz, co jest obserwacją dotyczącą prezentacji i co wykracza poza dane. Wymyśl dwie odrębne możliwe historie *matematyczne*, zgodne z drugą mapą, bez wskazywania, która miała miejsce. Sformułuj zwięzły opis do dokumentacji edukacyjnej z zaznaczeniem reguły nieznanej. Nie uzasadniaj żadnego wniosku o prawdziwej tarczycy lub innej strukturze biologicznej.

## 🎮 Ćwiczenie interaktywne

[H5P — od wkładów do obrazu](../h5p/5_2_praktyka_interferencja.h5p) zawiera oryginalną infografikę, cztery punkty odkrywania, cztery fazy prezentacji, autorski GIF bez dźwięku i trzy pytania z feedbackiem. Pakiet jest zapisany do recenzji, nie sprawdzano renderu w Moodle. Dostępny odpowiednik tekstowy: przyjmij dwie pary (2,2) i (2,−2), kolejno nazwij wkłady, sumę, kwadrat sumy i granicę wniosku. Następnie wykonaj zadania A–F, [12 pytań samosprawdzenia](5_2_praktyka_interferencja_samosprawdzenie.md), a odpowiedzi porównaj z [kluczem](5_2_praktyka_interferencja_klucz.md).

## 🌍 Źródła

1. Kremkau i Taylor (1986), [Artifacts in ultrasound imaging](https://pubmed.ncbi.nlm.nih.gov/3514956/), artykuł w czasopiśmie AIUM; kontekst speckle i interferencji, bez wskazówek klinicznych.
2. Cardoso, Matsumoto, Furuie (2012), [Edge-preserving speckle texture removal...](https://pubmed.ncbi.nlm.nih.gov/22698511/), oryginalna praca badawcza; wykorzystujemy wyłącznie ogólną informację o zależności interferencji od fazy, nie metodę obrazowania.
3. [OpenStax: Interferencja fal](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-1/pages/16-5-interferencja-fal), polskojęzyczny otwarty podręcznik; zasada superpozycji.
4. [Wave Superposition Introduction](https://www.youtube.com/watch?v=JUCLoczzwPo), Flipping Physics, angielskojęzyczny tytuł/opis, 17.09.2019; region niepotwierdzony.
5. [19. Waves](https://www.youtube.com/watch?v=BulqGSY_FlE), YaleCourses, USA, angielski, 22.09.2008; wykład R. Shankara o falach, interesuje nas część superpozycji.
6. [Wave Interference](https://phet.colorado.edu/en/simulations/wave-interference?locale=en), University of Colorado Boulder, USA, interaktywna symulacja HTML5, angielska wersja strony, data niepotwierdzona; odsyłacz do wizualizacji ogólnej fizyki.

Metadane i opisy sprawdzono 26.12.2026 w indeksie publicznym; nie potwierdzono odtwarzania filmów ani licencji poszczególnych materiałów. Nie skopiowano mediów, dźwięku ani grafiki; wizualizacje warsztatu są oryginalne.
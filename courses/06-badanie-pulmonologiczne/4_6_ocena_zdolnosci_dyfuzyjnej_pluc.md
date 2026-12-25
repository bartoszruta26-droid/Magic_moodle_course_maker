# 4.6. Ocena zdolności dyfuzyjnej płuc

**Status:** szkic szkoleniowy do niezależnego przeglądu klinicznego i próbnego importu. Przykłady nie zawierają danych pacjentów i nie służą do samodzielnego doboru badań ani leczenia.

## 4.6.1. Co opisuje wynik

Po ćwiczeniu uczestnik potrafi odróżnić DLCO, VA i KCO, wskazać brakującą informację o jakości oraz przekazać wynik bez dopisywania przyczyny. DLCO (nazywana też TLCO) opisuje transfer tlenku węgla w warunkach pomiaru. W metodzie pojedynczego oddechu objętość VA opisuje przestrzeń dostępną dla gazu znacznikowego w tej próbie. Nie jest zastępczym wynikiem całkowitej pojemności płuc, TLC. KCO odnosi transfer do VA, ale związek między objętością i wychwytem gazu nie jest prostym przelicznikiem. Jeśli VA jest mała, KCO w zakresie odniesienia nie skoryguje ani nie unieważni obniżonej DLCO [1–2]. Nie utożsamiaj DLCO z saturacją ani nie wnioskuj z niej samodzielnie o utlenowaniu.

| Pole | Co zachować przy przekazaniu | Czego nie dopisywać |
| --- | --- | --- |
| DLCO | Wartość, jednostkę, zakres odniesienia i ocenę jakości pracowni. | Rozpoznania choroby na podstawie samej liczby. |
| VA | Wartość z tego samego pomiaru i sposób jej uzyskania. | TLC wyliczonego z VA ani potwierdzenia restrykcji. |
| KCO | Odczyt razem z VA i DLCO. | Stwierdzenia, że prawidłowe KCO unieważnia obniżoną DLCO. |
| Hemoglobina i korekty | Informację, czy i na jakich danych oparto korektę. | Założenia, że brak wzmianki oznacza korektę lub jej brak. |

## 4.6.2. Jakość przed klasyfikacją

W raporcie znajdź ocenę przydatności i powtarzalności manewrów oraz uwagi o wdechu, szczelności i rejestracji próbki. Jeśli pracownia ogranicza interpretację, nie przepisuj wyniku bez jej komentarza. Wywiad i raport mogą zawierać informacje o paleniu, warunkach badania lub hemoglobinie. Oznacz źródło i datę tych danych; przy ich braku zapytaj, czego rzeczywiście użyto. Nie wyliczaj korekty z założonej hemoglobiny ani nie podawaj własnych instrukcji dotyczących zmiany leków lub tlenu [1–2].

```mermaid
flowchart TD
    A["Odczytaj metodę i ocenę jakości"] --> B{"Czy zakres interpretacji opisano?"}
    B -->|Nie| C["Zapisz brak i poproś o pełny raport"]
    B -->|Tak| D["Odczytaj DLCO razem z VA i KCO"]
    D --> E["Sprawdź odniesienie i informację o korektach"]
    E --> F["Oddziel wzorzec pomiarów od rozpoznania"]
```

**Tekstowy odpowiednik:** najpierw ustal, w jakim zakresie raport pozwala interpretować pomiar. Następnie odczytaj DLCO, VA i KCO wspólnie. Uzupełnij informację o odniesieniu i korektach, a na końcu opisz wzorzec bez samodzielnego rozpoznania.

### 4.6.2.1. Akceptowalność manewru i powtarzalność serii

[Standard ERS/ATS, tabela 3](https://publications.ersnet.org/highwire/markup/item_fulltext/536923) [1] rozdziela sprawdzenie pojedynczego manewru od porównania wyników w sesji. Według tabeli można raportować DLCO z jednego manewru spełniającego pełne kryteria akceptowalności, jeśli nie uzyskano drugiego takiego manewru. Liczba w raporcie pozostaje wynikiem z jednej próby, więc nie dowodzi powtarzalności między próbami. I odwrotnie: dwie podobne liczby nie wykazują, że obie próby były technicznie akceptowalne.

| Karta | Materiał fikcyjny | Co należy zachować w przekazaniu |
| --- | --- | --- |
| PQ1 | Podano DLCO z jednego w pełni akceptowalnego manewru. | Wynik i liczba prób. Nie potwierdzono powtarzalności między próbami. |
| PQ2 | Dwie wartości są zbliżone, lecz pracownia oznaczyła jedną próbę jako niespełniającą kryteriów technicznych. | Wartości są podobne, ale status jakości różny. Nie odrzucaj uwagi o jakości. |
| PQ3 | Podsumowanie mówi „dwa akceptowalne manewry”, lecz nie podaje ich zgodności ani komentarza o powtarzalności. | Akceptowalność potwierdzono dla dwóch prób. Sprawdź pełny opis przed wpisaniem powtarzalności. |
| PQ4 | Raport zawiera wynik opatrzony ograniczeniem jakości, a krótkie skierowanie przytacza samą liczbę. | Przekaż wynik łącznie z ograniczeniem. Nie traktuj go jak wyniku bez zastrzeżeń. |

**Ćwiczenie:** uzupełnij [kartę jakości manewrów (CSV)](materialy/4_6_karta_powtarzalnosci_dlco.csv). Dla PQ1 zapisz w dwóch zdaniach, co pracownia zaraportowała i czego nie ustalono. Dla PQ2 oddziel podobieństwo liczb od statusu technicznego każdej próby. To ćwiczenie z czytania raportu, nie instrukcja wykonywania manewrów ani decyzja o powtórzeniu badania.

### 4.6.2.2. Objętość wdechu w DLCO: próg podstawowy i warunkowy wyjątek

Ćwiczenie dotyczy **jednego warunku jakości** z tabeli 3 [standardu ERS/ATS pomiaru DLCO metodą pojedynczego oddechu](https://publications.ersnet.org/lookup/pmid/28049168) [1]. Odczytaj objętość wdechu VI w danym manewrze i największą pojemność życiową VC udokumentowaną w tej samej sesji. Podstawowy warunek to VI stanowiąca co najmniej 90% tej VC. Przy wartości od 85% do poniżej 90% sprawdź dodatkowo VA: porównaj ją z największą VA z **innych akceptowalnych manewrów**. Dopuszczalna bezwzględna różnica to większa z dwóch wartości: 0,20 l albo 5% porównawczej VA. Brak danych odniesienia nie daje podstaw do potwierdzenia wyjątku. VA i VC to różne wielkości; żadnej z nich nie zastępuj TLC.

| Karta | VI / największa VC tej sesji (l) | VA próbki / największa VA z innych akceptowalnych prób (l) | Odczyt warunku |
| --- | --- | --- | --- |
| VI1 | 3,60 / 4,00 (90%) | niepotrzebna do tego warunku / brak danych | Dokładnie 90% największej VC z tej samej sesji; warunek dotyczący VA nie jest w tej ścieżce potrzebny. |
| VI2 | 4,30 / 5,00 (86%) | 4,75 / 5,00 | Różnica VA to 0,25 l; większa tolerancja to 5% z 5,00 l, czyli 0,25 l. |
| VI3 | 3,44 / 4,00 (86%) | 3,56 / 3,80 | Różnica VA to 0,24 l; 5% z 3,80 l to 0,19 l, więc obowiązuje większa tolerancja 0,20 l. |
| VI4 | 3,44 / 4,00 (86%) | 3,70 / brak danych | Nie udokumentowano VA z innego akceptowalnego manewru; nie zastępuj go TLC ani wartością z poprzedniej wizyty. |

**Ćwiczenie:** [karta sprawdzania objętości wdechu (CSV)](materialy/4_6_karta_kryterium_objetosci_wdechu.csv). W VI2 i VI3 podano taki sam odsetek VI/VC, lecz decyzja co do tego warunku jest inna. Zapisz osobno względną objętość wdechu, różnicę VA oraz podstawę jej porównania. Na granicy nie należy mechanicznie zaokrąglać wyników z wydruku na korzyść akceptowalności; przy niepełnych danych potwierdź dokładny zapis w pracowni. W VI4 zapisz, której wartości brakuje, zamiast wpisywać, że kryterium na pewno nie zostało spełnione. Potwierdzenie tego warunku nie potwierdza pełnej akceptowalności manewru ani powtarzalności pomiaru (zob. § 4.6.2.1). To przykłady czytania raportu, nie instrukcja wykonania badania ani indywidualna decyzja kliniczna.

### 4.6.2.3. Różnica między próbami DLCO to nie procent i nie zmiana między wizytami

W [standardzie ERS/ATS, tabela 3](https://publications.ersnet.org/highwire/markup/item_fulltext/536923) [1] potwierdzenie powtarzalności wymaga co najmniej dwóch akceptowalnych manewrów z tej samej sesji. Ich DLCO mogą różnić się o najwyżej **2 mL·min⁻¹·mmHg⁻¹** albo **0,67 mmol·min⁻¹·kPa⁻¹**, zależnie od jednostki użytej w raporcie. To bezwzględna różnica dwóch wartości we wspólnej jednostce, nie procent wartości należnej. Po potwierdzeniu akceptowalności i powtarzalności standard zaleca raportowanie ich średniej; nie uśredniaj automatycznie wszystkich wierszy z wydruku.

| Karta | DLCO z dwóch zapisów | Jednostka | Stan pary | Odczyt |
| --- | --- | --- | --- | --- |
| RD1 | 18,0 oraz 20,0 | mL/min/mmHg | ta sama; dwa A | Różnica na granicy nie przekracza dozwolonego odstępu; średnia 19,0. |
| RD2 | 5,15 oraz 5,83 | mmol/min/kPa | ta sama; dwa A | 0,68 jest większe od 0,67; nie wpisuj powtarzalności i nie zaokrąglaj liczb. |
| RD3 | 6,02 oraz 6,20 | mmol/min/kPa | ta sama; jedno A, drugie nieakceptowalne | Mała różnica nie zamienia drugiego manewru w akceptowalny. |
| RD4 | 20,0 oraz 20,4 | mL/min/mmHg | dwie różne wizyty; po jednym A | Porównanie między wizytami nie służy temu kryterium. |

**Ćwiczenie:** [karta różnicy DLCO (CSV)](materialy/4_6_karta_roznicy_dlco.csv). W RD1 wpisz osobno różnicę i średnią, a w RD2 wyjaśnij, dlaczego samo zaokrąglenie wyniku nie może przesądzać o kryterium. W RD3 rozdziel podobieństwo liczb od statusu jakości, zob. § 4.6.2.1. W RD4 odnotuj, czego brakuje do oceny powtarzalności w każdej sesji, nie przesądzając, czy nastąpiła rzeczywista zmiana między wizytami. Przykłady uczą odczytu technicznego raportu, nie rozpoznania ani decyzji o ponownym badaniu.

### 4.6.2.4. Wynik do raportu i ostrzeżenie o jakości sesji to dwa pola

**Cel ćwiczenia:** po zakończonej technicznie sesji ustalić, którą liczbę można opisać na podstawie manewrów klasy A oraz czy wykazano powtarzalność. [Standard ERS/ATS, tabela 3 i część o kontroli jakości](https://publications.ersnet.org/content/erj/49/1/1600016.full.pdf#page=22) [1] rozróżnia pełnowartościową parę od sesji suboptymalnej. Jeżeli mimo powtórzeń udało się uzyskać tylko jeden manewr A, podaje się wynik tego manewru z uwagą o jakości. Jeżeli są co najmniej dwa A, ale nie są powtarzalne, podaje się średnią z akceptowalnych manewrów i zaznacza brak powtarzalności. W obu sytuacjach podanie wartości nie oznacza potwierdzenia jakości sesji.

| Karta | Wyniki z jednej sesji (mL/min/mmHg) | Wartość raportowana z manewrów A | Uwaga jakościowa |
| --- | --- | ---: | --- |
| WS1 | A 18,0; A 19,0 | 18,5 | Akceptowalna i powtarzalna para. |
| WS2 | A 18,0; A 22,0 | 20,0 | Wynik ze średniej dwóch A, ale para nie jest powtarzalna. |
| WS3 | A 18,0; B 19,0 | 18,0 | Jeden A; nie uśredniaj z B ani nie wpisuj powtarzalności na podstawie podobieństwa liczb. |
| WS4 | Na skróconym wydruku podano 18,5, bez klas prób | Nie da się zweryfikować podstawy wartości | Odszukaj pełny raport; nie przypisuj ani klasy A, ani powtarzalności. |

**Ćwiczenie:** [karta wyniku sesji DLCO (CSV)](materialy/4_6_karta_wyniku_sesji_dlco.csv). Zapisz osobno liczbę, liczbę akceptowalnych manewrów i uwagę dla osoby interpretującej. W WS2 i WS3 nie zastępuj uwagi oceną „wynik prawidłowy”. WS4 oznacza brak dokumentacji na wydruku, a nie dowód, że nie było żadnego manewru A. Ćwiczenie nie dotyczy wyboru wyniku w sesji z udokumentowanym brakiem wszystkich manewrów A; tę sytuację rozpatruje się odrębnie według całego standardu i procedury pracowni.

Przykłady są fikcyjne. Nie wskazują rozpoznania ani nie rozstrzygają, czy daną osobę należy zbadać ponownie.

### 4.6.2.5. Sesja bez manewru A: liczba orientacyjna albo brak wartości

**Cel ćwiczenia:** rozróżnić wynik o ograniczonej jakości, brak wartości do raportowania oraz brak dokumentacji na wydruku. [Standard ERS/ATS, tabela 3 i opis kontroli jakości](https://publications.ersnet.org/content/erj/49/1/1600016.full.pdf#page=22) rozpatruje tu sesję już zakończoną, w której nie uzyskano żadnego manewru A. Jeśli zapisano manewry B, C lub D, podaje się średnią z manewrów tych klas i wyraźnie zaznacza odstępstwa od kryteriów akceptowalności. Manewrów F nie włącza się do średniej. Jeśli uzyskano wyłącznie F, standard nie przewiduje podania wartości DLCO; nie zastępuje się jej zerem.

| Karta | Dane z jednej fikcyjnej sesji (mL/min/mmHg) | Wartość w raporcie technicznym | Co zachować w opisie |
| --- | --- | ---: | --- |
| BD1 | B 18,0; C 20,0; D 22,0 | 20,0 | Średnia z trzech manewrów B–D, brak A; trzeba opisać ograniczenia. |
| BD2 | B 18,0; F 24,0 | 18,0 | Uwzględniono B; F wyłączono. Nie potwierdzono sesji o pełnej jakości. |
| BD3 | F 18,0; F 19,0 | Nie podaje się | Dwie wartości w wydruku roboczym nie oznaczają dwóch wartości nadających się do raportu. |
| BD4 | Skrót zawiera liczbę, lecz pominięto klasy manewrów | Nie da się zweryfikować podstawy wyniku | Brak klas nie jest dowodem, że wszystkie manewry były F albo że któryś był A. |

**Ćwiczenie:** na [karcie sesji bez manewru A (CSV)](materialy/4_6_karta_dlco_bez_proby_a.csv) zapisz liczbę użytych manewrów, wynik i osobną uwagę o jakości. Porównaj BD3 z BD4: w pierwszym przypadku znamy udokumentowaną przyczynę braku raportowanej wartości, w drugim nie znamy podstawy liczby. Nie ustalaj klasy na podstawie samego wyniku ani bliskości wartości liczbowych. Ćwiczenie dotyczy odczytu dokumentacji, nie wykonywania badania ani podejmowania decyzji klinicznych.

### 4.6.2.6. Czas zatrzymania oddechu to jedno kryterium, nie ocena całej próby

**Cel:** sprawdzić, co zapis o czasie pozwala powiedzieć o jakości manewru. [Graham i wsp., ERS/ATS 2017, kryteria akceptowalności i tabela 3](https://publications.ersnet.org/content/erj/49/1/1600016.full.pdf#page=22) dla pełnej akceptowalności wymagają stabilnego obliczonego czasu 10 ± 2 s, bez oznak nieszczelności ani manewrów Valsalvy lub Müllera w tym okresie. To kryterium nie zastępuje wymagań dotyczących m.in. wdechu i pobrania próbki. Czas z obliczeń aparatu nie jest automatycznie równoważny odliczaniu przez osobę badaną.

| Karta | Fikcyjny zapis | Wniosek |
| --- | --- | --- |
| CZ1 | 8,0 s obliczone; zapis stabilny, bez opisanych zakłóceń | Dolna granica czasu mieści się w kryterium; pozostałych kryteriów nie oceniono. |
| CZ2 | 12,0 s obliczone; zapis stabilny, bez opisanych zakłóceń | Górna granica mieści się w kryterium; sama w sobie nie potwierdza klasy A. |
| CZ3 | 10,0 s obliczone; pracownia odnotowała nieszczelność | Liczba mieści się w zakresie, ale nie spełniono pełnego warunku stabilnego zatrzymania oddechu bez nieszczelności. |
| CZ4 | W notatce „około dziesięciu sekund”; brak czasu obliczonego i komentarza jakości | Nie potwierdzaj kryterium. Odczytaj pełny raport zamiast podstawiać wartość z notatki. |

W [karcie do ćwiczenia (CSV)](materialy/4_6_karta_czasu_wstrzymania_dlco.csv) zapisz odczyt i brakujące dane. Porównaj CZ2 z CZ3: mniejsza odległość od 10 s nie świadczy automatycznie o lepszej jakości. To fikcyjna analiza dokumentacji, nie instrukcja wykonywania testu ani samodzielna klasyfikacja kliniczna.

### 4.6.2.7. Okno pobrania próbki liczy się od początku wydechu

**Cel:** odróżnić czas trwania pobierania od czasu między początkiem wydechu a zakończeniem pobierania. W [tabeli 3 standardu ERS/ATS z 2017 r.](https://publications.ersnet.org/highwire/markup/item_fulltext/536923) jednym z kryteriów pełnej akceptowalności manewru DLCO jest zakończenie pobierania próbki w ciągu 4 sekund od rozpoczęcia wydechu. Nie jest to czas wstrzymania oddechu (§ 4.6.2.6), czas całego wydechu ani dowód powtarzalności między manewrami.

| Karta | Fikcyjny zapis aparatu | Wniosek dotyczący jednego kryterium |
| --- | --- | --- |
| OP1 | Początek wydechu 0,0 s; zakończenie pobierania 4,0 s. | Zapis mieści się na granicy tego kryterium; nie określa samodzielnie klasy manewru. |
| OP2 | Początek wydechu 0,0 s; zakończenie pobierania 4,2 s. | Zapis przekracza granicę pełnej akceptowalności dla tego kryterium. Nie przypisuj na tej podstawie całej klasy. |
| OP3 | Początek wydechu 0,0 s; pobieranie od 3,1 do 4,1 s. | Samo pobieranie trwa 1,0 s, ale kończy się 4,1 s po starcie wydechu. To drugi z tych czasów odpowiada kryterium. |
| OP4 | Pobranie opisano jako trwające 2,0 s; brak czasu początku wydechu względem zakończenia pobrania. | Nie można potwierdzić kryterium. Zapisz brak punktu odniesienia zamiast utożsamiać oba czasy. |

**Debriefing:** porównaj OP1 i OP3. Gdy raport podaje dwa znaczniki czasu, najpierw ustal, który oznacza początek wydechu. Gdy go brak, pozostaw ocenę niepotwierdzoną. [Karta okna pobrania próbki (CSV)](materialy/4_6_karta_okna_pobrania_probki_dlco.csv) uczy odczytu dokumentacji; nie zastępuje instrukcji urządzenia, oceny pracowni ani interpretacji wyniku konkretnej osoby.

### 4.6.2.8. Odstęp między manewrami i udokumentowane usunięcie gazu

**Cel:** rozróżnić zapis upływu czasu od zapisu kontroli pozostałości gazu znacznikowego. [Standard ERS/ATS z 2017 r.](https://publications.ersnet.org/content/erj/49/1/1600016.full) przywołuje wcześniejszy odstęp co najmniej 4 minut i opisuje, że szybki analizator gazów (RGA) może dostarczyć informacji o zakończeniu usuwania gazu z poprzedniej próby. U niektórych badanych zakończenie może zostać stwierdzone przed upływem 4 minut; nie wynika to z samej nazwy aparatu. Nie myl tego odstępu z oknem pobrania próbki liczonym w sekundach (§ 4.6.2.7).

| Karta | Fikcyjna dokumentacja | Odczyt zapisu |
| --- | --- | --- |
| OM1 | W dokumentacji podano odstęp 4 min, bez opisu aparatury i bez obserwacji gazu znacznikowego. | Zapis potwierdza odstęp, nie potwierdza bezpośrednio całkowitego usunięcia gazu. |
| OM2 | Odstęp krótszy niż 4 min; dokumentacja opisuje szybki analizator i udokumentowaną ocenę usunięcia gazu. | Zachowaj oba dowody. Sam krótszy odstęp nie pozwala uznać manewru za nieakceptowalny. |
| OM3 | Odstęp krótszy niż 4 min; wpisano jedynie nazwę szybkiego analizatora. | Nazwa aparatu nie jest obserwacją. Nie zastępuj brakującej dokumentacji założeniem o zakończeniu usuwania gazu. |
| OM4 | Raport wskazuje pozostałość gazu z poprzedniego manewru; jest też informacja o zbliżonych wynikach DLCO. | Bliskość dwóch liczb nie usuwa zastrzeżenia do warunków pomiaru. Przekaż obie informacje oddzielnie. |

**Debriefing:** porównaj OM2 z OM3. Zegar pokazuje w obu, że odstęp był krótszy niż 4 min; tylko w jednym zapisie podano, na czym oparto dodatkową ocenę. Na [karcie odstępu między manewrami (CSV)](materialy/4_6_karta_odstepu_miedzy_manewrami_dlco.csv) zaznacz, które dane są obserwacją, a których nie ma. Ćwiczenie nie instruuje, kiedy wykonywać kolejny manewr, i nie zastępuje instrukcji urządzenia oraz oceny pracowni.

### 4.6.2.9. Czas wdechu i objętość wdechu to różne kryteria

**Cel:** oddzielić tempo wdechu od relacji VI do VC z § 4.6.2.2. [Standard ERS/ATS, tabela 3](https://publications.ersnet.org/content/erj/49/1/1600016.full.pdf#page=22) dla pełnej akceptowalności opisuje osiągnięcie 85% objętości gazu testowego w czasie krótszym niż 4 s. To 85% końcowej objętości wdechu tego manewru, nie 85% pojemności życiowej. Spełnienie warunku czasu nie rozstrzyga o całym manewrze.

| Karta | Fikcyjna dokumentacja | Odczyt zapisu |
| --- | --- | --- |
| TW1 | VI = 4,0 l, a 3,4 l osiągnięto po 3,6 s. | 3,4 l to 85% VI. Dane wspierają spełnienie warunku czasu; nie rozstrzygają o innych kryteriach. |
| TW2 | VI = 4,0 l; zapis źródłowy wskazuje osiągnięcie 3,4 l po 4,2 s. | Dane nie spełniają warunku krótszego niż 4 s. Nie zastępuj pomiaru czasu samą objętością. |
| TW3 | Raport podaje VI/VC = 96%, ale nie zawiera przebiegu ani czasu osiągnięcia 85% VI. | Stosunek VI do VC nie jest dowodem spełnienia kryterium czasu. |
| TW4 | Pozycja 85% VI ma tylko zaokrąglony czas 4,0 s. | Nie rozstrzygaj granicznej wartości z zaokrąglonego wyniku. Oznacz ograniczenie dokładności i odszukaj dostępny zapis źródłowy. |

**Ćwiczenie:** w [karcie roboczej (CSV)](materialy/4_6_karta_czasu_wdechu_dlco.csv) zapisz udokumentowaną obserwację, ograniczenie i wniosek. Te fikcyjne przypadki służą ocenie dokumentacji, nie uczą samodzielnego badania ani podejmowania decyzji klinicznych.

### 4.6.2.10. Kontrola aparatu a jakość manewru DLCO

**Cel:** rozdzielić trzy rodzaje dowodów: kontrolę urządzenia, akceptowalność manewru i powtarzalność serii. [Standard techniczny ERS/ATS z 2017 r.](https://publications.ersnet.org/lookup/doi/10.1183/13993003.00016-2016) opisuje w tabeli 2 kontrolę i kalibrację wyposażenia, a w tabeli 3 kryteria dotyczące wykonania i zgodności prób. Są to osobne kontrole. Dwie zgodne liczby mogą być obciążone tym samym błędem systematycznym; pozytywna kontrola aparatu nie przesądza, czy pojedynczy manewr spełnił kryteria. Brak dziennika w udostępnionym raporcie nie jest dowodem, że kontrolę pominięto.

| Karta | Fikcyjna dokumentacja | Odczyt |
| --- | --- | --- |
| KAD1 | Dziennik urządzenia potwierdza kontrolę; w raporcie próby opisano nieszczelność podczas wstrzymania oddechu. | Zachowaj oddzielnie pozytywną kontrolę urządzenia i ograniczenie manewru. Jedno nie unieważnia drugiego. |
| KAD2 | Dwie wartości z sesji są bardzo zbliżone. Pracownia odnotowała nierozstrzygnięte odchylenie w kontroli urządzenia. | Zbliżone wyniki nie wykluczają wspólnego błędu pomiaru. Zaznacz nierozstrzygniętą kontrolę i nie uznawaj sesji za zweryfikowaną. |
| KAD3 | Skrócony wydruk nie zawiera dziennika kontroli; podaje wyłącznie ocenę manewrów. | W udostępnionym materiale status kontroli aparatu jest niepotwierdzony. Nie pisz, że kontroli nie wykonano. |
| KAD4 | Dziennik zawiera dodatni wynik kontroli, ale dotyczy innego urządzenia niż wskazane na raporcie. | Nie przenoś wyniku między urządzeniami. Sprawdź identyfikator aparatu, datę kontroli i powiązanie z sesją. |

**Ćwiczenie:** uzupełnij [kartę kontroli aparatu (CSV)](materialy/4_6_karta_kontroli_aparatu_dlco.csv). Wpisz oddzielnie podstawę oceny urządzenia, informacje o wykonaniu manewru i dane o zgodności prób. W KAD2 wskaż, co pozostaje do wyjaśnienia przez pracownię. Ćwiczenie nie jest instrukcją kalibracji, ponownego badania ani podejmowania decyzji klinicznych.


<a id="dlco-kontrola-biologiczna-dwa-progi"></a>

### 4.6.2.11. Kontrola biologiczna DLCO: dwa sposoby wyrażenia odchylenia

**Cel:** rozpoznać, czy wpis z dziennika dotyczy kontroli pracowni, a nie zmiany wyniku osoby badanej. [Standard ERS/ATS, część „Calibration and quality control”](https://doi.org/10.1183/13993003.00016-2016) opisuje w kontroli biologicznej porównanie wyniku osoby kontrolnej ze średnią wcześniejszych jej pomiarów. W jednostce mL·min⁻¹·mmHg⁻¹, przy odchyleniu większym niż 12% **lub** większym niż 3 jednostki standard wskazuje na konieczność powtórzenia tej kontroli przez pracownię. Nie potrzeba przekroczenia obu progów. Nie są to kryteria powtarzalności manewrów badania osoby ani próg klinicznej zmiany między wizytami. Ta część dotyczy wyłącznie lektury fikcyjnego dziennika, nie wykonywania kontroli.

| Karta | Średnia odniesienia | Wpis z kontroli | Odczyt |
| --- | ---: | ---: | --- |
| KBL1 | 20,0 | 22,5 | Odchylenie 2,5 jednostki i 12,5%; przekroczono warunek procentowy, mimo że różnica bezwzględna nie przekracza 3. |
| KBL2 | 40,0 | 43,2 | Odchylenie 3,2 jednostki i 8%; przekroczono warunek bezwzględny, mimo że odsetek jest poniżej 12%. |
| KBL3 | 25,0 | 28,0 | W danych ćwiczeniowych podane liczby są dokładne: 3,0 jednostki i 12,0%. Sama równość nie jest przekroczeniem; to nie potwierdza wszystkich pozostałych kontroli. |
| KBL4 | Nie podano | 24,0 | Nie ustalaj odchylenia ani statusu z samej wartości bieżącej. Potwierdź średnią, jednostkę i identyfikację wpisu z pracownią. |

**Ćwiczenie:** uzupełnij [kartę kontroli biologicznej DLCO (CSV)](materialy/4_6_karta_kontroli_biologicznej_dlco.csv). Najpierw porównaj wartości w tej samej jednostce; odchylenie procentowe odnieś do średniej z dziennika, nie do bieżącego wpisu. Przy odczycie rzeczywistego wydruku liczby mogą być zaokrąglone: nie przesądzaj progu, gdy zapis źródłowy nie pozwala ustalić przekroczenia. Nie zmieniaj wyniku pacjenta na podstawie tych liczb.

<a id="dlco-zaklocenie-cisnienia"></a>

### 4.6.2.12. Zmiana ciśnienia podczas wstrzymania oddechu: uwaga o jakości, nie korekta wyniku

**Cel:** rozpoznać, kiedy różnica między liczbami może wynikać z przebiegu manewru. Graham BL i wsp. *2017 ERS/ATS standards for single-breath carbon monoxide uptake in the lung*. Eur Respir J. 2017;49(1):1600016. [Część o wstrzymaniu oddechu i rycina 3](https://publications.ersnet.org/content/erj/49/1/1600016). W standardzie wysiłek typu Valsalvy może obniżyć zmierzoną DLCO, a wysiłek typu Müllera ją podwyższyć, m.in. przez odmienny wpływ na objętość krwi w klatce piersiowej. To możliwe kierunki wpływu, nie reguła pozwalająca odgadnąć przyczynę na podstawie samej liczby ani przeliczyć zakłóconego wyniku. [Tabela 3](https://publications.ersnet.org/highwire/markup/item_fulltext/536923) wymaga braku oznak obu manewrów przy pełnej akceptowalności.

| Karta | Fikcyjna dokumentacja | Odczyt |
| --- | --- | --- |
| ZCD1 | Czas 10,1 s. Pracownia odnotowała wysiłek typu Valsalvy; DLCO w tej próbie niższa od pozostałych. | Niższy wynik jest zgodny z możliwym kierunkiem zakłócenia. Nie przypisuj mu przyczyny na pewno i nie traktuj prawidłowego czasu jako zniesienia uwagi o jakości. |
| ZCD2 | Czas 9,8 s. Odnotowano wysiłek typu Müllera; DLCO w tej próbie wyższa. | Wyższa liczba może być skutkiem zakłócenia. Nie wybieraj jej dlatego, że jest najwyższa. |
| ZCD3 | Dwie wartości są zbliżone, lecz przy obu próbach pracownia wskazała oznaki tego samego zakłócenia. | Zgodne liczby nie zastępują akceptowalności. Zachowaj obie uwagi o jakości zamiast traktować bliskość liczb jako dowód prawidłowej sesji. |
| ZCD4 | Wartość odbiega od innych. W dostępnym fragmencie raportu nie ma opisu wstrzymania oddechu ani wykresu. | Nie rozpoznawaj rodzaju zakłócenia z kierunku odchylenia. Potwierdź ocenę jakości w pełnej dokumentacji pracowni. |

**Ćwiczenie:** uzupełnij [kartę zakłóceń przy wstrzymaniu oddechu (CSV)](materialy/4_6_karta_zaklocenia_cisnienia_dlco.csv). Wskaż, co zapisano o próbie, co pozostaje hipotezą i czego nie ustalisz bez oceny pracowni. Omawiaj fikcyjne zapisy; nie odtwarzaj manewrów ani nie obliczaj poprawek.

<a id="dlco-rga-probka-wirtualna"></a>

### 4.6.2.13. Wirtualna próbka RGA: sprawdź początek i koniec okna

**Cel:** rozdziel warunek początku okna próbki od warunku jego zakończenia. Szybki analizator gazów (RGA) pozwala wyznaczyć wirtualną próbkę na podstawie przebiegu przepływu i stężeń. [Graham i wsp., ERS/ATS 2017, tabela 3](https://publications.ersnet.org/content/erj/49/1/1600016.full.pdf#page=22) rozdziela zakończenie pobierania w ciągu 4 sekund od początku wydechu i rozpoczęcie wirtualnego okna RGA po wypłukaniu przestrzeni martwej. Drugi warunek odnosi się do początkowej fazy **tego** wydechu, nie do usuwania gazu pozostałego po poprzednim manewrze (§4.6.2.8). Liczby poniżej są fikcyjne; nie są proponowanymi nastawami pracy aparatu.

| Karta | Koniec wypłukania | Okno wirtualne od początku wydechu | Wniosek |
| --- | ---: | --- | --- |
| WPR1 | 1,1 s | 0,9–3,4 s | Koniec mieści się w 4 s, ale okno zaczyna się przed końcem wypłukania. |
| WPR2 | 0,8 s | 1,0–3,8 s | Oba warunki dotyczące okna są opisane jako spełnione; nie przesądza to o pełnej akceptowalności próby. |
| WPR3 | Nie podano | 1,0–3,8 s | O końcu okna można wnioskować, o początku względem wypłukania nie. Potrzeba wykresu lub zapisu pracowni. |
| WPR4 | 0,8 s | 1,0–4,2 s | Początek okna jest po wypłukaniu, lecz koniec przekracza 4 s od początku wydechu. |

**Ćwiczenie:** uzupełnij [kartę wirtualnej próbki RGA (CSV)](materialy/4_6_karta_probki_wirtualnej_rga.csv). Zapisz osobno ocenę początku i końca. Nie zmieniaj danych źródłowych ani nie przesuwaj okna samodzielnie.

<a id="dlco-czas-jonesa-i-meadea"></a>

### 4.6.2.14. Czas Jonesa i Meade’a a czas samej pauzy

**Cel:** rozpoznaj, co w raporcie oznacza obliczony czas wstrzymania oddechu. [Graham i wsp., ERS/ATS 2017, rycina 7 i część o czasie wstrzymania oddechu](https://publications.ersnet.org/content/erj/49/1/1600016.full.pdf#page=15) opisują metodę Jonesa i Meade’a: od chwili odpowiadającej 30% czasu wdechu do środka okresu pobierania próbki wydechowej. Czas obejmuje więc część wdechu i część wydechu; nie jest to po prostu odstęp od zakończenia wdechu do rozpoczęcia wydechu.

Jeżeli znaczniki odczytano na tej samej osi czasu, której zero oznacza początek wdechu, od średniej z czasu początku i końca pobierania odejmij 0,30 × czas wdechu. W CTJ1 środek okna to (10,1 + 11,1)/2 = 10,6 s, a początek obliczanego przedziału to 0,6 s. Daje to 10,0 s. Zakres 8–12 s jest tylko warunkiem liczbowym; stabilność, nieszczelność i pozostałe kryteria ocenia się osobno (zob. §4.6.2.6). W ćwiczeniu nie koryguj raportu aparatu ani nie zmieniaj okna próbki.

| Karta | Czas wdechu (s) | Początek okna (s) | Koniec okna (s) | Obliczony czas (s) | Wniosek |
| --- | ---: | ---: | ---: | ---: | --- |
| CTJ1 | 2,0 | 10,1 | 11,1 | 10,0 | Spełnia wyłącznie warunek liczbowy. Sama pauza i obliczony czas nie są tą samą liczbą. |
| CTJ2 | 2,0 | 12,1 | 13,1 | 12,0 | Wartość leży na górnej granicy warunku liczbowego 8–12 s. O pozostałych kryteriach nic nie wiadomo. |
| CTJ3 | 2,0 | 12,5 | 13,5 | 12,4 | Wartość przekracza 12 s. Nie zastępuj jej krótszą chwilą bez przepływu ani nie przypisuj klasy całemu manewrowi na podstawie tej karty. |
| CTJ4 | 2,0 | nie podano | 11,1 | nieustalony | Podano koniec okna, ale nie jego początek; środka nie da się ustalić z tych danych. |

**Ćwiczenie:** [karta CTJ (CSV)](materialy/4_6_karta_czasu_jonesa_i_meadea.csv). Wskaż, której wartości brakuje w CTJ4 i dlaczego czas do końca okna nie jest szukanym czasem. Liczby są fikcyjne. Międzynarodowy standard techniczny nie wyznacza samodzielnych uprawnień klinicznych ani ustawień aparatu w pracowni. Źródło sprawdzono 9 XII 2026.

<a id="dlco-parametry-z-tego-samego-zestawu"></a>

### 4.6.2.15. Średnie parametrów DLCO muszą odnosić się do właściwego zestawu manewrów

Tabela 4 standardu ERS/ATS [1] opisuje raportowanie średnich z akceptowalnych i powtarzalnych manewrów. Odnosi to m.in. do DLCO, VA i KCO, a także do czasu zatrzymania oddechu i objętości wdechu. Poniższe ćwiczenie zaczyna się po dokonanej przez pracownię kwalifikacji prób; same liczby nie służą do potwierdzenia ich jakości. Odróżnij średnią KCO poszczególnych manewrów od ilorazu dwóch średnich. Równość DLCO = KCO × VA dotyczy powiązanych wartości, nie narzuca równości między średnią ilorazów a ilorazem średnich.

| Karta | Fikcyjna sytuacja | Klucz |
| --- | --- | --- |
| ZMD1 | Zaakceptowana, powtarzalna para ma DLCO 18 i 19 mL/min/mmHg oraz VA 4,0 i 5,0 L. | Podaj średnią DLCO 18,5 i średnią VA 4,5 L z tej pary; nie dołączaj VA z innego manewru. |
| ZMD2 | W parze z ZMD1 KCO w poszczególnych manewrach wynosi 4,50 i 3,80 mL/min/mmHg/L. | Średnia KCO to 4,15. Iloraz średniej DLCO i średniej VA wynosi około 4,11 i nie zastępuje średniej z raportowanych KCO. |
| ZMD3 | Obok zaakceptowanej pary zapisano dodatkową, nieakceptowalną próbę o większym VA. | Nie podstawiaj największej objętości z dodatkowej próby do raportu z pary. Zostaw zaznaczoną kwalifikację tej próby. |
| ZMD4 | Skrócony wydruk podaje DLCO, VA i KCO, ale nie dokumentuje, które manewry je zasiliły. | Zaznacz, że doboru nie można zweryfikować. Nie przypisuj wynikom wspólnej podstawy tylko dlatego, że występują w jednym wierszu. |

**Ćwiczenie:** [karty ZMD (CSV)](materialy/4_6_karta_zestawu_manewrow_dlco.csv). Sprawdź najpierw, czy wiadomo, które manewry włączono. Zapisz wyniki przykładu wraz z jednostkami i nie zmieniaj danych źródłowych. Gdy para nie jest akceptowalna i powtarzalna, przejdź do §4.6.2.4–5 zamiast stosować ten przykład jako receptę. Wartości fikcyjne, bez rozpoznań lub decyzji o powtórzeniu badania.

1. Graham BL, Brusasco V, Burgos F, Cooper BG, Jensen R, Kendrick A, et al. 2017 ERS/ATS standards for single-breath carbon monoxide uptake in the lung. Eur Respir J. 2017;49(1):1600016. [Tabela 4](https://publications.ersnet.org/content/erj%3A%3A%3A49%3A%3A%3A1%3A%3A%3A1600016.full.pdf#page=26). Odczyt 10 XII 2026.

<a id="dlco-pola-raportu-a-rodzaj-aparatu"></a>

### 4.6.2.16. Które pola raportu DLCO zależą od rodzaju aparatu?

Tabela 4 standardu ERS/ATS rozróżnia pola wymagane, zależne od techniki oraz zalecane i opcjonalne. **RGA** to system z analizatorem gazów o szybkiej odpowiedzi. W tym systemie tabela wymaga raportowania anatomicznej przestrzeni martwej określanej metodą Fowlera i całkowitej pojemności płuc wyznaczonej na podstawie pojedynczego oddechu (TLCsb). Nie zastępuj ich objętością pęcherzykową VA ani wynikiem z osobnego badania objętości płuc. Brak danych o aparacie pozostaw jako brak, nie jako domyślną metodę.

W tej samej tabeli dla VA wymagana jest wartość w warunkach BTPS i dolna granica normy lub z-score (dopuszczalne obie pozycje); procent należnej VA jest opcjonalny. Klasa jakości jest zalecana, ale uwagi operatora z liczbą manewrów i liczbą manewrów akceptowalnych są wymagane. W ocenie oddziel brak wymaganego pola raportu od nieakceptowalnego manewru. Nie stosuj karty jako samodzielnego certyfikatu jakości.

| Karta | Fikcyjny zapis | Ocena kompletności |
| --- | --- | --- |
| PRD1 | Potwierdzono aparat RGA; wpisano VA, ale nie wpisano anatomicznej przestrzeni martwej Fowlera ani TLCsb. | Zaznacz brak obu pozycji wymaganych dla RGA w tabeli 4. VA nie zastępuje żadnej z nich. |
| PRD2 | Dokumentacja jednoznacznie wskazuje system niebędący RGA; tych dwóch pozycji nie ma w raporcie. | Nie oznaczaj takiego braku jako naruszenia tego warunku tabeli 4. Pozostałe wymagane pola oceń oddzielnie. |
| PRD3 | Brak informacji o rodzaju analizatora; pola Fowlera i TLCsb są puste. | Nie zakładaj ani awarii, ani spełnienia warunku. Ustal typ systemu przed oceną tych dwóch pozycji. |
| PRD4 | Podano klasę jakości, ale nie podano liczby wykonanych i akceptowalnych manewrów. | Zalecana klasa jakości nie zastępuje wymaganej informacji w uwagach operatora. |
| PRD5 | Wpisano VA w litrach i z-score VA, ale nie wpisano procentu wartości należnej VA. | Sam brak VA w procentach nie jest brakiem wymaganego przez tabelę 4 pola; procent jest opcjonalny. |
| PRD6 | Podano VA w litrach i procent wartości należnej, ale nie ma ani dolnej granicy normy, ani z-score VA. | Pole opcjonalne nie zastępuje wymaganej dolnej granicy normy lub z-score. Nie orzekaj z tych danych o kompletności całego badania. |

**Ćwiczenie:** [karty PRD (CSV)](materialy/4_6_karta_pol_raportu_dlco.csv). Dane są fikcyjne. Karta służy ćwiczeniu kompletności opisu, nie rozpoznawaniu chorób ani interpretacji indywidualnych wyników.

1. Graham BL, Brusasco V, Burgos F, Cooper BG, Jensen R, Kendrick A, et al. 2017 ERS/ATS standards for single-breath carbon monoxide uptake in the lung. Eur Respir J. 2017;49(1):1600016. [Tabela 4](https://publications.ersnet.org/content/erj%3A%3A%3A49%3A%3A%3A1%3A%3A%3A1600016.full.pdf#page=26). Odczyt: 10 XII 2026.

## 4.6.3. Jak przekazać wynik obniżony lub podwyższony

Określenia „obniżony” i „podwyższony” mają odnosić się do właściwego zakresu odniesienia raportu, nie do porównania samych liczb. Przykładowo niższa DLCO może współwystępować z różnymi wzorcami VA i KCO oraz wynikać z różnych mechanizmów. Jeśli wynik jest podwyższony, również sprawdź jego jakość oraz podstawę porównania, w tym udokumentowane korekty. Wyniku opisywanego jako wyższy od poprzedniego nie utożsamiaj z wynikiem ponad górną granicą odniesienia. Standard ERS/ATS [2] proponuje analizę wzorca, nie ustalenie rozpoznania z jednego parametru.

| Karta | Materiał fikcyjny | Uzasadniony zapis |
| --- | --- | --- |
| DY1 | Raport opisuje niskie DLCO i VA oraz KCO w zakresie odniesienia. | Zachowaj wszystkie trzy informacje. Nie zgłaszaj „prawidłowej dyfuzji” na podstawie KCO. |
| DY2 | Wydruk pokazuje niską VA, lecz nie zawiera niezależnego pomiaru TLC. | Opisz, którą objętość zmierzono. Na tej podstawie nie potwierdzaj restrykcji. |
| DY3 | Dostępne są dwie wydrukowane wartości, ale tylko jedna ma udokumentowaną korektę hemoglobiny. | Zapisz brak informacji o porównywalności; nie ogłaszaj zmiany funkcji na podstawie samej różnicy. |
| DY4 | Streszczenie mówi „wyższe niż ostatnio”; brak wartości odniesienia i uwag jakościowych. | Przekaż sformułowanie jako relację. Nie zamieniaj go na „powyżej górnej granicy”. |

**Ćwiczenie:** na [karcie odczytu raportu (CSV)](materialy/4_6_karta_raportu_dlco.csv) zapisz: „co zmierzono / czego nie wiadomo / jakie pole raportu odczytam”. W DY3 zadaj pytanie o podstawę korekty, nie o diagnozę. [Sprawdź sześć pytań GIFT](question-bank/4_6.gift).

### 4.6.3.1. Wynik zmierzony, jednostka i punkt odniesienia

Nie przenoś do przekazania samej liczby. [Tabela 4 standardu ERS/ATS](https://publications.ersnet.org/content/erj%3A%3A%3A49%3A%3A%3A1%3A%3A%3A1600016.full.pdf#page=26) [1] odróżnia m.in. niekorygowaną wartość DLCO, wynik skorygowany o ciśnienie barometryczne, wartość należną, procent wartości należnej oraz dolną granicę normy lub z-score. **Wartość zmierzona** ma jednostkę fizyczną, **procent wartości należnej** odnosi pomiar do wartości należnej, a **z-score** wyraża położenie względem rozkładu odniesienia na innej skali. Kolumny nie są zamienne. Gdy porównujesz wydruki, odczytaj jednostkę, rodzaj wartości i podstawę odniesienia z pełnego raportu. Jeśli ich nie potwierdzono, nazwij brak, zamiast wpisywać własną interpretację.

| Karta | Materiał fikcyjny | Zapis bez nadinterpretacji |
| --- | --- | --- |
| JR1 | Jeden wydruk ma jednostkę mmol/(min·kPa), drugi mL/(min·mmHg). | Zapisz obie wartości z jednostkami. Nie odejmuj liczb bez wcześniejszego uzgodnienia jednostek oraz tego, czy opisują to samo. |
| JR2 | W skrócie przekazania jest „72”, bez nazwy pola. Pełny raport ma osobną kolumnę z procentem wartości należnej. | Nie przypisuj liczbie jednostki ani wyniku z-score. Odszukaj właściwy wiersz i kolumnę. |
| JR3 | W nowszym raporcie procent wartości należnej wzrósł, ale pracownia zmieniła równanie odniesienia. | Opisz zmianę w raportach i zmianę odniesienia. Nie utożsamiaj jej ze zmianą zmierzonej funkcji. |
| JR4 | Jeden raport pokazuje wartość nieskorygowaną, drugi podaje „po korekcie” bez wskazania jej rodzaju. | Zachowaj oba oznaczenia; poproś o dokumentację drugiej korekty. Nie zakładaj, że dotyczyła hemoglobiny. |

**Ćwiczenie:** uzupełnij [kartę jednostek i odniesienia DLCO (CSV)](materialy/4_6_karta_jednostek_i_odniesienia_dlco.csv). Rozpoznaj pole liczbowe w każdej scenie i wskaż, co trzeba uzgodnić przed porównaniem. Ćwiczenie nie ustala rozpoznania ani progu zmiany istotnej klinicznie.

### 4.6.3.2. Dwie objętości z dwóch badań to nie dwa zapisy tego samego wyniku

**Cel ćwiczenia:** powiązać objętość pęcherzykową VA z odpowiednim zapisem DLCO, a całkowitą pojemność płuc TLC z badaniem objętości płuc. W teście pojedynczego oddechu VA dotyczy przestrzeni osiągniętej przez gaz znacznikowy w danym manewrze. Jeśli rozprowadzenie gazu jest niejednorodne, zarejestrowany transfer opisuje przede wszystkim te obszary, do których dotarł gaz. Dlatego nie wolno wstawiać pletyzmograficznej TLC w miejsce VA, by przeliczyć lub „poprawić” wynik DLCO [1–2]. Porównanie VA i TLC może pomóc zespołowi dostrzec rozbieżność pomiarów, ale samo nie rozstrzyga jej przyczyny. Przed zestawieniem sprawdź czas, metodę i jakość obu badań.

| Karta | Fikcyjna sytuacja w dokumentacji | Odpowiedź do warsztatu |
| --- | --- | --- |
| VT1 | Raport pojedynczego oddechu podaje VA 3,1 L. Odrębny raport pletyzmograficzny z tego samego dnia podaje TLC 5,0 L. Oba badania zaakceptowano. | Zachowaj obie wartości z ich metodami. Odnotuj rozbieżność i jej kontekst; nie zastępuj VA wynikiem 5,0 L i nie wnioskuj z różnicy o konkretnej chorobie. |
| VT2 | VA jest z tego tygodnia, TLC ze starszego badania. Między pomiarami odnotowano zmianę stanu. | Pokazuj daty obok każdej liczby. Nie przedstawiaj zestawienia tak, jakby wyniki pochodziły z jednej sesji w tym samym stanie. |
| VT3 | Wiersz „objętość: 4,0 L” nie ma nazwy parametru ani metody. | Zapisz brak identyfikacji i poszukaj źródłowego raportu. Jednostka L nie wystarcza do rozpoznania VA lub TLC. |
| VT4 | Raport pletyzmografii jest dostępny. W raporcie DLCO pracownia oznaczyła manewr jako ograniczonej jakości. | Zachowaj zastrzeżenie przy DLCO. Prawidłowo raportowana TLC nie poprawia jakości manewru pojedynczego oddechu. |

**Ćwiczenie:** [karta VA i TLC](materialy/4_6_karta_odrebnych_objetosci_va_tlc.csv). Dla każdego przypadku zapisz metodę i datę obu odczytów, jakość oraz wniosek, którego nie można wyciągnąć. Wartości są tylko przykładami do lektury raportu, nie progami klinicznymi. Podstawa: rozdział o objętości pęcherzykowej w standardzie pomiaru ERS/ATS [1] i standard interpretacji [2]. Nie jest to instrukcja samodzielnego wykonywania ani reinterpretowania badań.

### 4.6.3.3. Czy dostosowano pomiar, czy wartość odniesienia?

**Cel:** na wydruku wskazać wartość zmierzoną, należną oraz wynik odniesiony do wartości należnej. W standardzie ERS/ATS [1] uwzględnienie hemoglobiny dotyczy **wartości należnej**, a dostosowanie do ciśnienia barometrycznego dotyczy **wartości zmierzonej**. Dlatego dwa wydruki z dwiema liczbami opisanymi ogólnie jako „po korekcie” niekoniecznie pokazują ten sam rodzaj danych. Sprawdź nagłówki, przypisy i objaśnienie pracowni. Nie odtwarzaj korekty ani nie podmieniaj danych laboratoryjnych.

| Karta | Fikcyjna informacja na wydruku | Co przekazać |
| --- | --- | --- |
| KO1 | Dwa zestawienia dotyczą jednego manewru. W drugim uwzględniono Hb przy wartości należnej; wartość zmierzona nie zmieniła się. | Zmieniło się odniesienie, nie pomiar. Nie opisuj różnicy procentów jako zmiany funkcji między badaniami. |
| KO2 | Wydruk pokazuje pomiar nieskorygowany i pomiar dostosowany do ciśnienia barometrycznego. | Zachowaj osobne etykiety; nie nazwij tej różnicy korektą Hb. |
| KO3 | Raport podaje datę DLCO i zapis „Hb uwzględniono”, ale nie podaje daty wyniku Hb. | Odnotuj, co podano, i czego brakuje. Nie przypisuj Hb daty badania DLCO. |
| KO4 | W skróconej notatce jest „DLCO po korekcie”, bez wskazania, która wartość została dostosowana. | Nie zamieniaj skrótu na stwierdzenie o hemoglobinie ani o ciśnieniu. Wróć do pełnego raportu. |

**Ćwiczenie:** w [karcie odczytu korekt DLCO (CSV)](materialy/4_6_karta_odczytu_korekt_dlco.csv) wpisz osobno rodzaj korekty, pole wydruku, którego dotyczy, i brakującą informację. Według [standardu ERS/ATS, część o korektach i tabela 4](https://publications.ersnet.org/highwire_display/entity_view/node/536912/full) sposób dostosowania powinien być udokumentowany. To ćwiczenie z lektury raportów, nie przeliczania pomiaru ani klasyfikowania pacjenta na podstawie fikcyjnych danych.

### 4.6.3.4. Ten sam KCO nie oznacza tej samej DLCO

**Cel:** rozróżnić iloraz od całkowitego wyniku pomiaru. KCO przedstawia stosunek DLCO do VA, ale VA i KCO nie są niezależnymi miarami. [Standard interpretacyjny ERS/ATS z 2022 r., rozdział o transferze gazu i rycina 11](https://publications.ersnet.org/lookup/pmid/34949706) wskazuje, że KCO w zakresie odniesienia przy małej VA nie stanowi korekty ani samodzielnego potwierdzenia prawidłowej DLCO. W przykładach czysto rachunkowych użyto tych samych jednostek i uproszczonych liczb. Nie wyznaczamy z nich wartości należnych, przedziału odniesienia ani rozpoznania.

| Karta | Dane umowne | Jak zapisać wniosek |
| --- | --- | --- |
| KV1 | DLCO 12, VA 3, KCO 4. W drugim zapisie DLCO 20, VA 5, KCO 4. | Iloraz jest ten sam, ale DLCO i VA są różne. Nie zapisuj „wyniki identyczne”. |
| KV2 | DLCO 12, VA 3, KCO 4. W drugim zapisie DLCO 12, VA 4, KCO 3. | Taka sama DLCO współwystępuje tu z innym VA i KCO. Różnica KCO sama nie mówi, co ją spowodowało. |
| KV3 | Raport opisuje niskie DLCO i VA, a KCO w zakresie odniesienia. | Zachowaj wszystkie trzy opisy. KCO nie unieważnia stwierdzenia o niskiej DLCO. |
| KV4 | W skróconej notatce podano tylko KCO, bez VA, DLCO, jednostki i informacji o jakości. | Nie uzupełniaj brakujących wyników z jednego ilorazu. Odszukaj pełny raport. |

**Ćwiczenie:** uzupełnij [kartę ilorazu KCO i VA (CSV)](materialy/4_6_karta_kco_i_va.csv). Porównaj KV1 i KV2, utrzymując osobne pola dla DLCO, VA i KCO. W KV3 wskaż, które trzy dane można przekazać i czego nie można z nich wywnioskować samodzielnie.

### 4.6.3.5. Wywiad o ekspozycji na CO a wynik COHb

**Cel:** rozdzielić informację o ekspozycji na tlenek węgla (CO), oznaczenie karboksyhemoglobiny (COHb) i zapis o uwzględnieniu jej w interpretacji DLCO. [Standard ERS/ATS z 2017 r.](https://publications.ersnet.org/lookup/doi/10.1183/13993003.00016-2016) opisuje wpływ COHb na DLCO i zaleca udokumentowanie czasu ostatniego papierosa, jeśli dotyczy. Wywiad nie jest pomiarem COHb. Z kolei sama obecność wartości COHb nie wyjaśnia, czy i jak uwzględniono ją na wydruku. W ćwiczeniu nie wykonujemy korekty ani nie podajemy wskazówek przygotowania do badania.

| Karta | Fikcyjna dokumentacja | Odczyt zapisu |
| --- | --- | --- |
| HB1 | Zapisano godzinę ostatniego papierosa. W kopii nie ma wartości COHb. | To udokumentowana informacja z wywiadu, nie wynik oznaczenia. |
| HB2 | Podano wynik COHb, ale brakuje daty i informacji, czy dotyczy tej sesji DLCO. | Zachowaj wynik z zaznaczeniem niepewności co do powiązania. Nie przypisuj mu daty badania DLCO. |
| HB3 | W polu interpretacji jest ogólne „po korekcie”, bez wskazania COHb ani hemoglobiny. | Nie utożsamiaj różnych korekt. Odczytaj pełną metrykę lub wyjaśnienie pracowni. |
| HB4 | W opisie nie ma wywiadu o ekspozycji, wyniku COHb ani zapisu o korekcie. | Zgłoś trzy braki oddzielnie. Brak danych nie dowodzi braku ekspozycji ani jej wpływu na pomiar. |

**Ćwiczenie:** uzupełnij [kartę kontekstu COHb (CSV)](materialy/4_6_karta_kontekstu_cohb.csv). Osobno wpisz wywiad, pomiar i sposób jego uwzględnienia. Fikcyjne notatki służą ocenie kompletności raportu, nie rozpoznawaniu zatrucia ani ustalaniu postępowania.

### 4.6.3.6. Pozycja ciała i wysiłek jako warunki pomiaru

**Cel:** zachować kontekst pomiaru DLCO w raporcie kontrolnym. [Standard ERS/ATS z 2017 r.](https://publications.ersnet.org/content/erj/49/1/1600016) opisuje zwykły pomiar w pozycji siedzącej. Gdy wysiłek albo pozycję leżącą wykorzystano celowo do oceny możliwości zwiększenia transferu gazu, odnotowuje się odpowiednio poziom wysiłku lub czas pozostawania w pozycji leżącej. Nie utożsamiaj takich wyników z pomiarem spoczynkowym w pozycji siedzącej ani z kolejną wizytą wykonaną w porównywalnych warunkach.

| Karta | Fikcyjna dokumentacja | Odczyt zapisu |
| --- | --- | --- |
| DWP1 | Dwa wyniki opisano jako „DLCO”; pierwszy w spoczynku na siedząco, drugi po wysiłku. | Zachowaj warunki osobno. Nie opisuj różnicy jako samej zmiany w czasie. |
| DWP2 | Pracownia celowo wykonała pomiar w pozycji leżącej. W kopii brakuje informacji o czasie pozostawania w tej pozycji. | Zapisz znaną pozycję i brakujący czas. Nie wyprowadzaj go z godziny wydruku. |
| DWP3 | Raport zawiera wynik przy wysiłku z odnotowanym poziomem obciążenia. Skrót dokumentu gubi tę informację. | Przenieś poziom obciążenia z pełnego raportu, nie przypisuj wyniku warunkom spoczynkowym. |
| DWP4 | W obu opisach podano pozycję siedzącą i spoczynek, ale nie ma danych o jakości manewrów. | Porównywalność tych dwóch pól nie potwierdza pełnej jakości obu badań. Zachowaj ograniczenie. |

**Ćwiczenie:** uzupełnij [kartę pozycji i wysiłku (CSV)](materialy/4_6_karta_pozycji_i_wysilku_dlco.csv). Odczytaj osobno pozycję, kontekst wysiłku i brakujące informacje. To analiza dokumentacji, nie instrukcja wykonywania wysiłku ani samodzielna interpretacja kliniczna.

### 4.6.3.7. Tlen przed badaniem DLCO jako warunek pomiaru

**Cel:** w raporcie rozdzielić informację o tlenie podawanym przed manewrem, opis standardowych warunków oraz to, czego nie udokumentowano. [Standard ERS/ATS, część „Patient condition”](https://publications.ersnet.org/content/erj%3A%3A%3A49%3A%3A%3A1%3A%3A%3A1600016.full.pdf#page=9) uzależnia warunek przygotowania dotyczący dodatkowego tlenu od akceptowalności klinicznej. W części o [interpretacji](https://publications.ersnet.org/content/erj%3A%3A%3A49%3A%3A%3A1%3A%3A%3A1600016.full.pdf#page=23) zwraca uwagę, że ciśnienie parcjalne tlenu wdychanego należy do czynników wpływających na wynik. Nie rozstrzygaj na podstawie pojedynczej liczby, w jakich warunkach wykonano badanie.

| Karta | Fikcyjna dokumentacja | Odczyt zapisu |
| --- | --- | --- |
| TO1 | Raport pracowni wyraźnie podaje oddychanie powietrzem w okresie przygotowania. | Zachowaj potwierdzony warunek przy przekazaniu wyniku. Nie wyprowadzaj z niego informacji o terapii stosowanej w domu. |
| TO2 | W raporcie odnotowano dodatkowy tlen w przygotowaniu i decyzję pracowni o zachowaniu podawania. | Zapisz to jako warunek tej próby; nie traktuj go jako błędu bez oceny pracowni ani jako powodu do samodzielnej zmiany leczenia. |
| TO3 | Wydruk podaje DLCO i kontrolę jakości manewru. Nie zawiera informacji o dodatkowym tlenie przed próbą. | Zapisz „warunki dotyczące dodatkowego tlenu nieudokumentowane”. Akceptowalny manewr nie dowodzi standardowych warunków przygotowania. |
| TO4 | Dwa wyniki pochodzą z różnych zapisów: w jednym podano powietrze, w drugim dodatkowy tlen w okresie przygotowania. | Zaznacz różnicę warunków i przekaż oba opisy pracowni. Nie przypisuj całej różnicy liczb zmianie stanu ani samemu tlenowi. |

**Ćwiczenie:** [karta kontekstu tlenu (CSV)](materialy/4_6_karta_kontekstu_tlenu_dlco.csv). W każdej karcie zapisz osobno to, co potwierdza raport, oraz brak lub granicę wniosku. Materiał dotyczy czytania dokumentacji; nie jest instrukcją samodzielnego odłączania tlenu, zmiany jego przepływu ani organizowania badania poza pracownią.

### 4.6.3.8. Gaz testowy a dodatkowy tlen przed badaniem

**Cel:** rozróżnić informacje o mieszaninie użytej w manewrze, dodatkowym tlenie przed badaniem i warunkach ciśnieniowych. [Standard ERS/ATS, część „Inspired gas composition”](https://publications.ersnet.org/content/erj/49/1/1600016.full.pdf#page=12) omawia udział tlenu w mieszaninie do pomiaru. To inne pole niż zapis o dodatkowym tlenie podczas przygotowania (§4.6.3.7). Udział składnika w mieszaninie jest wielkością bezwymiarową, a ciśnienie ma odrębną jednostkę. Z samej etykiety gazu nie wynika ciśnienie parcjalne tlenu w pęcherzykach danej osoby ani przyczyna różnicy DLCO.

| Karta | Fikcyjna dokumentacja | Odczyt |
| --- | --- | --- |
| GTD1 | Dziennik opisuje tlen w mieszaninie testowej, ale nic nie mówi o tlenie przed badaniem. | Masz opis mieszaniny do manewru, nie opis przygotowania. Status dodatkowego tlenu pozostaje niepotwierdzony. |
| GTD2 | W notatce wpisano „bez dodatkowego tlenu przed badaniem”; nie wskazano mieszaniny użytej w manewrze. | Informacji o przygotowaniu nie podstawiaj za zapis dotyczący gazu testowego. |
| GTD3 | Charakterystyka mieszaniny testowej w dwóch raportach jest taka sama. Badania wykonano w ośrodkach o różnych ciśnieniach barometrycznych. | Udział tlenu w mieszaninie nie mówi, że ciśnienia były takie same. Sprawdź sposób raportowania i odniesienia do ciśnienia (§4.6.3.3). |
| GTD4 | Wydruk zawiera skrót „O₂” i jedną wartość, lecz bez wskazania, czy chodzi o mieszaninę, przygotowanie czy ciśnienie. | Nie klasyfikuj nieopisanego pola na podstawie skrótu. Ustal znaczenie, jednostkę i miejsce zapisu w pracowni. |

**Ćwiczenie:** uzupełnij [kartę gazu testowego i dodatkowego tlenu (CSV)](materialy/4_6_karta_gazu_testowego_i_tlenu.csv). W czterech przypadkach wskaż, co udokumentowano, czego nie podano i co pozostaje do wyjaśnienia. To ćwiczenie z lektury wydruków, nie instrukcja przygotowania gazu, zmiany tlenoterapii ani wykonania badania.


### 4.6.3.9. Czy raport używa właściwej wersji odniesienia GLI?

**Cel:** odróżnić oznaczenie „GLI” od konkretnego zestawu równań i jego zakresu. [Pierwotna publikacja ERS z 2017 r.](https://publications.ersnet.org/content/erj/50/3/1700010) opisuje równania odniesienia transferu CO, KCO i VA dla określonej w badaniu populacji i zakresu wieku 5–85 lat. [Korekta ERS z 2020 r.](https://publications.ersnet.org/content/erj/56/4/1750010) opisuje ponowną analizę i zaktualizowane równania wyprowadzone z danych osób w wieku 5–80 lat. Te zakresy nie są wymienne. To przykład dokumentowania ograniczeń i wersji, nie polecenie stosowania określonego równania u poszczególnych osób.

| Karta | Fikcyjna dokumentacja | Odczyt |
| --- | --- | --- |
| WGL1 | Raport A wskazuje GLI 2017 bez wersji. Raport B wskazuje wersję po korekcie z 2020 r. | Nie zakładaj, że obie pracownie użyły tych samych współczynników. Zachowaj wersję i wynik zmierzony, zanim porównasz z-score. |
| WGL2 | Fikcyjny uczestnik ma 83 lata. Wydruk podaje wynik względem skorygowanych równań GLI dla transferu CO. | Wiek wykracza poza podany zakres danych dla skorygowanych równań. Wydrukowana liczba nie jest dowodem, że odniesienie jest zweryfikowane dla tego wieku. |
| WGL3 | Dokumentacja opisuje populację odniesienia inaczej niż praca o równaniach użytych w wydruku. | Odnotuj różnicę i ograniczenie przenoszalności. Nie przypisuj osoby do populacji na podstawie nazwiska lub wyglądu. |
| WGL4 | Obok wyniku DLCO widnieje ogólny napis „GLI”, a drugi dokument opisuje równania GLI dla spirometrii. | Nie stosuj zakresu równań spirometrycznych do DLCO. Ustal nazwę, wersję i przeznaczenie tabeli z pracownią. |

**Ćwiczenie:** uzupełnij [kartę wersji odniesienia GLI (CSV)](materialy/4_6_karta_wersji_odniesienia_gli.csv). Oddziel nazwę pomiaru, wersję równania, jego udokumentowany zakres oraz wartość zmierzoną. Nie przeliczaj wyniku, nie interpoluj poza zakresem i nie rozpoznawaj choroby na podstawie samych przykładów.



#### 4.6.3.9.1. Warsztat: procent wartości należnej nie określa samodzielnie położenia w rozkładzie

**Czas pracy: 45–60 minut.** Materiały: papier, długopis i wydruk tabel. Uczestnik odróżnia pomiar od punktu odniesienia, odległość od tego punktu od zmienności populacyjnej oraz przedstawione w raporcie położenie w rozkładzie od rozpoznania klinicznego. Wszystkie liczby w zadaniach są wynikiem wymyślonego modelu statystycznego bez jednostki klinicznej, struktury wieku, płci, wzrostu czy współczynników GLI. Nie stosujemy ich do wyników DLCO pacjentów, nie przeliczamy wartości należnych dla osób i nie wykonujemy żadnych badań czynnościowych. To ćwiczenie z lektury już przygotowanych raportów i rozumienia informacji statystycznej.

##### 1. Trzy różne pytania o tę samą liczbę

Raport zdolności dyfuzyjnej może zawierać wiele wielkości opisujących ten sam test. Jedna liczba przedstawia wartość uzyskaną w badaniu w odpowiedniej jednostce; druga opisuje wartość odniesienia wyliczoną na podstawie właściwego modelu; kolejne mogą określać relację wyniku do wartości odniesienia lub jego położenie w rozkładzie referencyjnym. Powtarzanie wartości w kilku kolumnach nie oznacza, że wszystkie te liczby opisują to samo. Każda odpowiada na odrębne pytanie.

Procent wartości należnej przedstawia iloraz wartości zmierzonej i odpowiedniej wartości należnej, pomnożony przez sto. Jest czytelny arytmetycznie, lecz sam nie mówi, jak szeroki jest rozkład wartości obserwowanych w populacji odniesienia. Dwie wartości równe 80% mogą mieć odmienne położenie względem rozkładu, jeśli zmienność referencyjna jest inna. Nie wynika z tego, że 80% jest progiem klinicznym. Standard interpretacyjny ERS/ATS z 2022 r. nie zaleca stosowania stałego progu 80% wartości należnej jako uniwersalnej definicji granicy zakresu odniesienia. Zwraca uwagę na położenie w rozkładzie oraz na potrzebę właściwego kontekstu klinicznego.

Współczynnik z, czyli z-score, ma w tym kontekście wyrażać położenie wyniku względem odpowiedniego rozkładu odniesienia. W uproszczonym symetrycznym modelu o znanej średniej i odchyleniu standardowym można rozumieć go jako odległość od środka rozkładu wyrażoną w odchyleniach standardowych. W rzeczywistych modelach statystycznych sposób jego wyznaczenia może jednak uwzględniać zmienność zależną od parametrów populacyjnych oraz asymetrię. Skorygowane równania odniesienia GLI dla transferu CO (2020) mają elementy opisujące medianę M, zmienność wokół mediany S oraz skośność L. Nie wolno więc zastępować ich prostym obliczeniem z fikcyjnego rozkładu normalnego.

Granica zakresu odniesienia oznacza pozycję statystyczną, nie bezwzględną granicę między zdrowiem a chorobą. Percentyl wskazuje pozycję w rozkładzie odniesienia. Wartość na piątym percentylu ma inne znaczenie niż pięć procent wartości należnej. To szczególnie ważna różnica: pierwsze pojęcie odnosi się do uporządkowania wartości w rozkładzie, a drugie do ilorazu względem punktu odniesienia. Nie wolno interpretować żadnego z tych wskaźników jako prawdopodobieństwa konkretnej choroby. Standard ERS/ATS, w części dotyczącej dolnego i górnego limitu wartości prawidłowych, wyraźnie wskazuje, że nawet wyniki w zakresie obserwowanym u zdrowej populacji nie wykluczają wystąpienia zaburzeń w każdym przypadku, a wyniki poza nim nie stanowią samodzielnego rozpoznania.

| Pole | Co opisuje | Typowa pomyłka |
|---|---|---|
| Wynik zmierzony | wielkość podaną w określonej jednostce | pomylenie z wartością należną |
| Wartość należna | modelowy punkt odniesienia | uznanie jej za cel terapii dla każdej osoby |
| Procent należnej | iloraz względem modelowego odniesienia | utożsamienie z percentylem |
| z-score | położenie w rozkładzie odniesienia | użycie prostego wzoru w niewłaściwym modelu |
| Percentyl | pozycję względem rozkładu | traktowanie jako prawdopodobieństwo zdrowia |
| Jakość pomiaru | ograniczenia i warunki uzyskania wyniku | uznanie dobrego z-score za potwierdzenie jakości |

##### 2. Przykład rozwiązany: ten sam procent, odmienne rozkłady 📊

Wymyślmy dwa rodzaje abstrakcyjnych znaczników wielkości X, opisanych na kartach A i B. Nie są to parametry płuc ani wartości kliniczne. Dla obu kart przyjęto w symetrycznym modelu średnią 100 jednostek umownych. Rozkład A jest węższy, a B szerszy. Przyjmujemy, że oba są normalne i mają dodatnie, znane odchylenia standardowe. W tym modelu średnia jest równa medianie, co nie musi zachodzić w modelach rzeczywistych.

| Karta | Pojedynczy zapis X | Środek modelu | Odchylenie standardowe |
|---|---:|---:|---:|
| A | 80 | 100 | 10 |
| B | 80 | 100 | 20 |

Pierwsze obliczenie dotyczy procentowej relacji do środka. Dla obu kart 80/100 × 100% = 80%. Odległość bezwzględna wynosi −20 jednostek umownych względem środka rozkładu. Jednak po przeliczeniu tej odległości na jednostki odchylenia standardowego otrzymujemy dla A: (80 − 100)/10 = −2, a dla B: (80 − 100)/20 = −1. W modelu A zapis jest oddalony od środka o dwa odchylenia standardowe, w B o jedno. Procent względem środka był identyczny. Jest to wystarczający matematyczny kontrprzykład dla twierdzenia, że sam procent należnej wystarcza do ustalenia położenia w dowolnym rozkładzie.

Równie dobrze możemy odwrócić przykład. Ustalmy, że obie karty mają z = −1. W modelu A odpowiada to umownej wartości 90, czyli 90% środka. W modelu B odpowiada to umownej wartości 80, czyli 80% środka. Identycznemu położeniu wyrażonemu jako odchylenie standardowe odpowiadają różne wartości i różne procenty. Nie są to dwa pomiary jednej osoby i nie należy doszukiwać się w tej różnicy działania choroby. W modelu pokazano jedynie, że równoważne położenia statystyczne nie muszą odpowiadać tym samym liczbom.

Jeżeli znamy tylko informację „80%” i nie znamy pełnej charakterystyki modelu, nie możemy wiarygodnie podać z-score. Podobnie jeżeli znamy wyłącznie z-score, ale nie znamy modelu odniesienia, nie możemy odtworzyć wartości zmierzonej w jednostkach klinicznych. Brak danych nie upoważnia do wybierania domyślnego odchylenia standardowego, do stosowania równań z innej dziedziny ani do ponownego korygowania pomiaru.

##### 3. Wersja modelu a rzeczywista zmiana wielkości

To rozróżnienie jest przydatne także w sytuacji, kiedy dwie wersje raportu prezentują tę samą obserwację przy użyciu różnych modeli odniesienia. W publicznej korekcie GLI 2020 dotyczącej równań transferu CO autorzy opisali wykrycie nieprawidłowości w danych jednego ośrodka i ponowną analizę oraz zaktualizowane równania. Z człowieka czytającego wynik nie czyni to administratora tych równań. Należy natomiast zachować informację, którą wersję zastosowano, i nie traktować dwóch podsumowań odnoszących się do tego samego pomiaru jako dwóch niezależnych zdarzeń.

W czysto algebraicznej karcie P podano umowną wartość X = 72. W wersji R1 środkiem odniesienia jest 90, zatem 72/90 = 80%. W wersji R2 środkiem odniesienia jest 80, zatem 72/80 = 90%. W obu wersjach ta sama obserwacja ma tę samą wartość bezwzględną 72. Wskaźnik względem środka wzrósł o 10 punktów procentowych, ponieważ zmienił się mianownik. Nie nastąpił wzrost mierzonej wielkości. Jeżeli nie znamy charakterystyki rozkładów R1 i R2, nie wyznaczamy z-score ani ich różnicy.

Przy dwóch odrębnych obserwacjach, które mają odmienne wartości surowe oraz odmienne odniesienia, problem jest bardziej złożony. Można zachować wszystkie dane, ale nie można przypisać całej różnicy procentów wyłącznie zmianie wielkości mierzonej. Aby móc mówić o zmianach w czasie, potrzebne jest wyjaśnienie takich czynników jak źródło zapisu, właściwy punkt odniesienia, wersja modelu oraz jakość i porównywalność obserwacji. Kurs nie upoważnia do rozstrzygania ich klinicznego znaczenia na podstawie pojedynczych liczb.

Warto dodać przykład dotyczący raportu, w którym użyto określenia „zakres prawidłowy”, lecz nie podano identyfikacji modelu. Jest to opis dokonany w pracowni, a nie wystarczająca informacja do samodzielnej rekonstrukcji algorytmu. Odpowiedzialne postępowanie dokumentacyjne polega na zachowaniu oryginalnego sformułowania, informacji o źródle oraz wyraźnym oznaczeniu nieznanych elementów, zamiast wytwarzania pozornie dokładnych danych.

##### 4. Percentyl nie jest prawdopodobieństwem rozpoznania

W hipotetycznej populacji składającej się ze stu papierowych kart porządkujemy liczby rosnąco. Załóżmy, że w modelu nie ma remisów. Jeśli umowny wynik znajduje się poniżej 90 kart i powyżej 10, to jego pozycja jest niska względem tego zestawu. W zależności od konwencji określania rang liczbowych i sposobu przypisania badanego wyniku do rozkładu, szczegółowe wartości percentyla mogą się różnić. Nie ma tu informacji o stanie zdrowia autorów kart, ponieważ wszystkie karty są fikcyjne. Zatem nie można obliczyć prawdopodobieństwa choroby, trafności testu ani skuteczności leczenia.

Również w rzeczywistych rozkładach referencyjnych, budowanych na odpowiednio dobranych grupach, percentyl odnosi się do właściwości rozkładu, nie do samodzielnej oceny przyczyny objawu. Literatura ERS/ATS podkreśla potrzebę uwzględniania biologicznej zmienności i niepewności wyniku. Nie wolno zastępować specjalistycznej interpretacji wybraną liczbą ani przesuwać granic zakresu odniesienia na podstawie utworzonych do celów dydaktycznych kart. W razie nagłego zagrożenia wezwanie odpowiedniej pomocy jest ważniejsze niż analiza wartości statystycznych.

~~~mermaid
flowchart TD
 A["Dwie karty wyniku"] --> B["Sprawdź wartość zmierzoną i jednostkę"]
 B --> C["Sprawdź wersję odniesienia i rodzaj wskaźnika"]
 C --> D{"Czy porównujemy tę samą miarę?"}
 D -- "Nie" --> E["Zapisz miary odrębnie"]
 D -- "Tak" --> F{"Czy odniesienia są zgodne?"}
 F -- "Nie lub brak" --> G["Opisz różnicę odniesień"]
 F -- "Tak" --> H["Porównanie arytmetyczne z zastrzeżeniem"]
 E --> I["Nie formułuj rozpoznania"]
 G --> I
 H --> I
~~~

**Alternatywa tekstowa:** Odczytujemy z dwóch kart wartość i jednostkę, następnie wersję odniesienia oraz typ wskaźnika. Gdy wskaźniki są różne, zachowujemy je odrębnie. Przy takim samym wskaźniku sprawdzamy zgodność modeli odniesienia. Jeśli różnią się lub brakuje informacji, opisujemy ograniczenie. Gdy są zgodne, można wykonać odpowiednie porównanie czysto arytmetyczne, nie rozpoznanie kliniczne.

##### 5. Zadania samodzielne, klucz i rubryka 🧩

**A. Odległość a rozrzut.** W modelu symetrycznym X = 60, obie karty mają środek 80. Odchylenia standardowe to odpowiednio 10 i 20. Oblicz procent środka i oba z-score, wyjaśniając ich rozbieżność.

**B. Dwa odniesienia.** W dwóch wersjach karty tej samej obserwacji X = 54, punkt odniesienia zmieniono z 60 na 72. Oblicz oba procenty i różnicę w punktach procentowych. Czy zmierzona wielkość uległa zmianie?

**C. Brak informacji.** W nowej fikcyjnej karcie zapisano jedynie „75%”. Wskaż trzy elementy konieczne do wyjaśnienia, zanim ktokolwiek będzie porównywał ją z inną kartą. Nie podawaj brakującego z-score.

**D. Wniosek statystyczny.** Fikcyjna notatka brzmi „Pięć procent wartości należnej jest tym samym co piąty percentyl, dlatego można podać prawdopodobieństwo choroby”. Wskaż dwa błędy i zaproponuj właściwe sformułowanie.

**Klucz:** A (3 pkt): 60/80 = 75% w obu kartach, z A = −2, z B = −1; różni się rozrzut. B (3 pkt): 90% i 75%; −15 punktów procentowych; X pozostało 54. C (3 pkt): pełna nazwa i definicja wskaźnika, źródło/wersja odniesienia, wartość bezwzględna wraz z jednostką i kontekstem jakości; bez dodatkowej informacji z-score jest nieznany. D (3 pkt): percentyl to pozycja w rozkładzie, procent należnej to iloraz; żadne nie jest samodzielnym prawdopodobieństwem rozpoznania. Poprawiona notatka powinna nazwać oba odmienne typy informacji i wskazać granicę wniosku. Punktacja 12 jest odrębną samokontrolą, nie modyfikuje wcześniejszych ocen.

##### 6. Źródła i materiały wielojęzyczne 🌐

- [ERS/ATS, Technical standard on interpretive strategies for routine lung function tests, 2022](https://publications.ersnet.org/content/erj/60/1/2101499), w szczególności część dotycząca odniesień i limitów. Pierwotne stanowisko towarzystw, nie algorytm samodzielnego rozpoznawania.
- [GLI, korekta równań transferu CO, 2020](https://publications.ersnet.org/content/erj/56/4/1750010). Pierwotny komunikat autorów dotyczący wersji równań oraz M, S i L.
- Polska: [WUM, prowadzone badania pneumonologiczne](https://pneumonologia.wum.edu.pl/prowadzone-badania) — opis zakresu badań ośrodka, nie źródło algorytmu GLI.
- Słowacja: [Oddelenie funkčnej diagnostiky, Nemocnica Považská Bystrica](https://www.nemocnicapb.sk/zdravotna-starostlivost/spolocne-vysetrovacie-a-liecebne-zlozky/oddelenie-funkcnej-diagnostiky.html?page_id=1339) — omówienie rodzajów badań, nie podręcznik wykonywania testów.
- USA, platforma społecznościowa: [American Lung Association, Understanding Pulmonary Function Tests](https://www.youtube.com/watch?v=7W-5vPsDSDk), materiał edukacyjny o odczytywaniu informacji, w tym z-score. Zweryfikowano metadane i opis. Nie zakładamy obejrzenia pełnego nagrania ani nie dopasowujemy leczenia w warsztacie. Alternatywa tekstowa: porównaj w tabeli modelu A/B procent od środka i z-score, następnie wyjaśnij różnicę słownie.

Dostęp 25.12.2026. Materiał do recenzji pulmonologicznej i statystycznej. Wszystkie obliczenia są abstrakcyjne i nie są wyznaczeniem wartości referencyjnych DLCO ani instrukcją wykonywania badania.

<a id="dlco-cisnienie-z-czasu-badania"></a>

### 4.6.3.10. Ciśnienie z czasu pomiaru i status korekty DLCO

**Cel:** w notatce zachować osobno warunek pomiaru, jednostkę i informację, czy wynik jest już skorygowany. [ERS/ATS, standard DLCO z 2017 r., tabela 4 i część o ciśnieniu barometrycznym](https://doi.org/10.1183/13993003.00016-2016) traktuje ciśnienie barometryczne jako czynnik środowiskowy i odróżnia zmierzoną DLCO od wartości skorygowanej do warunków standardowych. Ciśnienie otoczenia nie jest ciśnieniem parcjalnym tlenu ani jednostką samego wyniku. Ćwiczenie dotyczy odczytu etykiet, nie przeliczania wyniku ani przypisywania różnicy chorobie.

| Karta | Fikcyjny raport | Właściwy zapis |
| --- | --- | --- |
| CBD1 | Raport podaje 100 kPa w polu ciśnienia otoczenia oraz oddzielne wartości DLCO przed i po korekcie. | 100 kPa opisuje warunek pomiaru; nie jest wynikiem DLCO. Przekaż już skorygowaną wartość z jej etykietą, nie powtarzaj korekty. |
| CBD2 | Pierwszy wydruk podaje ciśnienie w mmHg, drugi w kPa. Oba zachowują datę i miejsce badania. | Nie porównuj samych liczb. Upewnij się, że w obu przypadkach jest to ciśnienie otoczenia, i zachowaj jednostki. |
| CBD3 | Otrzymano jeden wynik DLCO oraz dzisiejszą wartość ciśnienia z aplikacji pogodowej; badanie wykonano przed tygodniem. | Nie zastępuj warunku z badania późniejszą liczbą. Zapisz brak potwierdzonego ciśnienia i statusu korekty w oryginalnym raporcie. |
| CBD4 | Dwa raporty mają to samo ciśnienie otoczenia, ale tylko jeden określa, czy wynik dostosowano. | Równe ciśnienie nie potwierdza tego samego sposobu raportowania. Ustal brakującą etykietę przed zestawieniem wyników. |

**Ćwiczenie:** użyj [karty ciśnienia barometrycznego (CSV)](materialy/4_6_karta_cisnienia_barometrycznego.csv). Przy każdym zapisie nazwij rodzaj ciśnienia, jednostkę, związek zapisu z czasem badania i status korekty wyniku. Gdy brakuje pochodzenia liczby lub rodzaju wyniku, wskaż, co trzeba potwierdzić w pracowni. Nie koryguj wyniku na podstawie tych przykładów.

<a id="dlco-pochodzenie-wartosci-hemoglobiny"></a>

### 4.6.3.11. Hemoglobina w raporcie DLCO: pomiar, założenie i data

**Cel:** sprawdzić, skąd pochodzi wartość Hb wykazana obok DLCO i czy to ona posłużyła do dostosowania odniesienia. [ERS/ATS, standard DLCO z 2017 r., „Adjustment for haemoglobin”](https://publications.ersnet.org/content/erj/49/1/1600016.full.pdf#page=23) odróżnia przyjętą w równaniu standardową Hb od wartości wykorzystywanej do dostosowania wartości należnej. To dwa różne pola. Sam opis „po korekcie” nie ustala daty pobrania, konwencji ani tego, czy wprowadzono rzeczywisty wynik. Zapisywanie daty i źródła w poniższej karcie jest praktyką dokumentacyjną, nie regułą ważności oznaczenia ustaloną w ćwiczeniu.

| Karta | Fikcyjna dokumentacja | Odczyt |
| --- | --- | --- |
| HDP1 | Raport wskazuje Hb z oznaczenia laboratoryjnego tego dnia i wiąże ją z wartością należną DLCO. | Zapisz datę, jednostkę, pochodzenie i informację o dostosowaniu odniesienia. Nie myl Hb z parametrem COHb. |
| HDP2 | Wydruk mówi „Hb standardowa”, bez wyniku pobrania próbki. | Podaj, że użyto założenia odniesienia, nie potwierdzonego pomiaru u osoby badanej. |
| HDP3 | W dokumentacji są dwa wyniki Hb z różnych dat, a wydruk nie mówi, którego użyto. | Nie wybieraj nowszej liczby samodzielnie. Zapisz brak powiązania i wróć do pełnego raportu pracowni. |
| HDP4 | Dwa wydruki pokazują tę samą zmierzoną DLCO. Tylko jeden podaje zmodyfikowaną wartość należną po uwzględnieniu Hb. | Oddziel obserwowaną wartość od zmiany odniesienia; sama różnica procentów nie dowodzi zmiany wyniku zmierzonego. |

**Ćwiczenie:** uzupełnij [kartę pochodzenia Hb (CSV)](materialy/4_6_karta_pochodzenia_hb.csv). Odczytaj wartość, jednostkę, datę, źródło i to, które pole skorygowano. Gdy nie potwierdzono użytego wyniku, napisz „źródło Hb niepotwierdzone”. Nie przeliczaj DLCO ani nie rozstrzygaj przyczyny różnicy na podstawie tych kart.

## 4.6.4. Materiały audiowizualne i źródła internetowe

[Omówienie standardu interpretacyjnego ERS/ATS](https://channel.ersnet.org/media-241-ersats-technical-standard-on-interpretive-strategies-for-routine-lung-function-tests), ERS Respiratory Channel, anglojęzyczna strona wydawcy. 6 XII 2026 potwierdzono tytuł i powiązanie z publikacją [2]. Nie potwierdzono odtwarzania, napisów ani praw do ponownego użycia. Zadanie nie wymaga nagrania: równoważny materiał stanowią tabela i opis procesu powyżej oraz rycina 11 w standardzie [2], bez kopiowania grafiki.

## Bibliografia

1. Graham BL, Brusasco V, Burgos F, et al. 2017 ERS/ATS standards for single-breath carbon monoxide uptake in the lung. Eur Respir J. 2017;49(1):1600016. [doi:10.1183/13993003.00016-2016](https://doi.org/10.1183/13993003.00016-2016). Standard pomiaru, EN, zakres międzynarodowy.
2. Stanojevic S, Kaminsky DA, Miller MR, et al. ERS/ATS technical standard on interpretive strategies for routine lung function tests. Eur Respir J. 2022;60(1):2101499. [doi:10.1183/13993003.01499-2021](https://doi.org/10.1183/13993003.01499-2021). Interpretacja DLCO, VA i KCO, w tym ryc. 11, EN, zakres międzynarodowy. Oba źródła sprawdzono 6 XII 2026.

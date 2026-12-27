# 11.12 📘 Zadanie oceniane: alternatywa, wspólny warunek i granice niezależności

**Powiązanie programowe:** [11.12 Wyzwania i ograniczenia nowoczesnych technologii](../../11_12_wyzwania_i_ograniczenia_nowoczesnych_technologii.md), kurs badania endokrynologicznego. Odrębny pakiet oceniania pojęciowego, niewymagający wykonania żadnego badania. Tematem jest rozumowanie o warunkach dostępności dwóch możliwości w fikcyjnym katalogu, odróżnianie ich liczby od niezależności oraz dokumentowanie założeń modelu.

Wszystkie liczby, oznaczenia, zdarzenia i sytuacje są fikcyjne. Karty A i B mogą zawierać dowolny neutralny tekst, np. opisy książek. Nie odpowiadają aparaturze medycznej, rzeczywistym systemom informatycznym, danym osób, wynikom ani decyzjom klinicznym. Nie projektujemy, nie testujemy ani nie modyfikujemy rzeczywistych urządzeń, procedur lub zabezpieczeń. Obliczone prawdopodobieństwa nie są wskaźnikami bezpieczeństwa i nie mogą służyć do wyboru technologii medycznej.

## Cele i kryteria

Uczestnik potrafi:
- zdefiniować odrębne warunki „oba” i „co najmniej jeden” dla dwóch możliwości;
- obliczyć prawdopodobieństwa zdarzeń przeciwnych, wspólnych i łącznych, gdy model jawnie określa ich zależności;
- odróżnić niezależność bezwarunkową od niezależności warunkowej;
- rozpoznać, kiedy wspólny warunek ogranicza możliwość skorzystania z dwóch odrębnych kart;
- wyraźnie wskazać pola brakujące do obliczenia oraz nie przypisywać samym wartościom brzegowym nieistniejącej wiedzy o zależnościach.

Czas orientacyjny: 75 minut. Cztery stacje, każda po sześć odpowiedzi. Każde polecenie to maksymalnie 1 pkt w ramach osobnej rubryki prowadzącego, razem 24 pkt. Możesz używać kalkulatora. Oceniane są obliczenia, założenia i jasne uzasadnienie, nie umiejętność obsługi rzeczywistej technologii. Nie określamy tutaj progu zaliczenia programu, statusu zawodowego ani kompetencji klinicznych.

## 1. Teoria: warunek ukończenia i prawdopodobieństwo

Wyobraźmy sobie pracownię dydaktyczną z dwiema papierowymi kartami A i B. Na każdej karcie zapisano, czy w fikcyjnej turze można skorzystać z jej treści. Karty mogą być oznaczone znakiem „dostępna” albo „niedostępna”. Dla niektórych zadań potrzebne są obie karty. Dla innych wystarczy jedna z dwóch alternatyw. To nie jest opis niezawodności urządzenia: każdy symbol w grze na papierze oznacza tylko możliwość odczytania neutralnego tekstu zgodnie z regułą zadania.

W materiałach matematycznych NIST modele szeregowy i równoległy różnią się warunkiem, od którego zależy poprawne funkcjonowanie określonej całości. W modelu szeregowym wszystkie elementy wymagane są jednocześnie, a w najprostszym modelu równoległym wystarczy jeden element spośród alternatyw. Formuły iloczynowe w obu modelach opierają się na założeniu niezależności. Przenosimy tylko tę logikę do fikcyjnego katalogu: dla zadania potrzebującego obu kart rozpatrujemy zdarzenie A∩B, zaś dla zadania potrzebującego co najmniej jednej karty rozpatrujemy zdarzenie A∪B.

Niech p_A=P(A), p_B=P(B). Jeżeli wydarzenia są niezależne, P(A∩B)=p_A p_B. Zdarzenie braku obydwu możliwości to dopełnienie ich alternatywy. Możemy wtedy zapisać P(A∪B)=1−(1−p_A)(1−p_B). Przy założeniu niezależności iloczyn dotyczy również zdarzeń przeciwnych. W modelu bez niezależności stosujemy bardziej ogólną tożsamość P(A∪B)=p_A+p_B−P(A∩B). Musimy znać wspólne prawdopodobieństwo lub odpowiednio szczegółowy opis rozkładu łącznego.

Dwie identyczne wartości p_A i p_B nie dowodzą, że zdarzenia powstają niezależnie. Dwie różne nazwy kart także nie dowodzą niezależności. W skrajnym przypadku obie mogą być dostępne lub niedostępne dokładnie w tych samych fikcyjnych turach. Wtedy ich zdarzenia dostępności są identyczne, choć oznaczenia są różne. Zupełnie inna sytuacja zachodzi, gdy karty są dostępne w naprzemiennych turach; wtedy ich wspólny dostęp może w ogóle nie wystąpić. Potrzebujemy informacji o parach zdarzeń, a nie tylko osobnych procentów.

### 1.1 Okoliczność wspólna

Wprowadzamy symbol W oznaczający, że w fikcyjnej grze otwarto wspólną papierową kopertę. Bez W nie można skorzystać z żadnej karty, niezależnie od jej indywidualnego oznaczenia. Gdy W zachodzi, stany A i B mają określone prawdopodobieństwa warunkowe. Rozważamy model, w którym są one niezależne właśnie pod warunkiem W. Nie założyliśmy jednak bezwarunkowej niezależności skutecznego dostępu do kart, ponieważ oba zależą od wystąpienia W.

Przykład zapisu: jeśli P(W)=w, P(A|W)=a i P(B|W)=b, a warunkowe stany A i B są niezależne, wtedy prawdopodobieństwo co najmniej jednej skutecznej możliwości wynosi w·[1−(1−a)(1−b)]. W przypadku zadania wymagającego obydwu kart otrzymujemy w·ab. W jest jednym wspólnym zdarzeniem, dlatego nie stosujemy jego prawdopodobieństwa osobno do każdej karty i nie mnożymy go dwukrotnie. Jest to rachunek prawdopodobieństwa w papierowej grze, nie algorytm oceny rzeczywistych urządzeń.

Ważna granica: nawet jeśli znamy wynik w tym modelu, nie znamy żadnej cechy jakościowej odczytanej treści. Dostępność karty nie jest tożsama z poprawnością jej tekstu, zgodnością wersji ani ukończeniem interpretacji przez ucznia. Nasza definicja wyniku dotyczy wyłącznie warunku wskazanego w grze, bez dodatkowych twierdzeń.

| Konstrukcja | Warunek | Niezbędne informacje |
|---|---|---|
| Obie karty | A i B | wspólne prawdopodobieństwo |
| Alternatywa | A lub B, także obie | prawdopodobieństwa brzegowe i wspólne |
| Wspólna koperta | W oraz wymagane karty | P(W) i rozkład warunkowy |
| Dwa odrębne oznaczenia | nazwy A/B | nie wystarczają do wniosku o niezależności |
| Dostępna treść | spełniony warunek dostępu | nie informuje o poprawności treści |

![Cztery panele: wymóg obu kart, alternatywa, zależność od wspólnej koperty i granica informacji o niezależności.](../../materialy/11_12_alternatywa_i_wspolny_warunek.svg)

```mermaid
flowchart TD
    A["📚 Reguła papierowego zadania"] --> B["Obie karty A i B"]
    A --> C["Co najmniej jedna A lub B"]
    B --> D["Ustal wspólne prawdopodobieństwo"]
    C --> D
    D --> E["Sprawdź, czy podano warunek W"]
    E --> F["Wynik w granicach modelu albo brak rozstrzygnięcia"]
```

Alternatywa: najpierw ustalamy wymóg zadania, potem wspólny rozkład dostępności kart. Przy zdarzeniu W odróżniamy prawdopodobieństwa warunkowe od bezwarunkowych. Zapis wyniku musi wskazywać, czego dotyczy i czego nie ustaliliśmy.

## 2. Rozwiązany przykład W0

W katalogu wyłącznie do nauki prawdopodobieństwa każdej z dwóch niezależnych kart przypisano prawdopodobieństwo dostępności 0,8. Wymóg „obie” ma wartość 0,8·0,8=0,64. Wymóg „co najmniej jedna” odpowiada 1−0,2·0,2=0,96. Można to sprawdzić, rozpisując cztery pary: obie dostępne 0,64, tylko A dostępna 0,16, tylko B dostępna 0,16, żadna 0,04. Odpowiednie sumy zdarzeń dają oba obliczone wyniki.

Teraz zmieniamy regułę, nie wartości warunkowe. Karty znajdują się we wspólnej kopercie, która jest otwarta w umownym modelu z prawdopodobieństwem 0,9. Przy otwartej kopercie prawdopodobieństwo dostępności każdej karty nadal wynosi 0,8, a stany są warunkowo niezależne. Gdy koperta jest zamknięta, obie karty są niedostępne. Prawdopodobieństwo alternatywy wynosi więc 0,9·0,96=0,864. Obie karty są skutecznie dostępne z prawdopodobieństwem 0,9·0,64=0,576. Dla każdej pojedynczej karty skuteczna dostępność wynosi 0,9·0,8=0,72.

Jeśli ktoś zastosuje bezwarunkowy iloczyn 0,72·0,72, otrzyma 0,5184 i popełni błąd, ponieważ zdarzenia skutecznej dostępności zawierają to samo W. Rzeczywista w tym modelu wartość wspólna to 0,576. Można sprawdzić różnicę w tabeli: przy zamkniętej kopercie obie karty są niedostępne jednocześnie, co wpływa na ich zależność. Nie wyciągamy z tego wskazówek dotyczących rzeczywistych rozwiązań technicznych. Uczymy się jedynie poprawnie opisać założenia papierowej sytuacji.

## 3. ✍️ Stacje oceniane

### A. Ten sam rozkład, inne wymagania

W katalogu A1 p_A=0,9 i p_B=0,7. Zdarzenia są niezależne. W katalogu A2 każda karta ma p=0,8 i stany są niezależne.

1. Rozpisz cztery pary dostępności A1 wraz z prawdopodobieństwami. Sprawdź sumę.
2. Oblicz w A1 prawdopodobieństwo obu oraz co najmniej jednej dostępnej karty. Wyjaśnij różnicę warunku zadania.
3. Oblicz w A1 prawdopodobieństwo dokładnie jednej dostępnej karty. Dlaczego nie jest to ten sam wynik co alternatywa?
4. Rozwiąż pytania 2 i 3 dla A2. Porównaj z A1, mimo że średnia wartości brzegowych jest identyczna.
5. Ustal P(A dostępna | B dostępna) w A1, jeśli P(B)>0. Jak zależność wyniku od warunku odpowiada założeniu niezależności?
6. Przygotuj krótkie zdanie podsumowujące każdą konstrukcję: co zostało policzone, jakie są założenia i czego wynik nie dowodzi.

### B. Równe marginesy, różne wspólne wartości

W kolejnych katalogach podano rozkłady łączne. Symbole „1” oraz „0” odnoszą się wyłącznie do papierowej dostępności.

| Katalog | P(1,1) | P(1,0) | P(0,1) | P(0,0) |
|---|---:|---:|---:|---:|
| B1 | 0,64 | 0,16 | 0,16 | 0,04 |
| B2 | 0,80 | 0 | 0 | 0,20 |
| B3 | 0,60 | 0,20 | 0,20 | 0 |
| B4 | 0,70 | 0,10 | 0,10 | 0,10 |

1. Sprawdź sumy każdego wiersza oraz wyznacz p_A,p_B każdego katalogu.
2. Dla każdego katalogu policz P obu i P co najmniej jednej oraz prawdopodobieństwo żadnej.
3. Wykaż, w którym katalogu zdarzenia są niezależne, porównując P(A∩B) z p_A p_B.
4. Ustal P(A|B) dla B2 i B3. Porównaj z P(A) i wyjaśnij, dlaczego identyczne marginesy nie oznaczają niezależności.
5. Oceń twierdzenie „Jeżeli p_A=p_B=0,8, to żadna karta nie będzie dostępna z prawdopodobieństwem 0,04”. Podaj kontrprzykłady z tabeli.
6. Zapisz, jakie informacje o wspólnych turach należy udostępnić, aby czytelnik widział różnicę między B1 a B4. Nie twierdź, że jedna liczba dowodzi przyczyny zależności.

### C. Wspólna koperta i niezależność warunkowa

W katalogu C1 koperta W jest otwarta z prawdopodobieństwem 0,75. Wtedy karty A,B są dostępne niezależnie z prawdopodobieństwami odpowiednio 0,8 oraz 0,6. Przy zamkniętej kopercie skutecznie nie jest dostępna żadna. W C2 nie ma wspólnej koperty; skuteczne dostępności A i B są niezależne, mają prawdopodobieństwa 0,6 i 0,45.

1. Oblicz skuteczne wartości brzegowe A i B w C1.
2. W C1 oblicz prawdopodobieństwo obu, co najmniej jednej oraz żadnej skutecznie dostępnej karty.
3. Rozpisz pełną tabelę czterech par w C1 uwzględniając przypadki otwartej i zamkniętej koperty.
4. Oblicz analogiczne wartości dla C2. Porównaj z C1, wskazując, które marginesy są zgodne.
5. Osoba mnoży 0,6 razy 0,45 dla C1 i nazywa wynik prawdopodobieństwem obu dostępnych kart. Znajdź błąd i podaj dokładne założenie, które byłoby konieczne dla tego iloczynu.
6. Opisz różnicę między warunkową niezależnością stanów przy W a bezwarunkową niezależnością skutecznych dostępności. Nie uznawaj wymienionej reguły za opis jakiegokolwiek rzeczywistego systemu.

### D. Niepełne informacje o zależności

Katalog D podaje tylko P(A)=0,75 i P(B)=0,65. Nie informuje o ich zależności ani o wspólnej kopercie. Piszący raport chce podać dokładne prawdopodobieństwo dostępności co najmniej jednej karty.

1. Wyznacz dopuszczalny zakres P(A∩B). Użyj faktu, że prawdopodobieństwo alternatywy nie może przekraczać 1, oraz że część wspólna nie może być większa niż najmniejszy margines.
2. Wyznacz wynikające z tego zakresy P(A∪B) oraz P(żadna karta dostępna).
3. Zbuduj pełną tabelę czterech par dla obu skrajnych wartości P(A∩B). Sprawdź, czy marginesy pozostają zgodne z zadaniem.
4. Wyznacz wariant przy dodatkowym założeniu niezależności. Porównaj z zakresem z pytania 1 i 2.
5. Prowadzący uzyskał nową informację, że P(A∩B)=0,50. Oblicz dokładną alternatywę i prawdopodobieństwo braku obu możliwości. Czy ta wartość wspólna jest zgodna z niezależnością przy podanych marginesach?
6. Przygotuj trzyzdaniową notatkę: co było znane początkowo, co można było wyznaczyć bez założenia niezależności, jaki wynik otrzymano po uzupełnieniu wspólnego prawdopodobieństwa. Zaznacz, że prawdziwej przyczyny zależności nie ustaliliśmy.

## 4. Infografika i bibliografia

[Interaktywny H5P](../../h5p/11_12_alternatywa_i_wspolny_warunek.h5p) zawiera cztery hotspoty, cztery ręcznie przeglądane fazy, autorski GIF (4 klatki po 1,8 sekundy) oraz trzy pytania z feedbackiem. Pełny odpowiednik tekstowy dostępny jest bez oglądania animacji. Sprawdzono strukturę pliku statycznie, nie zaimportowano do Moodle i nie potwierdzono renderu.

- NIST/SEMATECH, [Series model](https://www.itl.nist.gov/div898/handbook/apr/section1/apr182.htm), [Parallel or redundant model](https://itl.nist.gov/div898/handbook/apr/section1/apr183.htm), EN, podręcznik aktualizowany. Wykorzystano ogólne definicje i wyraźne założenie niezależności.
- MIT OpenCourseWare, USA, Ankur Moitra, [Lecture 2: Independence and Conditioning](https://www.youtube.com/watch?v=DxpSDeG7lL4), 17.12.2025, kurs wiosna 2024, EN; opis wskazuje CC BY-NC-SA.
- MIT OpenCourseWare, USA, John Tsitsiklis, [L03.6 Independence Versus Conditional Independence](https://www.youtube.com/watch?v=TAyA-rjmesQ), 24.04.2018, EN, opis wskazuje CC BY-NC-SA.
- NPTEL, prof. Prabha Sharma, IIT Kanpur, Indie, [Mod-01 Lec-03 Conditional probability, Independence of events](https://www.youtube.com/watch?v=hxn_QwwWZBQ), 07.11.2014, EN, podstawowe pojęcia rachunku prawdopodobieństwa.
- NPTEL-NOC IITM, Indie, [Rules of Probability Part II](https://www.youtube.com/watch?v=4Uj5hhnX4hs), 06.05.2019, EN, zdarzenie przeciwne, niezależne oraz reguła dodawania.

Metadane odsyłaczy sprawdzono w publicznej wyszukiwarce, nie odtwarzano wideo ani nie sprawdzono dostępności napisów lub dodatkowych uprawnień do wykorzystania. Nie pobrano i nie skopiowano żadnych treści multimedialnych. Grafika i animacja w zadaniu są autorskie. Zadanie można rozwiązać bez dostępu do mediów. Przed wykorzystaniem wymagana jest recenzja dydaktyczna.

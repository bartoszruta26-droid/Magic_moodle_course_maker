# 61.1. 🌿 Praktyka formująca: okaz archiwalny, etykieta, obraz i zapis

Kurs naturopaty **czteroletni**, semestr V, temat botanika medyczna i farmakognozja. Samodzielne ćwiczenia formujące bez oceniania. Uczymy się krytycznego czytania informacji o pochodzeniu materiału, nie identyfikowania roślin do wykorzystania, rozpoznawania przydatności surowca, przygotowywania preparatów, pozyskiwania okazów ani stosowania ich u ludzi. Wszystkie rekordy i identyfikatory są fikcyjne. W całej pracy używamy wyłącznie kart papierowych z literami i kształtami. Nie ma materiału biologicznego, rzeczywistych danych o lokalizacji, zdjęć okazów, nazw osób, dawkowania ani wskazań. 

## 🎯 Kompetencja: co jest przedmiotem zapisu?

Herbarium gromadzi zachowane okazy i dokumenty związane z ich pochodzeniem. Wyjątkowość kolekcji polega również na możliwości powiązania konkretnego obiektu z informacją o czasie, miejscu i późniejszej historii opracowania. W nauce o surowcach roślinnych ważna jest umiejętność odróżniania źródła opisu od samego obiektu. Nie wolno jednak przenosić informacji o pochodzeniu okazu archiwalnego na dowolny preparat noszący podobną nazwę. Nazwa, dokumentacja kolekcji i dowody jakości produktu są różnymi obszarami wiedzy. 

Standard Darwin Core umożliwia ujednolicanie wielu pól danych o bioróżnorodności. GBIF rozróżnia między innymi zdarzenia, wystąpienia i kategorie źródłowej podstawy rekordu. W naszym uproszczonym modelu uczymy się tylko różnic znaczeniowych, nie przygotowujemy danych do publikacji w żywej bazie ani nie mapujemy pełnego standardu. 

| Warstwa | Przedmiot pytania | Czego nie rozstrzyga |
|---|---|---|
| Oznaczenie zdarzenia E | kiedy i w jakim umownym kontekście powstał zapis | liczby poszczególnych obiektów |
| Identyfikator obiektu O | który obiekt opisujemy | liczby jego obrazów, kopii lub interpretacji |
| Reprezentacja R | który obraz, transkrypcja lub karta | czy opis zawiera prawdę o obiekcie |
| Adnotacja W | co uznano lub zmieniono w określonym momencie | czy zmienił się sam obiekt |

Na papierze jeden okaz oznaczamy jako jeden prostokąt O, bez realistycznego obrazu. Obok niego mogą istnieć dwa obrazy i kilka transkrypcji. Zdarzenie E może obejmować więcej niż jeden obiekt. Adnotacja może powstać znacznie później niż sam obiekt albo pierwotna etykieta. Założenie, że wszystkie te warstwy są jednym rekordem o tym samym czasie powstania, prowadzi do powielania lub zacierania historii. Odróżniamy datę przypisaną zdarzeniu, datę sporządzenia etykiety, datę przepisania jej treści i datę późniejszej korekty. To przede wszystkim porządek dokumentacyjny, nie metoda oznaczania gatunków. 

![Cztery warstwy fikcyjnego katalogu: zdarzenie, obiekt, reprezentacja, adnotacja](61_1_praktyka_okaz_i_etykieta.svg)

```mermaid
flowchart TD
 E[Zdarzenie E] --> O1[Obiekt O1]
 E --> O2[Obiekt O2]
 O1 --> R1[Obraz R1]
 O1 --> R2[Obraz R2]
 R1 --> W1[Transkrypcja W1]
 W1 --> W2[Późniejsza adnotacja W2]
```

Alternatywa: jedno zdarzenie E powiązane jest z obiektami O1 i O2. Dwie reprezentacje R1 i R2 odnoszą się do O1. Transkrypcja W1 pochodzi z R1, a adnotacja W2 uzupełnia W1. Dwie reprezentacje nie oznaczają dwóch obiektów.

## 1. Przykład rozwiązany 🧩

Fikcyjne archiwum dydaktyczne H otrzymało opisy kart H01–H05.

| Karta | Co opisuje | Związek | Czas umowny |
|---|---|---|---|
| H01 | Zd. E01 | Pole P | dzień 1 |
| H02 | Obiekt O01, kod etykiety X | E01 | dzień 1 |
| H03 | Obiekt O02, kod etykiety X | E01 | dzień 1 |
| H04 | Obraz O01, kopia R01 | O01 | dzień 30 |
| H05 | Uzupełnienie odczytu W01 | R01 | dzień 32 |

Archiwista może powiedzieć, że w modelu zapisano jedno zdarzenie, dwa obiekty i jedną reprezentację obrazową. Powstała też jedna późniejsza adnotacja. Oba obiekty mają ten sam kod etykiety X, ale nie ten sam identyfikator obiektu. Nie wolno scalić O01 i O02 wyłącznie na podstawie wspólnego X, gdyż współdzielenie kodu może odnosić się do informacji o grupie. Adnotacja z dnia 32 nie jest trzecim obiektem ani nowym zdarzeniem w polu P. 

Pytanie kontrolne brzmi: ile razy zdarzenie E01 wystąpi w tabeli po połączeniu wszystkich opisów? Może pojawiać się w kilku wierszach powiązań, lecz liczba zarejestrowanych zdarzeń nadal wynosi jedno. Nie należy jednak usuwać powiązanych wierszy jako zbędnych, jeżeli opisują odrębne obiekty lub wersje odczytu. Zapis końcowy: „Dwa obiekty przypisano temu samemu zdarzeniu. Dla O01 istnieje obraz oraz późniejsza adnotacja do jego odczytu. Kod X nie pozwala rozstrzygnąć tożsamości fizycznej obiektów O01 i O02; posiadają odrębne identyfikatory”. 

To nie jest wynik potwierdzający jakość lub pochodzenie jakiegokolwiek surowca użytkowego. Dotyczy wyłącznie identyfikatorów w modelu.

## 2. Sześć stacji pracy samodzielnej

Na podstawie danych w zadaniach wykonaj sześć niezależnych produktów. Na żadnej stacji nie potrzebujesz prawdziwych roślin, preparatów, map, lokalizacji ani zdjęć. W razie nieczytelnej informacji pozostaw brak i podaj przyczynę, zamiast wymyślać szczegół.

### A — trzy karty jednego zdarzenia

Fikcyjne archiwum A zapisuje zdarzenie E7 w dniu 4. Powiązano z nim obiekty O71 i O72, każdy opatrzony kodem grupowym G. Obraz O71A przedstawia pełną etykietę O71, a O71B jej drugą stronę. Kopia O72A przedstawia etykietę O72. Dwa lata modelowe później sporządzono W71, czyli odczyt jednego pola O71A. Opracuj tabelę liczności niepowtarzających się zdarzeń, obiektów, obrazów i późniejszych odczytów. Narysuj graf połączeń z identyfikatorami. Zaproponuj zestaw dwóch odrębnych pytań, na które odpowiada „ile obiektów?” oraz „ile reprezentacji?”. Ustal, czy obraz O71B jest drugim obiektem. Wyjaśnij dlaczego wspólny kod G nie jest wystarczającym kluczem identyfikacji. Twój wynik powinien informować o zależnościach, nie tylko o sumie wszystkich kart.

### B — trzy daty jednego opisu

Model B zawiera kartę zdarzenia E8 z datą okres 2 dzień 5. Na obiekcie O81 zachowała się etykieta spisana w okresie 2 dzień 10; jej transkrypcja powstała w okresie 6 dzień 20. Adnotacja W81 uzupełniająca nazwę umownego pola została sporządzona w okresie 9 dzień 3. Zredaguj cztery krótkie zapisy: datę zdarzenia, datę etykiety, datę transkrypcji i datę adnotacji. Następnie ustal, który moment opisuje zdanie „odnotowano X w miejscu P”. Zastanów się, jak zmieni się wniosek, gdy brakuje daty zdarzenia, a pozostaje tylko data transkrypcji. Zbuduj oś czasu, na której nie utożsamisz kolejności opracowania danych z kolejnością zdarzeń. Podaj przykład błędnego podpisu tabeli, który automatycznie przypisuje wszystkim odczytom datę ostatniej adnotacji.

### C — lokalizacja i precyzja interpretacji

Na fikcyjnej karcie C1 widnieje tekst „północna część pola Q”, bez dokładniejszego punktu. Na karcie C2 znajduje się interpretacja „obszar Q, część N”; nie odnotowano, kto ją opracował. C3 to przepisana później lista zawierająca symbol Q-N-03, ale nie ma powiązania z oryginalnym polem. C4 zawiera wpis „fragment mapy zaginął”. Zadanie: zaproponuj osobne kolumny zapisu źródłowego, interpretacji, podstawy interpretacji i ograniczenia dokładności. Ustal, czy można postawić znak równości między tekstem C1 a precyzyjnym kodem C3. Wypisz informacje, które należałoby znać, aby ocenić zasadność jego powiązania. Nie próbuj wyszukiwać ani rekonstruować faktycznych współrzędnych. Napisz alternatywny zapis, który uczciwie zachowuje opis tekstowy bez nadawania mu sztucznej dokładności.

### D — odczyt, rozbieżność i adnotacja

Papierowa etykieta D ma nieczytelne środkowe pole. Transkrybent T1 zapisał „Q?2”, wyraźnie oznaczając niepewny znak. Transkrybent T2 wprowadził „QA2” na podstawie tej samej kopii, ale bez dopisku o niepewności. Redaktor R3 zacytował T2 w wykazie i nadał mu nowy numer, zaś R4 wskazał, że obie transkrypcje pochodzą z jednego obrazu. Zaproponuj tabelę zachowującą wszystkie wersje, wraz z identyfikatorem wspólnego źródła. Wskaż, czy pojawienie się „QA2” w dwóch dokumentach stanowi dwa niezależne potwierdzenia. Ustal, co wolno opublikować w szkolnym opisie stanu zapisu, gdy sam nieczytelny znak pozostaje niepewny. Nie wprowadzaj nowego odczytu, którego nie ma w danych. Wyjaśnij różnicę między odnotowaniem hipotezy a potwierdzoną transkrypcją.

### E — zakres nazwy i relacja z innym dokumentem

Model E zawiera dokument archiwalny O91 opatrzony umowną nazwą „X”. Raport szkolny J opisuje kartę „X” i powołuje się na O91, ale nie zawiera identyfikatora obiektu reprezentowanego w raporcie. Drugi raport K zawiera jednoznaczne powiązanie ze źródłem O91 oraz opis tego, które pole etykiety zostało wykorzystane. Trzeci raport L nosi ten sam nagłówek „X”, lecz nie wskazuje żadnego źródła. Zestaw trzy poziomy powiązania: wspólna etykieta; zacytowane konkretne źródło bez pełnej identyfikacji przedstawianego obiektu; powiązane źródło i zakres wykorzystania. Ustal granice wniosków dla J, K oraz L. Zapisz przykładowy opis J i K, który nie twierdzi, że inne właściwości, funkcje lub jakość jakiegokolwiek materiału użytkowego zostały potwierdzone. 

### F — wersje i zaniechania

W katalogu F pierwsze zestawienie obejmuje O1, O2, O3 i ich opisy. Druga wersja dodaje nowy odczyt O2, ale omyłkowo pomija O3. Trzecia przywraca O3, zachowuje nowy odczyt O2 i oznacza go jako późniejszą adnotację, nie zmianę zdarzenia. W opisie drugiej wersji redaktor napisał „zwiększono liczbę rekordów”, ponieważ przy O2 widniały dwa wiersze. Ustal liczbę unikalnych obiektów oraz związaną z nimi zmianę w każdej wersji. Napisz uwagę o regresji zakresu, gdy pomijano O3. Zaproponuj komunikat dla dalszej recenzji katalogu, który ocenia tylko kompletność zapisanych w modelu identyfikatorów i zachowanie ścieżki źródłowej. Podaj, czego nie wolno wnioskować o rzeczywistych okazach, ich pochodzeniu lub wykorzystaniu z tego ćwiczenia. 

## 3. Zadanie interaktywne

[H5P: cztery warstwy katalogu](../h5p/61_1_praktyka_okaz_i_etykieta.h5p) — cztery punkty odkrywania, cztery fazy, autorska animacja bez dźwięku i trzy pytania z feedbackiem. Uczestnik odsłania zdarzenie, obiekty, reprezentacje, późniejsze adnotacje. Alternatywa tekstowa: E1 wiąże O1 i O2. O1 ma obrazy R1 i R2. W1 opisuje pole R1, a późniejsza W2 uzupełnia W1. Pojawienie się drugiego obrazu nie tworzy drugiego obiektu, a data adnotacji nie zastępuje daty zdarzenia. Pytania: ile obiektów? Czy R2 jest osobnym obiektem? Czy W2 zmienia datę E1? Odpowiedzi: dwa; nie przy takim powiązaniu; nie. Pakiet sprawdzono statycznie, nie zaimportowano ani nie uruchomiono go w Moodle.

[Klucz z pełnym uzasadnieniem](61_1_praktyka_okaz_i_etykieta_klucz.md) • [12 pytań samosprawdzenia](61_1_praktyka_okaz_i_etykieta_samosprawdzenie.md)

## 4. Źródła i materiały audiowizualne

- [TDWG, Darwin Core Data Package Quick Reference Guide](https://dwc.tdwg.org/dwc-dp/qrg/) — międzynarodowy standard pojęć, angielski.
- [GBIF, Guide for publishing biological survey and monitoring data](https://docs.gbif.org/guide-publishing-survey-data/en/) oraz [Data quality requirements – Occurrence datasets](https://www.gbif.org/data-quality-requirements-occurrences) — źródło rozróżnienia rekordów i ich podstawy; międzynarodowe, angielski.
- [Royal Botanic Gardens Kew, What's in a collection? The Herbarium at Kew](https://www.kew.org/read-and-watch/herbarium-collection) — kontekst kolekcji i etykiet, Wielka Brytania, angielski.
- [Jacek Wajer i Isabelle Charmantier, Decoding the Linnaean Herbarium, Linnean Society](https://www.youtube.com/watch?v=CoAXpTkJZ9g), 23.09.2026, angielski, Wielka Brytania; znaczenie historycznych adnotacji.
- [David Goyder, Data from recently digitised historic herbarium needs specialist cleaning before it becomes usable, NatSCA](https://www.youtube.com/watch?v=xUzt8xBQhz8), 30.06.2026, angielski, UK oraz kontekst geograficzny Angoli; krytyka niepewnego przypisywania miejsca.
- [Cambridge University Herbarium, The Great British Elm Hunt – Cambridge University Herbarium Hack](https://www.youtube.com/watch?v=x6p_o6KcdFE), 20.03.2023, angielski, UK; transkrypcja i oznaczanie nieczytelnych informacji, jedynie kontekst dokumentacyjny, nie uczestnictwo w zewnętrznym projekcie.

Publiczne linki, autorstwo i opis dostępne 26.12.2026. Pełnego odtworzenia ani licencji na reprodukcję nie potwierdzono — żadnych materiałów nie skopiowano. Rycina jest oryginalna. To edukacyjne źródła katalogowania, nie wskazówki do określania lub pozyskiwania roślin użytkowych.

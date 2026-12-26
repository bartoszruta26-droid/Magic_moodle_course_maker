# 6.9. Mukowiscydoza — zadanie oceniane: tożsamość wariantu, zakres twierdzenia, historia źródeł

> 🔒 Pracownia dokumentacyjna. Wszystkie karty, identyfikatory, znaki, daty D1–D8, nazwy katalogów i wypowiedzi poniżej są stworzone wyłącznie do nauki rozumienia informacji. Nie reprezentują genotypów, sekwencji biologicznych, wyników laboratoryjnych ani rzeczywistych osób. Nie wykonujemy żadnych oznaczeń, nie klasyfikujemy wariantów klinicznych, nie wybieramy leczenia i nie prognozujemy zdrowia. Nie wpisuj własnych lub cudzych danych do serwisów źródłowych.

## 1. Cel i organizacja

W module 6.9 poznajesz znaczenie informacji o CFTR w kontekście mukowiscydozy. W tej pracowni ocenimy, czy potrafisz czytać strukturę wiedzy publikowanej w katalogach genetycznych bez zamiany pojedynczej etykiety w rozpoznanie. W rzeczywistej genetyce molekularnej istotne jest odróżnienie opisu zmiany w konkretnym odniesieniu od twierdzenia o jej znaczeniu. Równie ważne jest rozpoznawanie, na czyją rzecz i w odniesieniu do jakiego zjawiska sformułowano twierdzenie. To zadanie uczy porządkowania dokumentów, nie analizy medycznej.

Dostajesz fikcyjny zbiór stron w segregatorze szkoleniowym. Pracujesz jako redaktor materiału dydaktycznego, a nie członek zespołu klinicznego. Właściwym produktem będzie uporządkowana karta porównawcza wraz z wyjaśnieniem jej ograniczeń. Wykonaj cztery stacje. W każdej są trzy elementy podlegające ocenie, po jednym punkcie za element. Wynik maksymalny to 12 punktów. Bank 12 pytań służy powtórzeniu i jest oceniany osobno. Na początku przeczytaj przykład rozwiązany, lecz nie zaglądaj do klucza prowadzącego przed oddaniem własnego arkusza.

## 2. Wiedza potrzebna do zadania

### 2.1. Obiekt, twierdzenie i stan wiedzy

Gen jest jednostką informacji biologicznej, a wariant opisuje zmianę względem określonej sekwencji odniesienia. W zapisie naukowym różne poziomy opisu mogą dotyczyć DNA, transkryptu albo białka. Poziomy te są ze sobą powiązane, ale ich etykiety nie są wymienne. Taka sama liczba lub podobny ciąg znaków w dwóch układach odniesienia nie daje jeszcze pewności tożsamości opisywanego obiektu. Nie jest też prawdą, że różne nazwy zawsze oznaczają różne warianty. Rozstrzygnięcie wymaga udokumentowanej relacji, a w tej pracowni relację otrzymasz na gotowej karcie pochodzenia.

Baza ClinVar opisuje warstwy informacji: nadesłane twierdzenie, agregację dotyczącą wariantu oraz agregację dotyczącą pary wariant–stan. W realnej bazie są to odpowiednio typy rekordów SCV, VCV i RCV. Tutaj używamy zupełnie innych, fikcyjnych skrótów S, O i P. Rekord S reprezentuje jedną przesłaną wypowiedź źródłową, O zbiór informacji o obiekcie, P zbiór informacji odnoszących się do obiektu i wskazanego pytania. Nie kopiujemy identyfikatorów ani klasyfikacji z prawdziwej bazy. Uczymy się czytać, co właściwie zostało zestawione.

Twierdzenie o tym samym obiekcie może mieć inny zakres, gdy dotyczy innego pytania. Nie wolno automatycznie rozpatrywać dwóch różnych zakresów jako sprzecznych odpowiedzi na jedno pytanie. Odmienne twierdzenia o tym samym obiekcie i w tym samym zakresie można określić jako rozbieżne, o ile zakres i tożsamość obiektu faktycznie są ustalone. Opis rozbieżności nie musi jej rozstrzygać. Zachowanie źródeł jest tutaj znacznie ważniejsze niż wybór jednej odpowiedzi.

Status przeglądu dokumentuje, kto i w jakim trybie oceniał twierdzenie oraz jaką jawność i zgodność wykazuje zestaw informacji. Nie oznacza sam w sobie prawdopodobieństwa konkretnego przebiegu choroby ani siły efektu biologicznego. Liczba wyświetlanych kart także nie jest liczbą niezależnych obserwacji. Trzy kopie jednego dokumentu w trzech folderach nie zastępują trzech odrębnych źródeł. Szczególnie ważna jest data dokonania oceny, która może różnić się od daty opublikowania, pobrania kopii lub uwzględnienia wpisu w zestawieniu.

### 2.2. Autorska mapa pojęć

```mermaid
flowchart LR
 A["Karta Alfa: identyfikator + odniesienie"] --> B["Warstwa 1: obiekt"]
 B --> C["Warstwa 2: zakres twierdzenia"]
 C --> D["Warstwa 3: źródło + wersja"]
 D --> E{"Czy zakresy i obiekty odpowiadają sobie?"}
 E -->|Tak| F["Zestaw twierdzenia, zachowaj źródła"]
 E -->|Nie lub brak danych| G["Zapisz różnicę / nieustalone"]
 F --> H["Notatka edukacyjna, nie wniosek kliniczny"]
 G --> H
```

**Podpis i alt:** autorski schemat dydaktyczny. Od karty obiektu przechodzimy kolejno do zakresu twierdzenia oraz jego źródła i wersji. Jeśli oba obiekty i oba pytania są zgodne, zestawiamy wypowiedzi przy zachowaniu atrybucji. Jeśli nie, odnotowujemy różnicę lub brak informacji. Obie drogi kończą się notatką edukacyjną, nigdy oceną medyczną. Diagram nie przedstawia obrazu biologicznego ani reguły diagnostycznej.

### 2.3. Rozwiązany przykład przed pracą

Karta W1 opisuje modelowy obiekt pod nazwą Koral-5 w odniesieniu U1. Karta W2 opisuje Koral-8 w odniesieniu U2. Dodatkowy dokument M1 poświadcza w tym wymyślonym świecie, że dokładnie te dwie nazwy wskazują ten sam obiekt O-11. Na obu kartach zapisano pytanie Q-A. Wypowiedź Z1 mówi „opis kompletny”, Z2 mówi „opis niekompletny”. Autorzy są różni. Obie wypowiedzi mają ten sam dzień opracowania, są aktywne i nie stanowią kopii.

Poprawna notatka brzmi: „Na podstawie M1 oba opisy odnoszą się do O-11. Z1 i Z2 są odrębnymi twierdzeniami o kompletności opisu Q-A, które różnią się odpowiedzią. Zachowano obie wypowiedzi bez decyzji, która jest prawidłowa”. To najlepszy zapis, ponieważ wskazuje, skąd znamy tożsamość, zachowuje zakres porównania i nie utożsamia kompletności opisu z prawdziwością zmiany biologicznej. Gdyby M1 zabrakło, nie można byłoby automatycznie napisać nawet o rozbieżności: nie wiadomo, czy obie karty dotyczą tego samego obiektu. Gdyby Z2 dotyczyła pytania Q-B, zmieniłby się przedmiot porównania mimo zgodnego identyfikatora obiektu.

## 3. Stacje praktyczne 🧩

### Stacja A. Dwie nazwy, jeden obiekt?

Pracujesz nad trzema tablicami wystawy o strukturze katalogu. Zapis „odniesienie” oznacza tu wersję abstrakcyjnego schematu oznaczeń, a nie prawdziwy genom. W bibliotece są cztery karty i jeden rejestr mapowania.

| Karta | Nazwa | Odniesienie | Ujawnione źródło |
|---|---|---|---|
| A1 | Piasek-7 | T1 | S-A |
| A2 | Piasek-7 | T2 | S-B |
| A3 | Skała-9 | T2 | S-C |
| A4 | Skała-9 | T3 | S-D |

Rejestr M2 poświadcza relację pomiędzy dokładnie parą Piasek-7/T1 oraz Skała-9/T2; obie należą do obiektu O-K. Nie zawiera żadnych informacji o pozostałych nazwach. Dodatkowa notatka odbiorcy brzmi: „Są tylko dwie nazwy, więc wystarczą dwa obiekty”. Redaktor wystawy chciałby połączyć po dwie karty według nazwy, aby zmniejszyć liczbę wierszy. Cel pracy jest odwrotny: zbuduj zestawienie wierne dokumentacji, niekoniecznie najkrótsze.

1. Wskaż jedyną parę, której tożsamość jest potwierdzona, i zapisz dowód wraz z odniesieniami. 
2. Podaj status relacji A1–A2 i A3–A4. Wyjaśnij, dlaczego samo podobieństwo nazwy nie wystarcza do połączenia. Nie używaj określenia „różne obiekty” tam, gdzie brakuje dowodu.
3. Napisz podpis do tablicy, który oddziela liczbę kart od liczby poznanych obiektów. Uwzględnij, że status dwóch kart pozostaje nieustalony.

### Stacja B. Pytanie jest częścią twierdzenia

W następnym segregatorze potwierdzono, że wszystkie poniższe zapisy odnoszą się do fikcyjnego O-12. Wprowadzono dwa pytania: Q-K, czyli opis kompletności karty, i Q-J, czyli opis jawności pochodzenia karty. Wyłącznie dla potrzeb tego modelu symbole „+” i „−” oznaczają odpowiednio „tak” oraz „nie” w odniesieniu do konkretnego pytania, a nie znaczenie biologiczne. Pusty zakres to brak danych, nie trzecie pytanie.

| Wypowiedź | Obiekt | Pytanie | Odpowiedź | Autor |
|---|---|---|---|---|
| S1 | O-12 | Q-K | + | Atlas |
| S2 | O-12 | Q-K | − | Most |
| S3 | O-12 | Q-J | + | Most |
| S4 | O-12 | brak zapisu | − | Las |
| S5 | O-12 | Q-J | + | Zorza |

Każdy wiersz to aktualne, odrębne twierdzenie w modelu. Nie ma informacji, aby którykolwiek autor pełnił szczególną rolę ekspercką. Odbiorca zaproponował ogólną liczbę „trzy głosy na tak, dwa na nie”, a następnie chciał nadać całemu obiektowi znak „+”. Taki skrót jest nieuzasadniony, bo połączył odpowiedzi na różne pytania wraz z nieokreślonym zakresem. 

1. Sporządź dwa rekordy P: O-12/Q-K i O-12/Q-J. Przypisz do nich właściwe numery wypowiedzi; zapis S4 pozostaw poza nimi, wyjaśniając przyczynę.
2. Dla każdej pary P opisz zgodność lub rozbieżność odpowiedzi. Zamiast uśredniania znaków podaj, kto je wprowadził oraz czy dotyczą tego samego pytania.
3. Opracuj wiadomość do redaktora zawierającą nie więcej niż trzy zdania. Powinna wyjaśniać, dlaczego łączny bilans nie jest rozstrzygnięciem żadnego z obu pytań, oraz jak zachować S4.

### Stacja C. Czas publikacji, czas oceny i kopiowanie

W trzeciej stacji obiekt O-15 oraz pytanie Q-K zostały potwierdzone dla wszystkich wpisów. Dostajesz eksport z katalogu, który wyświetla wszystkie kopie w historii, nie tylko bieżące wypowiedzi. W tym ćwiczeniu nie interpretujemy „kompletności” medycznie. Wypowiedzi opisują wyłącznie sztuczne karty szkoleniowe.

| Wiersz | Źródło i wersja | Dzień oceny | Dzień publikacji | Odpowiedź | Status w eksportowanej historii |
|---|---|---|---|---|---|
| C1 | R-A v1 | D1 | D2 | + | zastąpiony |
| C2 | R-A v2 | D4 | D5 | − | aktualny |
| C3 | R-A v2 | D4 | D7 | − | kopia C2 umieszczona w folderze B |
| C4 | R-B v1 | D3 | D8 | + | aktualny |
| C5 | R-C v1 | brak | D6 | − | aktualny |

Dni D1–D8 są uporządkowane w czasie. Każdy autor ma własny identyfikator R. Dzień publikacji w C3 oznacza umieszczenie kopii w kolejnym folderze. Nie jest ponowną oceną. Przy R-C wiadomo, że wpis jest aktualny w zestawieniu, ale nie wiadomo, kiedy autor dokonał oceny. Nie próbujemy uzupełniać tej luki datą publikacji.

1. Podaj liczbę wierszy przed i po usunięciu z bieżącego zestawienia dokumentów zastąpionych i kopii. Wymień pozostające aktualne rekordy. Zachowaj C1 i C3 w historii z odpowiednimi opisami; niczego nie niszcz.
2. Wskaż najpóźniejszy znany dzień oceny i odrębnie najpóźniejszy dzień publikacji w bieżącym zestawieniu. Opisz, dlaczego nie wolno stwierdzić, że wszystkie oceny są uszeregowane czasowo.
3. Wytłumacz, co mówi rozbieżność bieżących twierdzeń na karcie Q-K, a czego nie mówi. Uwzględnij, że nie ma podstawy do wyboru „wygrywającego” autora według najnowszej daty publikacji.

### Stacja D. Status przeglądu nie jest wynikiem biologicznym

Ostatnia karta ma dwa oddzielne panele. Panel I przedstawia metadane przeglądu, panel II określa zakres twierdzeń. Użyto sztucznych opisów „jawne uzasadnienie”, „zestawienie kilku wypowiedzi” oraz „przegląd zespołowy”. Nie są to oznaczenia rzeczywistego systemu ClinVar ani jego gwiazdki.

| Panel | Obiekt | Pytanie | Informacja o przeglądzie | Treść |
|---|---|---|---|---|
| D1 | O-20 | Q-J | przegląd zespołowy; dzień oceny D4 | + |
| D2 | O-20 | Q-K | jawne uzasadnienie; dzień oceny D5 | − |
| D3 | O-21 | Q-J | zestawienie kilku wypowiedzi; niejawne szczegóły | + |

Projektant infografiki zamierza ustawić karty od „najlepszej” do „najgorszej” według obrazka symbolizującego przegląd, a potem dodać podpis „O-20 bezpieczny, O-21 niebezpieczny”. Zespół szkoleniowy nie posiada żadnych danych biologicznych ani o osobach. Nawet przy dostępie do prawdziwego katalogu zakres jego twierdzeń nie jest tożsamy z informacją o konkretnej osobie.

1. Opisz osobno, co wiadomo o treści D1 i D2, i co o sposobie przeglądu. Zwróć uwagę, że są to dwa różne pytania o ten sam obiekt.
2. Porównaj D1 i D3. Wyjaśnij, czy zgodny znak „+” przy Q-J potwierdza tożsamość obiektów lub jakościową równoważność przeglądu.
3. Zastąp błędny podpis dwuzdaniową notatką o zakresie informacji. Użyj neutralnego języka bez etykiet dotyczących medycznego bezpieczeństwa, stanu zdrowia lub rokowania.

## 4. Produkt do oddania

Cztery tabele lub listy z odpowiedziami oznaczonymi A1–D3 oraz końcowa notatka. Wszystkie odpowiedzi mają mieć uzasadnienie odsyłające do podanej karty. Skróty „BD” (brak danych) oraz „NU” (nieustalona relacja) możesz zastosować zamiast pustego pola, jeśli wyjaśnisz ich znaczenie. Nie przesyłaj zrzutów prawdziwych baz ani danych osób. Jeśli korzystasz z czytnika ekranu, odpowiedź tekstowa zamiast tabeli jest w pełni równoważna. 

## 5. Materiały do krytycznego czytania 📚

- [NCBI: struktura i zakres ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/intro/) oraz [identyfikatory rekordów](https://www.ncbi.nlm.nih.gov/clinvar/docs/identifiers/). Oficjalna dokumentacja amerykańskiego repozytorium wiedzy. Czytaj o organizacji informacji, nie wyszukuj danych osobowych.
- [NCBI: status przeglądu](https://www.ncbi.nlm.nih.gov/clinvar/docs/review_status/) oraz [pochodzenie klasyfikacji](https://www.ncbi.nlm.nih.gov/clinvar/docs/clinsig/). Rozdziel metadane od treści wypowiedzi. Dokumentacja sama wyjaśnia, że agregacja wypowiedzi nie stanowi niezależnej klasyfikacji wykonanej przez NCBI.
- [CFTR2](https://www.cftr2.org/) — międzynarodowy projekt badający związki wariantów CFTR z mukowiscydozą. Zapoznaj się z zakresem i ograniczeniami strony powitalnej, która zastrzega brak przeznaczenia do indywidualnych rozpoznań, przewidywania przebiegu oraz porad medycznych.
- [Cystic Fibrosis Foundation, Find Out More About Your Mutations](https://www.cff.org/intro-cf/find-out-more-about-your-mutations). Informacja fundacji o roli wyspecjalizowanego katalogu; uzupełnienie kontekstu, nie samodzielny algorytm interpretacji.

### Trzy materiały multimedialne, dodatkowe

| Tytuł i odnośnik | Autor, data, język | Pytanie do refleksji |
|---|---|---|
| [Variant nomenclature: Standard Practice and Common Glitches](https://www.youtube.com/watch?v=3gRxD3L3jLk) | ClinGen Resource, George Riley (NCBI), 09.09.2022, EN, YouTube | Po co odróżniać nazwę i odniesienie? |
| [GenomeConnect and ClinVar Webinar](https://www.youtube.com/watch?v=Pty0vW9CkEE) | ClinGen Resource, Melissa Landrum (ClinVar), 17.10.2024, EN, YouTube | Co oznacza pochodzenie wpisu od nadawcy? |
| [Variant pages — Open Targets informatics tools](https://www.ebi.ac.uk/training/online/courses/open-targets-quick-tour/deep-dive-into-common-disease-genetics-data-gwas-and-qtl-studies/variant-pages/) | EMBL-EBI, Europa, nagranie 23.04.2025, EN, wideo w kursie online | Jak rozpoznać, że widok łączy dane z różnych źródeł? |

Zweryfikowano publiczne tytuły, odnośniki i metadane opisów 26.12.2026; nagrań nie odtwarzano w tej sesji, licencji do kopiowania ani napisów nie potwierdzono. Odnośniki są dobrowolne, bez osadzania, pobierania lub odtwarzania w zadaniu. Tekst i tabele w niniejszym materiale stanowią pełnowartościowe zastępstwo. Informacje z filmów nie są podstawą oceny medycznej.

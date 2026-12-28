# 2.5.6. Przechowywanie i archiwizacja

*Rozdział szczegółowy (podrozdział) tematu 2.5 — Dokumentacja związana z wykonywaniem zadań zawodowych*

## Dlaczego to ważne

Zagadnienie realizuje podstawę programową kwalifikacji MED.10 „Wykonywanie masaży”: łączy znajomość anatomii i fizjologii z metodyką postępowania i etyką zawodową. Ćwicz je systematycznie: demonstracja instruktora → praca w parach → autorefleksja wg check-listy (Załącznik F) → powtórka w rytmie 1/3/7/21 dnia.

## Istota zagadnienia — dokument, jego kontekst i miejsce

🗃️ **Zakres dydaktyczny:** papierowy model fikcyjnych archiwów wystaw. Nie pracujemy na dokumentacji medycznej, danych osób, oryginałach rzeczywistych dokumentów ani systemach informatycznych. Nie ustalamy okresu przechowywania, zasad niszczenia, udostępniania, obowiązków prawnych, wymogów ochrony danych ani postępowania zawodowego. Przykłady nie są zaleceniami organizacyjnymi dla placówek. Niniejszy temat dotyczy rozumienia opisu archiwalnego, a nie prawidłowości realnych archiwów. Wstęp ogólny pozostaje częścią kursu; poniższy wariant ćwiczymy wyłącznie na papierze.

Dlaczego przechowywanie nie wystarcza do rozumienia dokumentu? Wyobraź sobie, że dwie karty mają identyczny tytuł „Koło”. Pierwsza pochodzi z materiałów wystawy Szkic, druga z materiałów wystawy Linia. Jeśli wszystkie karty uporządkujemy alfabetycznie, oba tytuły znajdą się obok siebie. To może być wygodne dla jednego wyszukania, ale sąsiedztwo nie dowodzi wspólnego pochodzenia. Przeciwnie, obie karty mogły powstać dla odrębnych celów. W opisie można uwzględnić zarówno wspólny temat, jak i niezmienny kontekst każdej jednostki.

Międzynarodowa Rada Archiwów opracowała standard ISAD(G), wydanie drugie z 2000 roku. Jego część dotycząca opisu wielopoziomowego wyodrębnia kilka zasad: przechodzenie od opisu całości do jej części, umieszczanie informacji na właściwym poziomie, wiązanie opisów oraz unikanie zbędnego powtarzania. Zasady służą przedstawieniu związku jednostki z większym zespołem. Nie mówią, że każde archiwum ma zawsze tę samą liczbę poziomów. Inny model ICA, Records in Contexts Conceptual Model 1.0 z 2023 roku, ukazuje możliwość bardziej złożonych relacji między dokumentami, twórcami i kontekstem. Nasz uproszczony model czterech pól nie jest wdrożeniem pełnego standardu. Ma nauczyć różnicy pomiędzy klasyfikacją archiwalną i widokiem wyszukiwawczym.

Historyczne opracowania amerykańskich National Archives odnoszą się do zasad proweniencji i poszanowania dawnego porządku dokumentów. Zasada proweniencji pozwala zachować informację o kontekście powstania. Porządek pierwotny, jeżeli jest rozpoznany i możliwy do opisania, może być nośnikiem informacji o relacjach. Nie należy go wymyślać na podstawie obecnego układu półki. Nie wnioskujemy też, że każdego archiwistę obowiązuje identyczny sposób opisu. W ćwiczeniach wszystkie zasady są wydrukowane przy kartach, więc nie potrzebujemy zewnętrznych rozstrzygnięć.

### Cztery pola opisu papierowego

| Pole | Co opisuje | Przykład umowny |
|---|---|---|
| Z — zespół | większa całość powstała w ramach jednego fikcyjnego przedsięwzięcia | Szkic |
| S — seria | wyodrębniona część całości, związana z zadanym rodzajem materiału lub funkcją | projekty |
| J — jednostka | określony artefakt lub grupa na poziomie zdefiniowanym w modelu | karta P02 |
| P — położenie | aktualna lokalizacja fizyczna w papierowej tabeli | półka K2 |

Oznaczenia Z/S/J/P są autorskie. Nie reprezentują listy obowiązkowych elementów ISAD(G), formatu sygnatury rzeczywistej ani normy dokumentacji zawodowej. Do ćwiczeń dokładamy osobny widok W, czyli alfabetyczny lub tematyczny indeks. W tym widoku mogą pojawiać się odwołania do jednostek z różnych zespołów. Indeks nie jest kolejnym poziomem hierarchii Z → S → J. Jest alternatywną reprezentacją odsyłaczy.

W naszym modelu położenie P1 może wskazywać dwa artefakty należące do różnych zespołów. Z tego nie wynika, że zmieniły one przynależność archiwalną. W przypadku aktualizacji tabeli położeń, na przykład zmiany K1 na K2, opis Z/S/J pozostaje taki sam, o ile nie podano nowych danych o przynależności. Przeniesienie symbolu w tabeli jest zmianą modelu lokalizacji, nie rekonstrukcją historii.

Należy rozdzielić także nazwę serii od jej funkcji. Dwie wystawy mogą posiadać serię „Projekty”; nie oznacza to, że jest to jedna wspólna seria. W fikcyjnym modelu pełny identyfikator zawiera odniesienie do zespołu. Zapis „Projekty, P02” w widoku W może być niejednoznaczny. Zapis „Szkic/Projekty/P02” wskazuje jeden artefakt w zadanej tabeli. Nazwa ta jest przykładową konwencją, a nie zaleceniem dotyczącym realnych identyfikatorów.

### Mapa relacji i widoków

![Autorski schemat dwóch zespołów, dwóch serii o tej samej nazwie, odsyłaczy do jednostek i niezależnej tabeli położenia.](../assets/2_5_6_zespol_seria_jednostka_polozenie.svg)

*Rysunek 1. Cztery pola fikcyjnego opisu. Odsyłacz w indeksie nie tworzy nowej jednostki archiwalnej; oznaczenie półki nie określa proweniencji. Własny diagram, bez dokumentów lub obrazów rzeczywistych.*

```mermaid
flowchart TD
    Z1["🗂️ Z: Szkic"] --> S1["S: Projekty"]
    Z2["🗂️ Z: Linia"] --> S2["S: Projekty"]
    S1 --> J1["J: P02"]
    S2 --> J2["J: P02"]
    W["🔎 Widok W: Koło"] -. "odsyłacz" .-> J1
    W -. "odsyłacz" .-> J2
    J1 -. "lokalizacja" .-> P["P: K2"]
    J2 -. "lokalizacja" .-> P
```

**Tekst alternatywny Mermaid:** dwa odrębne zespoły Szkic i Linia zawierają po serii Projekty i jednostce P02. Oba artefakty mogą mieć jeden tytuł i jedno oznaczenie półki K2. Widok wyszukiwawczy Koło odsyła do obu, lecz nie łączy ich w nową serię. Przerywane strzałki wyrażają odsyłacz lub lokalizację, ciągłe wyrażają hierarchię. Nie są czynnościami fizycznymi.

## Przykład rozwiązany krok po kroku

W wymyślonym muzeum papierowym znajdują się dwa zespoły: Szkic oraz Linia. Zawierają następujące symbole kart, przypisania i umowne pozycje w spisie. Wszystkie tytuły są nazwami wymyślonych figur.

| Zespół | Seria | Jednostka | Tytuł | Oznaczenie półki |
|---|---|---|---|---|
| Szkic | Projekty | P01 | Trójkąt | K1 |
| Szkic | Projekty | P02 | Koło | K2 |
| Szkic | Opisy | O01 | Kwadrat | K1 |
| Linia | Projekty | P01 | Kwadrat | K2 |
| Linia | Projekty | P02 | Koło | K2 |
| Linia | Opisy | O01 | Trójkąt | K3 |

Najpierw odczytujemy z tabeli hierarchię. Zespół Szkic ma dwie serie: Projekty z P01 i P02 oraz Opisy z O01. Zespół Linia ma serie o identycznych nazwach i identyfikatorach lokalnych, ale tworzy odrębną całość. Zapis „Projekty/P02” nie wystarcza, aby jednoznacznie wskazać kartę, bo pasuje do obu zespołów. Pełny identyfikator modelowy Szkic/Projekty/P02 wskazuje kartę Koło z oznaczeniem K2. To sama konwencja zadania, a nie technika numerowania dokumentacji.

Następnie budujemy widok tematyczny: Koło odsyła do Szkic/Projekty/P02 oraz Linia/Projekty/P02; Kwadrat do Szkic/Opisy/O01 oraz Linia/Projekty/P01; Trójkąt do Szkic/Projekty/P01 oraz Linia/Opisy/O01. Nowy widok ma trzy nagłówki tematyczne, ale nie są to trzy nowe serie archiwalne. Zespół i seria każdego artefaktu pozostają w tabeli pierwotnej. Widok W jest pomocą w wyszukiwaniu, nie opisem nowej proweniencji.

Sprawdźmy półkę K2. Znajdują się na niej trzy oznaczenia: Szkic/Projekty/P02, Linia/Projekty/P01 oraz Linia/Projekty/P02. Czy półka K2 to nowa seria zestawu? Nie. Oznaczenie dotyczy położenia, które może łączyć materiały odrębnych zespołów. Z tej samej przyczyny wspólny temat Koło nie przesądza o wspólnej serii. Jeśli hipotetycznie w tabeli zmienimy półkę Szkic/Projekty/P02 z K2 na K3, pełny identyfikator i indeks pozostaną niezmienione. Zmiana dotyczy tylko P, chyba że podano jeszcze odrębną zmianę kontekstu.

Ostatni problem to porządek pierwotny. W modelu na arkuszu pochodzenia Szkic/Projekty zapisano kolejność P02 → P01. W arkuszu dla Linia/Projekty nie ma informacji o pierwotnej kolejności. Alfabetyczny widok indeksu nie pozwala uzupełnić drugiego braku, a numery P01 i P02 nie są dowodem kolejności. Oznaczamy dawny porządek Linii jako nieustalony. Dla Szkicu można podać kolejność pierwotną zgodnie z dostarczonym arkuszem, a niezależnie od niej uporządkować widok W alfabetycznie.

## 🧩 Praktyka samodzielna — pięć stacji

Czas: 135 minut razem z omówieniem przykładu i klucza, w tym 105 minut pracy własnej. Są to orientacyjne ramy warsztatu, nie warunki rzeczywistego egzaminu. Potrzebne są tylko wydrukowane tabele i ołówek. Każda stacja dotyczy innej umiejętności interpretacji.

### Stacja A — dwa zespoły, powtarzające się nazwy (20 minut)

Fikcyjna wystawa Bryła i fikcyjna wystawa Punkt mają identyczną nazwę serii Szkice oraz lokalne symbole 1 i 2. Bryła/Szkice/1 ma tytuł Sfera, półkę R1. Bryła/Szkice/2 ma tytuł Stożek, półkę R2. Punkt/Szkice/1 ma tytuł Stożek, półkę R1. Punkt/Szkice/2 ma tytuł Sfera, półkę R3. Ponadto Bryła/Listy/1 ma tytuł Sfera, półkę R3.

Narysuj hierarchię obu zespołów. Dla artefaktu Bryła/Listy/1 podkreśl oddzielnie zespół, serię, jednostkę i położenie. Ustal wszystkie możliwe odniesienia do zapisu „Szkice/1”. Czy sam tytuł Stożek może zastąpić pełny identyfikator? Uzupełnij tabelę odsyłaczy dla Sfery i Stożka. Następnie zaproponuj krótkie zdanie opisujące, co indeks pozwala znaleźć, a czego nie zmienia.

**Wytwór:** dwie hierarchie, rozpisane cztery pola jednej karty oraz dwie listy odsyłaczy. Nie wymyślaj dodatkowych poziomów ani nowych identyfikatorów, których nie przewidziano w zadaniu.

### Stacja B — zmiana miejsca, nie zmiana kontekstu (20 minut)

Oto dwie wersje tabeli położenia:

| Jednostka | Wersja A | Wersja B |
|---|---|---|
| Bryła/Szkice/1 | R1 | R3 |
| Bryła/Szkice/2 | R2 | R2 |
| Punkt/Szkice/1 | R1 | R2 |
| Punkt/Szkice/2 | R3 | R1 |
| Bryła/Listy/1 | R3 | R3 |

Przeanalizuj każdą różnicę w położeniu. Ustal, czy zmienił się zespół, nazwa serii lub jednostka. Następnie zapisz widok położenia R3 osobno dla wersji A i B, zachowując pełne identyfikatory. Wskaż kartę, która jest opisana przy półce R3 w obu wersjach. Czy taki fakt dowodzi, że fizyczny artefakt nie został w ogóle przemieszczony pomiędzy momentami sporządzenia tabel? Zadanie dotyczy wyłącznie dwóch zapisów.

**Wytwór:** tabela zmian P z niezmiennymi Z/S/J i zdanie o granicy wnioskowania. Nie twórz relacji przypadkowych od sąsiedztwa na półce; nie wyobrażaj sobie fizycznego przemieszczania rzeczywistych materiałów.

### Stacja C — pierwotny porządek a nowy indeks (25 minut)

Arkusz C1, oznaczony jako dokument modelowego pochodzenia, zawiera dla Bryła/Szkice porządek 2,1. Arkusz C2 stwierdza, że w Punkt/Szkice występują 1 i 2, lecz nie podaje ich kolejności. Widok W pokazuje wszystkie karty alfabetycznie według tytułów, przy remisie według nazwy zespołu i serii. Przyjmij tytuły ze stacji A. Ułóż widok W i osobno zapisz rozpoznany porządek C1. Oznacz stan wiedzy dla C2.

Następnie porównaj dwa hipotetyczne porządki Punkt/Szkice: 1,2 oraz 2,1. Dla obu przygotuj identyczny widok W. Wykaż, że alfabetyczny widok nie pozwala rozstrzygnąć, który z hipotetycznych porządków był pierwotny. Nie utożsamiaj numeracji lokalnych identyfikatorów z chronologią; żadna z kart nie posiada w zadaniu daty.

**Wytwór:** indeks W, dwie wersje rozważanego porządku, jedno zdanie o tym, czego nie możemy dowieść. Jeśli uczestnik rysuje strzałki między kartami, powinien podpisać, czy oznaczają porządek pierwotny, czy kolejność w indeksie.

### Stacja D — opis wielopoziomowy (20 minut)

Dla zespołu Bryła podano ogólną informację: „materiały wystawy figur przestrzennych”. Dla serii Szkice: „rysunki przygotowawcze”, dla serii Listy: „spisy koncepcyjne”. Dla Bryła/Szkice/1 podano „Sfera, rysunek A”, a dla Bryła/Szkice/2 „Stożek, rysunek B”. Dla Bryła/Listy/1: „lista tytułów”. Nie podano dat powstania, autorów ani informacji o kompletności.

Przygotuj trzy typy wpisów: opis zespołu, opis każdej serii, opis odpowiednich jednostek. W każdym wpisie zaznacz nadrzędny poziom, jeśli występuje. Informację o całym zespole zapisz raz, a nie powtarzaj jej w każdej jednostce. Wyjaśnij jednak w odrębnym zdaniu, w jaki sposób czytający opis jednej jednostki rozpozna przynależność do całości. Gdy nie ma danych o dacie lub autorze, nie dopisuj ich z tytułu.

**Wytwór:** sześć wpisów hierarchicznych zawierających odsyłacz do poziomu nadrzędnego. Uzasadnij, dlaczego skrócony opis pojedynczej jednostki nie musi być pozbawiony kontekstu, jeżeli odsyła do pełnego opisu zespołu i serii.

### Stacja E — niejednoznaczne odwołanie (20 minut)

Otrzymujesz pięć zapisów:

| Odwołanie | Oczekiwany przedmiot |
|---|---|
| E1: „Sfera” | nieokreślona karta |
| E2: „Bryła/Szkice/1” | jedna karta |
| E3: „Listy” | nieokreślona seria |
| E4: „R3” | położenie w wersji B |
| E5: „Punkt/Szkice/2” | jedna karta |

Sporządź dla każdego odwołania listę pasujących elementów w granicach tabeli A i wersji B położeń. Rozróżnij jeden obiekt, grupę obiektów oraz przypadek, w którym nazwa jest niewystarczająca do jednoznacznego rozstrzygnięcia zamiaru. Następnie zbuduj nowy kontrprzykład: dodaj do modelu trzeci zespół Fala, serię Listy i jednostkę 1 o tytule Sfera, położenie R3. Jak zmienia się tabela odsyłaczy E1, E3 i E4, a jak E2 i E5?

**Wytwór:** tabela przed rozszerzeniem i po nim, z wyjaśnieniem, dlaczego konkretna referencja do istniejącej jednostki pozostaje tą samą referencją, chociaż widok tematyczny i widok położenia obejmują więcej elementów. Nie twórz rzeczywistych wpisów archiwalnych; wszystkie oznaczenia mają znaczenie jedynie w modelu.

## ✅ Klucz odpowiedzi

**A.** Bryła obejmuje Szkice z 1 i 2 oraz Listy z 1. Punkt obejmuje Szkice z 1 i 2. Bryła/Listy/1 oraz R3 mają odpowiednio rolę pełnej hierarchii i położenia. Zapis Szkice/1 pasuje do Bryła/Szkice/1 i Punkt/Szkice/1. Stożek odsyła do Bryła/Szkice/2 i Punkt/Szkice/1. Sfera odsyła do Bryła/Szkice/1, Punkt/Szkice/2 i Bryła/Listy/1. Nie zmieniono żadnej przynależności przez utworzenie indeksu. Jeżeli uczestnik umieści wszystkie trzy Sfery w jednym nowym zespole archiwalnym, powinien wrócić do rozróżnienia widoków.

**B.** Bryła/Szkice/1 zmienia R1 na R3, Punkt/Szkice/1 R1 na R2, Punkt/Szkice/2 R3 na R1. Pozostałe wartości P pozostają w obu tabelach takie same. Z/S/J wszystkich kart pozostają niezmienione. R3 w A zawiera Punkt/Szkice/2 i Bryła/Listy/1, a w B Bryła/Szkice/1 i Bryła/Listy/1. W obu wersjach przy R3 widnieje Bryła/Listy/1. Nie dowodzi to nieprzerwanej lokalizacji; dwa zapisy dotyczą jedynie podanych wersji. Różnica położeń nie tworzy automatycznie nowej tożsamości materiału.

**C.** Sfera: Bryła/Listy/1, Bryła/Szkice/1, Punkt/Szkice/2. Stożek: Bryła/Szkice/2, Punkt/Szkice/1. Remis porządkujemy według nazwy zespołu i serii. Pierwotny porządek C1 to Bryła/Szkice/2, Bryła/Szkice/1. Dla C2 pozostaje niewiadomy. W obydwu hipotetycznych kolejnościach Punktu widok W jest ten sam, ponieważ sortowanie według tytułu nie zależy od dawnej kolejności. Wniosek: widok tematyczny sam nie rozstrzyga dawnego porządku.

**D.** Wpis najwyższy „Bryła: materiały wystawy figur przestrzennych”. Pod nim „Bryła/Szkice: rysunki przygotowawcze; nadrzędny Bryła” i „Bryła/Listy: spisy koncepcyjne; nadrzędny Bryła”. Trzy jednostki: Bryła/Szkice/1 Sfera, rysunek A; Bryła/Szkice/2 Stożek, rysunek B; Bryła/Listy/1 lista tytułów. Dwie pierwsze odsyłają do Bryła/Szkice, trzecia do Bryła/Listy. Razem sześć wpisów z określonymi poziomami. Uczestnik nie musi powtarzać całego opisu zespołu pod każdą kartą; odsyłacz zachowuje kontekst. Żadne z tych określeń nie rozstrzyga niepodanych dat, autorów ani kompletności.

**E.** E1 wskazuje trzy Sfery, a po rozszerzeniu cztery. E2 wskazuje jedną Bryła/Szkice/1 w obu modelach. E3 przed rozszerzeniem pasuje do serii Bryła/Listy; po rozszerzeniu także do Fala/Listy. E4 wskazuje dwie jednostki w wersji B (Bryła/Szkice/1 i Bryła/Listy/1), po rozszerzeniu dodatkowo Fala/Listy/1. E5 pozostaje Punktem/Szkice/2, niezależnie od rozszerzenia widoku. W E1 i E3 trzeba odróżnić listę dopasowań od jednoznacznego wskazania zamierzonego obiektu. Nie zmieniamy historycznego przypisania starych kart przez dopisanie nowego zespołu.

## Rubryka samosprawdzenia

Po 0–2 punkty za każdą z sześciu umiejętności, łącznie 12; wyłącznie informacja zwrotna do ćwiczenia, bez progu kwalifikacyjnego i bez oceny osób.

| Kryterium | 0 | 1 | 2 |
|---|---|---|---|
| Hierarchia | pomylono poziomy | rozpoznano większość | wszystkie poziomy i odsyłacze |
| Położenie | utożsamione z zespołem | rozdzielono pola | rozdzielono i porównano wersje |
| Indeks | zmienia przynależność | trafne listy częściowe | listy z pełnymi odsyłaczami |
| Porządek | domyślono się z numerów | zaznaczono brak | wykazano kontrprzykład |
| Wielopoziomowość | opis niepowiązany | częściowe odsyłacze | pełna relacja i właściwy poziom |
| Granice | wnioski o rzeczywistej historii | częściowe ograniczenie | wniosek tylko z modelu |

## 🎞️ H5P — cztery pola archiwum

[Zespół, seria, jednostka, położenie](../h5p/2_5_6_zespol_seria_jednostka_polozenie.h5p). Odkrywaj cztery pola, następnie przesuwaj slajdy z kolejnymi fazami i rozwiąż trzy pytania z informacją zwrotną. W pakiecie zawarto własne ilustracje i opcjonalny jednokrotny GIF bez dźwięku. Alternatywa tekstowa jest w pakiecie oraz w tabeli Z/S/J/P i przykładzie powyżej. Nie trzeba oglądać animacji ani używać grafiki. Zweryfikowany statycznie format kursowy nie potwierdza działania po imporcie do Moodle.

## Źródła i multimedia

- [ICA, ISAD(G), wydanie drugie](https://www.ica.org/app/uploads/2024/01/CBPS_2000_Guidelines_ISADG_Second-edition_EN.pdf), 2000, EN, sekcja 2, cztery reguły opisu wielopoziomowego, podstawa modelu dydaktycznego; nie stosujemy całego standardu.
- [ICA, Records in Contexts Conceptual Model 1.0](https://www.ica.org/app/uploads/2023/12/RiC-CM-1.0.pdf), 2023, EN, wprowadzenie do relacji danych archiwalnych, nie utożsamiać tego modelu z uproszczoną hierarchią ćwiczenia.
- [US National Archives, Archival Arrangement](https://www.archives.gov/research/alic/reference/archives-resources/archival-arrangement.html), EN, opracowanie historyczne dostępne publicznie, dokładna data publikacji online niepotwierdzona. Kontekst zasady dawnego porządku.
- [National Archives Republiki Czeskiej, Digital finding aids](https://old.nacr.cz/english/digital_finding_aids.aspx), EN/CZ, data niepodana, publiczna informacja o inwentarzach i odróżnieniu jednostki opisu od jednostki fizycznej.
- [Szukaj w Archiwach, Jak wyszukiwać dane w zasobie jednego archiwum?](https://www.szukajwarchiwach.gov.pl/de/web/aktualnosci/-/jak-wyszukiwac-dane-w-zasobie-jednego-archiwum?redirect=%2Fweb%2Faktualnosci%2Fhome%2F-%2Fasset_publisher%2F), NAC/Szukaj w Archiwach, PL, film instruktażowy 2023 według indeksu, dokładna data niepotwierdzona, rozróżnienie archiwum, zespołu i jednostek.
- [University of Missouri Libraries, Archives and Finding Aids](https://www.youtube.com/watch?v=a4SLAzaNH8w), EN, film 2020 według indeksu, dokładny dzień niepotwierdzony, różnica między materiałem archiwalnym a opisem wyszukiwawczym.
- [University of Nevada, Las Vegas Libraries, Finding Aids: the Key to Research in Special Collections and Archives](https://www.library.unlv.edu/help-support/tutorial-videos/finding-aids-the-key-to-research-in-special-collections), EN, film i tekst tutorialu, data niepodana, funkcje opisu kolekcji i struktury serii.

Metadane i opisy odsyłaczy sprawdzone 28.12.2026; nie sprawdzano pełnego odtwarzania. Publiczny odsyłacz nie oznacza licencji na reprodukcję; nie kopiowano materiałów ani nagrań. Źródła pokazują pojęcia archiwalne ogólnego zastosowania, nie normy medyczne ani prawne. Wszystkie ilustracje, animacja, tabele i zadania są autorskie.

## Słowniczek i podsumowanie

**Proweniencja** — kontekst pochodzenia dokumentów. **Seria** — część większego zespołu wyodrębniona zgodnie z poznanym układem. **Opis wielopoziomowy** — opisy różnych części powiązane z całością. **Widok W** — autorski indeks modelowy, który odsyła do jednostek. **Położenie P** — oznaczenie w umownej tabeli lokalizacji.

To, gdzie zapisano kartę, nie musi określać jej pochodzenia, a sposób wyszukiwania nie musi odtwarzać dawnej kolejności. Informacje mogą współistnieć bez ich nieuprawnionego utożsamienia. Na papierze uczymy się uzasadniać takie różnice, nie wykonujemy żadnej rzeczywistej operacji archiwalnej.

---

**Pamiętaj:** prawda — opieraj się na aktualnej wiedzy i nie obiecuj rzeczy spoza kompetencji; piękno — czyń dotyk służbą godną drugiego człowieka; sprawiedliwość — ten sam standard bezpieczeństwa i troski dla każdego klienta, bez względu na cenę usługi, wiek, płeć, pochodzenie czy stan zdrowia.

<!-- subch-v2 -->

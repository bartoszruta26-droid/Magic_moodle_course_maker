# 1.6. Zadanie praktyczno-teoretyczne — rodzaj wielkości, wymiar i jednostka

**Kurs: badanie pulmonologiczne, moduł 1 — sprzęt i materiały diagnostyczne.** To odrębne zadanie sprawdzające wiedzę o interpretacji informacji liczbowych i opisów w katalogu demonstracyjnym. Nie dotyczy obsługi rzeczywistego sprzętu medycznego, kalibracji, procedur pomiarowych, wyników pacjentów, progów klinicznych ani decyzji terapeutycznych. Wszystkie karty i obiekty są fikcyjnymi modelami geometrycznymi na papierze; jednostki stosujemy wyłącznie w zadaniach matematycznych. Nie potrzeba żadnego urządzenia.

## 🎯 Cel dydaktyczny

Czytając opis pomiaru, musimy wiedzieć znacznie więcej niż tylko to, jaka liczba została zapisana. W metrologii rodzaj wielkości dotyczy tego, co charakteryzuje dana wartość. Wymiar identyfikuje jej zależność od wielkości bazowych, a jednostka umożliwia wyrażenie wartości jako liczby względem uzgodnionego odniesienia. BIPM w Międzynarodowym słowniku metrologii (VIM) zwraca uwagę, że wielkości tego samego rodzaju mają ten sam wymiar, lecz nie wszystkie wielkości tego samego wymiaru są tego samego rodzaju. To kluczowa różnica w zadaniu. 

W uproszczonym modelu papierowego archiwum A zapisujemy długość odcinka, pole kwadratu, objętość sześcianu, odstęp czasu oraz abstrakcyjne liczności kart. Nie wykonujemy pomiaru właściwości biologicznych ani nie interpretujemy parametrów oddechowych. Pytanie brzmi: czy da się porównać dwie liczby bez zmiany rodzaju wielkości? Czy przelicznik jednostek jest prawidłowy dla tej geometrii? Czy wspólna jednostka wystarcza do ustalenia, co zostało opisane? 

| Warstwa | Przykład modelowy | Granica wniosku |
|---|---|---|
| Rodzaj wielkości | długość, pole, objętość | sama nazwa jednostki nie identyfikuje obiektu |
| Wymiar | L, L², L³ | identyczny wymiar nie gwarantuje identycznego rodzaju |
| Jednostka | cm, cm², cm³ | taka sama liczba nie gwarantuje tej samej wartości |
| Definicja wielkości | liczba kart czerwonych przez wszystkie karty | identyczna wartość liczbowa nie oznacza identycznego zdarzenia |

W tym zadaniu przelicznik 1 m = 100 cm jest definicyjny. Dla powierzchni trzeba uwzględnić obie długości, a dla objętości trzy. Zapis 1 m² = 100 cm² jest błędny, choć pachnie poprawną zamianą liczby. Poprawnie: 1 m² = 10000 cm²; analogicznie dla objętości 1 m³ = 1000000 cm³. Te działania matematyczne nie mówią nic o właściwościach urządzeń w rzeczywistym użyciu. 

Należy także odróżniać liczność oraz stosunek liczności. Jeśli zapisano „4” bez nazwania wielkości, nie wiemy, czy oznacza on cztery karty, cztery pozycje, cztery zestawy albo czterokrotność innej liczby. Stosunek dwóch liczności może mieć wymiar jeden, ale także wtedy konieczne są znaczenie licznika i mianownika. Przykład *4/8 kart z oznaczeniem X* nie jest wymienny z *4/8 kart z widokiem tylnym*, nawet gdy obie wartości są równe liczbowo.

![Cztery warstwy odczytu: rodzaj, wymiar, jednostka, kontekst](../../materialy/1_6_ocena_rodzaj_i_jednostka.svg)

```mermaid
flowchart TD
 A[Określ rodzaj wielkości] --> B[Sprawdź wymiar]
 B --> C{Rodzaj i kontekst wspólne?}
 C -->|Tak| D[Ujednolić jednostki matematycznie]
 C -->|Nie| E[Nie wykonuj bezpośredniego porównania]
 D --> F[Zapisz wynik z jednostką i definicją]
 E --> F
```

Alternatywa: najpierw ustalamy rodzaj wielkości i wymiar. Gdy rodzaj oraz kontekst są wspólne, ujednolicamy jednostki. W przeciwnym razie dokumentujemy, że bezpośrednie porównanie byłoby nieuzasadnione. Wynik zawsze zawiera jednostkę oraz definicję.

## 1. Przykład rozwiązany

W fikcyjnym katalogu podano cztery karty: A — długość odcinka 0,3 m; B — długość tego samego odcinka 30 cm; C — pole figury 30 cm²; D — liczność trójkątów 30. A i B opisują tę samą długość w różnych jednostkach, zatem 0,3 m × 100 cm/m = 30 cm. Nie odejmujemy 30 cm² od 30 cm, ponieważ opisują inne wielkości; nie ujednolicimy ich przelicznikiem długości. Liczność D także nie jest długością; sam fakt, że wszędzie występuje liczba 30, nie stanowi powodu do uznania wielkości za równe.

Następnie przyjmijmy, że w modelu E zapisano 0,3 m jako długość drugiego odcinka, którego relacji z A nie ustalono. Przeliczenie daje tyle samo centymetrów, ale nie dowodzi, że A i E są tym samym obiektem. Wniosek: podane długości są jednakowe liczbowo w tej samej jednostce, lecz tożsamość obiektów jest odrębnym pytaniem. To ważne w opisie informacji pochodzących z różnych katalogów i rejestrów: zgodność liczb nie zastępuje udokumentowanej relacji.

## 2. Sześć zadań do wykonania

Przygotuj zeszyt z oddzielną kartą dla każdego zadania. Podaj nie tylko wynik rachunkowy, ale także definicję, jednostkę, zakres i warunki jego interpretacji. Jeżeli w danych brakuje informacji, wskaż brak. Nie wykorzystuj prawdziwych danych medycznych. Wszystkie ćwiczenia wykonuje się bez instrumentów, po prostu na papierze. Każde zadanie ma maksymalnie 2 punkty. 

### A — mnożnik a potęga

Fikcyjny karton ma bok 0,2 m. Na osobnej karcie zapisano, że jest to kwadrat, a na drugiej — że w modelu sześcianu wszystkie trzy krawędzie mają tę samą długość. Podaj długość boku w centymetrach, pole kwadratu w m² i cm² oraz objętość sześcianu w m³ i cm³. Uzasadnij trzy różne mnożniki przeliczeniowe. Następnie sprawdź zapis ucznia: „pole 0,04 m² = 4 cm²; objętość 0,008 m³ = 0,8 cm³”. Zlokalizuj błąd logiczny i wyjaśnij, dlaczego jednokrotne pomnożenie wyniku przez 100 jest właściwe tylko dla wielkości pierwszej potęgi długości. Na koniec opisz, czy z samego wyniku pola kwadratu można odtworzyć objętość dowolnej bryły o tej podstawie, bez danych o trzeciej krawędzi.

### B — jednakowa jednostka, różne definicje

W katalogu B zapisano dwie długości: całkowity odcinek P o długości 12 cm oraz obwód prostokąta R równy 12 cm. Oba opisy wykorzystują jednostkę cm. Inna karta zawiera długość jednego boku R równą 4 cm. Ustal, czy długość P i obwód R mają ten sam rodzaj wielkości w sensie metrologicznym, a następnie czy opisują tę samą cechę tego samego obiektu. Z danych R oblicz długość drugiego boku prostokąta i pole. Uzasadnij, dlaczego liczba 12 cm może oznaczać całkowite położenie po konturze lub odcinek, bez utożsamiania ich znaczenia. Przygotuj krótkie zdanie podsumowujące, które zawiera nazwę obiektu i cechy, a nie samą liczbę.

### C — identyczny wymiar nie wystarcza 

W abstrakcyjnym katalogu C znajdują się dwie tabele. Pierwsza opisuje liczbę kart oznaczonych literą A względem wszystkich kart w zestawie: 6/10. Druga opisuje liczbę poprawnie przepisanych nazw względem wszystkich pól nazwy w innym zestawie: 3/5. Oblicz oba stosunki jako liczby z przecinkiem i procenty. Wskaż, czy stosunki mają ten sam wymiar i tę samą wartość. Następnie wyjaśnij, dlaczego nie wolno obliczyć „zwiększenia jakości” ani „zmniejszenia liczby kart” przez odjęcie procentu drugiej tabeli od procentu pierwszej. Zredaguj oba opisy z nazwą licznika oraz mianownika. Przedstaw drugi przykład dwóch równych stosunków o różnych znaczeniach, korzystając wyłącznie z figur papierowych.

### D — jednostka wyniku złożonego wyrażenia

Na rysunku D1 przedstawiono umowną kartę o długości 8 cm i szerokości 5 cm. D2 jest drugim rysunkiem tej samej karty o wymiarach zapisanych jako 0,08 m oraz 50 mm. Ujednolić obie pary wymiarów i oblicz ich pola. Trzecia karta D3 zawiera zapis „pole 8 + 5 = 13 cm²”. Ustal, jakiej wielkości dotyczy działanie 8 cm + 5 cm oraz jakiej działanie 8 cm × 5 cm. Czy suma tych dwóch długości może być interpretowana jako pole? Podaj poprawny obwód modelowego prostokąta. Zapisz dwa zdania: jedno o zgodności wymiarów w dostarczonych rysunkach, drugie o ograniczeniu wniosku, jeżeli zabraknie informacji, czy przedmioty oznaczone D1 i D2 rzeczywiście są tym samym obiektem.

### E — ta sama liczba nie jest tą samą wartością

Katalog E zawiera cztery wpisy: czas trwania zdarzenia T1 = 2 min; czas zdarzenia T2 = 2 s; długość odcinka L1 = 2 cm; liczba kart z etykietą X = 2. Przelicz oba czasy na sekundy i podaj stosunek pierwszego do drugiego. Ustal, które pary mają zgodne wymiary, a których nie należy odejmować. Następnie rozważ kartę z zapisem *2* pozbawionym jednostki i nazwy; wskaż, czy można zaklasyfikować ją do jednej z czterech wcześniejszych wielkości. Napisz dwa konkretne pytania do autora wpisu. Jeśli autor odpowie „to jest czas”, jakiej jeszcze informacji potrzebujesz do porównania z T1? Nie zgaduj jednostki z wielkości liczbowej.

### F — korekta raportu i niezależne znaczenie jednostki

W podsumowaniu modelowego katalogu F napisano: „A i B mają tę samą długość 15, ponieważ A to 15 cm², B to 15 cm. Wzrost pola C z 0,02 m² do 200 cm² wyniósł 199,98. Dwie wartości 0,5 są tym samym wskaźnikiem, ponieważ nie ma przy nich jednostek”. Przygotuj korektę w trzech punktach. Oblicz w jednej jednostce różnicę w C. Dla A i B wyjaśnij, czego nie można porównywać. Dla dwóch wartości 0,5 sformułuj ograniczenie oraz wskaż, jakich opisów potrzeba (rodzaj wielkości, licznik, mianownik lub znaczenie liczby, kontekst). Zaproponuj poprawione zdanie końcowe o C, które podkreśla, że to zmiana zapisu jednostki, nie zmiana modelowego pola. Nie wyciągaj wniosków o realnej diagnostyce, sprzęcie ani stanie zdrowia.

## 3. Materiały do wykonania

[H5P: rodzaj, wymiar, jednostka i kontekst](../../h5p/1_6_ocena_rodzaj_i_jednostka.h5p) — cztery punkty odkrywania, cztery fazy diagramu, oryginalna animacja bez dźwięku, trzy pytania i informacje zwrotne. Alternatywa: 1) nazwij wielkość; 2) rozdziel długość, pole i objętość; 3) ujednolić jednostkę z odpowiednim przelicznikiem; 4) zachowaj definicję i zakres porównania. Pytania: czy 1 m² to 100 cm²? Nie; czy dwa stosunki 1/2 zawsze oznaczają to samo? Nie; czy sama liczba 30 identyfikuje obiekt? Nie. Można wykorzystać statyczną rycinę oraz opis, bez animacji. Pakiet sprawdzono statycznie, nie zaimportowano i nie potwierdzono renderu w Moodle.

## 4. Źródła i materiały

- [BIPM/JCGM, International Vocabulary of Metrology, 1.2 Kind of quantity](https://jcgm.bipm.org/vim/en/1.2.html) oraz [VIM 2012](https://www.bipm.org/documents/20126/2071204/JCGM_200_2012.pdf/f0e1ad45-d337-bbeb-53a6-15fe649d0ff1?download=true&version=1.8) — międzynarodowa terminologia, angielski/francuski, źródło rozróżnienia rodzaju i wymiaru.
- [NIST, SP 330, Section 2](https://www.nist.gov/pml/special-publication-330/sp-330-section-2), USA, angielski, zasady SI.
- [Pi-stacja Matematyka, Zamiana jednostek pola — wprowadzenie](https://www.youtube.com/watch?v=UhOuPJPv3FE), 2018 według metadanych, PL, Polska. W opisie deklaracja CC BY; nie kopiujemy grafiki ani filmu.
- [Pi-stacja Matematyka, Notacja wykładnicza — zamiana jednostek](https://www.youtube.com/watch?v=OK7dfs7vT3U), 2018 według metadanych, PL, Polska; deklaracja CC BY w opisie, link bez kopiowania.
- [Chandan Ganotra, Khan Academy India, Changing units from one system to other](https://www.youtube.com/watch?v=5B2WralY49s), 29.03.2025, EN, Indie; przykłady rozumowania wymiarowego.

Metadane i opisy sprawdzono 26.12.2026; nie potwierdzono pełnego odtwarzania ani zgodności licencji do wykorzystania wszystkich elementów filmów. Używamy oryginalnej ryciny i niezależnych ćwiczeń. Materiał wymaga recenzji dydaktycznej przed publikacją w kursie. Nie stanowi instrukcji odczytu lub walidacji urządzenia medycznego.

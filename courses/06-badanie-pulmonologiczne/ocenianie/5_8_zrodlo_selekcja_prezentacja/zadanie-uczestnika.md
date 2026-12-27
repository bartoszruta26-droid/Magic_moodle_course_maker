# 5.8. Zadanie oceniane – źródłowa kolejność kadrów, wybór fragmentu i granice opisu

**Kurs:** badanie pulmonologiczne, moduł 5, temat 5.8 – endoskopia układu oddechowego. Odrębny pakiet do recenzji dydaktycznej; nie zastępuje zajęć klinicznych ani istniejących kart ćwiczeń.

> 🛡️ W zadaniu analizujesz wyłącznie wymyślone papierowe kadry z animacji o przedmiotach wystawowych. Nie są to obrazy narządów, endoskopii, próbek, zapisów medycznych ani rzeczywistych osób. Nie wykonuje się żadnego badania, używania urządzeń, pobierania materiału, diagnozy lub leczenia. Brak kryteriów klinicznych i progów. Nie analizuj żadnych rzeczywistych nagrań, nie uruchamiaj urządzeń ani nie zbieraj danych. Klucz przeznaczono do odrębnego odczytu po rozwiązaniu zadania, a proponowana punktacja służy wyłącznie materiałowi dydaktycznemu po specjalistycznej recenzji.

## 1. Cel i teoria

Nagranie jako źródło dokumentacyjne, wybór fragmentu z nagrania i kolejność prezentacji fragmentów są trzema różnymi rzeczami. Wybrane ujęcia mogą nie zachowywać pełnej ciągłości źródła, a kolejność pokazania ich w zestawieniu może być odmienna od kolejności pierwotnego zapisu. Brak obiektu w wybranym fragmencie nie dowodzi jego nieobecności w całym materiale. Prawidłowy opis powinien określać, czy odnosi się do zachowanego źródła, wybranych klatek, porządku prezentacji czy wnioskowania o ich zakresie.

W dokumentacji obrazowej rozróżnienie pojedynczej klatki i zapisu wieloklatkowego jest istotnym pojęciem. Przykładowo [DICOM PS3.3, A.32.5 Video Endoscopic Image IOD](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_A.32.5.html) opisuje klasę obiektów wieloklatkowych. W [A.32.5.2](https://dicom.nema.org/medical/Dicom/current/output/chtml/part03/sect_A.32.5.2.html) rozróżniono sam zapis oraz dokumenty wyboru istotnych podsekwencji. Wykorzystujemy wyłącznie tę ogólną ideę struktury informacji, nie specyfikację wdrożeniową, ustawienia sprzętu, praktykę endoskopową lub instrukcję analizy nagrania medycznego. Źródło nie jest metodą badania lub interpretowania rzeczywistej endoskopii.

W fikcyjnej animacji o galerii istnieją papierowe kadry o unikatowych identyfikatorach. Dla każdej klatki odnotowano widoczne abstrakcyjne znaki, np. K (koło), G (gwiazda), T (trójkąt). Nie są to obrazy biologiczne, wykresy pomiarowe ani parametry. Pozycja w kolejności jest po prostu indeksem, nie czasem rzeczywistym. Katalog deklaruje, które pozycje źródłowe są zachowane. Klip prezentacyjny może wybrać dowolne z nich, nie zmieniając źródła. Nie zakładamy, że wybór zachowuje następstwo czasowe źródła i nie rekonstruujemy niewidocznych kadrów.

| Pole | Znaczenie w modelu | Granica wniosku |
|---|---|---|
| Ź – źródło | uporządkowana lista klatek z ich identyfikatorem i zapisaną treścią | nie mówi, które klatki wybrano |
| S – selekcja | zbiór klatek wybranych do zestawienia | nie ustala porządku ich prezentacji |
| P – prezentacja | kolejność pokazania wybranych klatek | nie zastępuje kolejności źródła |
| W – wniosek | zdanie z określonym zakresem: źródło, wybór lub prezentacja | nie wykracza poza zapis i jego kompletność |

Przykładowo zapis „K1, K4, K2” może oznaczać kolejność prezentacyjną, w której pierwsza i ostatnia klatka nie są sąsiadami źródłowymi. Jeśli materiał jest ograniczony do tego fragmentu, nie możemy uznać, że różnica treści między klatkami K1 i K4 zaszła w jednym kroku. Wnioski opisują zachowane papierowe kadry, a nie rzeczywiste zdarzenia w świecie poza nimi.

### Rozwiązany przykład

| Ź: pozycja | ID | Znaki w umownej klatce |
|---|---|---|
| 1 | F1 | K |
| 2 | F2 | K,G |
| 3 | F3 | T |
| 4 | F4 | G |

Wersja prezentacji A pokazuje F4, F1, F3. Selekcja to {F1,F3,F4}, trzy klatki, nie pełne źródło. F2 nie została wybrana. Źródłowa kolejność wybranych klatek to F1, F3, F4, ale prezentacja jest inna. F4 jest czwartą klatką źródłową i pierwszą prezentacyjną. Nie oznacza to przesunięcia położenia F4 w pierwotnym materiale. Znak G jest w F2 i F4, ale w prezentacji jest tylko w F4. Jeżeli ktoś mówi „G występuje w jednej klatce”, trzeba dopytać o zakres: w wybranych klatkach tak, w pełnej zachowanej liście źródłowej nie. Jeśli w przyszłej wersji dołączymy F2, zmieni się selekcja, ale nie odnotowana treść źródła.

![Autorska mapa: źródło, wybór, kolejność prezentacji, ograniczony wniosek](mapa_zrodla_wyboru.svg)

```mermaid
flowchart TD
 Z["Ź: źródłowe klatki i kolejność"] --> S["S: jawny wybór identyfikatorów"]
 S --> P["P: kolejność prezentacji"]
 Z --> W["W: wniosek o oznaczonym zakresie"]
 S --> W
 P --> W
```

Alternatywa: źródłową kolejność zapisujemy oddzielnie. Selekcja wybiera konkretne klatki, prezentacja może ustawić je w innym porządku. Wniosek musi wskazywać, której listy dotyczy. Diagram nie przedstawia procedury medycznej czy urządzenia.

## 2. Zadania oceniane: pięć stanowisk po 4 punkty

Wykonaj wszystkie zadania w oparciu o dane z dokumentu, na papierze. Każde stanowisko ocenia się według czterech elementów w osobnym kluczu. Łącznie 20 punktów. Proponowany próg roboczy po recenzji: 16/20 dla tego wyłącznie dydaktycznego ćwiczenia. Nie stanowi wymagania formalnego, klinicznego lub zawodowego.

### A. Identyfikacja zakresu

| Pozycja Ź | ID | Znaki |
|---|---|---|
| 1 | A1 | K |
| 2 | A2 | K,G |
| 3 | A3 | G |
| 4 | A4 | T |
| 5 | A5 | K,T |
| 6 | A6 | G,T |

Wybór X pokazuje A5, A2, A6. Wybór Y pokazuje A2, A3, A5. Obie prezentacje są kompletne w zakresie swojego wyboru, a źródło ma pełne sześć opisanych klatek.

1. Wypisz zbiory S oraz źródłową kolejność klatek S dla X i Y. Zachowaj też osobno P.
2. Wskaż klatki G w pełnym źródle oraz w każdym z wyborów; podaj identyfikatory, nie tylko liczbę.
3. Porównaj identyczne i odmienne elementy X/Y. Czy jednakowa liczba wybranych klatek daje jednakowy zakres treści?
4. Popraw twierdzenie „znak G występuje tylko w dwóch klatkach materiału” dla każdej z trzech możliwych interpretacji słowa „materiał”. Nie używaj ogólnego skrótu bez wskazania zakresu.

### B. Kolejność i sąsiedztwo

W źródle B zachowano siedem pozycji:

| Ź | ID | Znak |
|---|---|---|
| 1 | B1 | K |
| 2 | B2 | G |
| 3 | B3 | G |
| 4 | B4 | T |
| 5 | B5 | K |
| 6 | B6 | T |
| 7 | B7 | G |

Prezentacja P1 = B1, B5, B7, B2. P2 = B1, B2, B5, B7. 
1. Zapisz wspólną selekcję S i oba porządki P.
2. Wskaż wszystkie pary kolejnych klatek w każdej prezentacji, które są także bezpośrednimi sąsiadami w źródle w tej samej kolejności.
3. Porównaj B1 i B5 w P1. Czy można opisać je jako bezpośrednią zmianę K→K w źródle? Wskaż pozycje i znaki, które pominięto pomiędzy nimi.
4. Redaktor mówi „P2 jest pełnym, źródłowym przebiegiem, bo klatki są uporządkowane”. Sformułuj poprawkę odróżniającą zachowanie porządku od zachowania ciągłości.

### C. Brak danych i brak znaku

W źródle C pozycje 1–5 należą do jednego wykazu. C2 i C4 są nieodczytane w kopii roboczej. Zapis:
- C1: zna się treść K.
- C2: pozycja znana, treść ?.
- C3: treść T.
- C4: pozycja znana, treść ?.
- C5: treść K,T.
Wybór Z zawiera C1, C3, C5 w porządku źródłowym.

1. Podaj stan wiedzy o G dla każdej pozycji. Rozróżnij jawny brak G w znanym opisie od braku treści.
2. Czy można powiedzieć, że w Z nie występuje G? Czy można powiedzieć to samo o pełnym źródle? Uzasadnij.
3. Przedstaw dwa hipotetyczne, odmienne uzupełnienia C2/C4, które są zgodne z zachowanymi opisami, ale dają różny wniosek o obecności G w źródle. Nie przedstawiaj tych uzupełnień jako danych.
4. Napisz raport o niekompletnej kopii i ograniczonym zakresie wniosku. Zaznacz, że sprawdzenie pełnej listy pozycji nie oznacza odczytu treści każdej pozycji.

### D. Różne cele selekcji

Redakcja dysponuje pełnymi sześcioma klatkami z tabeli A. Wersja D1 ma prezentować wszystkie klatki zawierające K. Wersja D2 wszystkie zawierające T. Wersja D3 ma prezentować wyłącznie klatki z K i T jednocześnie. Wersja D4 ma prezentować wszystkie klatki z K lub T.
1. Podaj pełne zbiory identyfikatorów D1–D4.
2. Wyjaśnij, dlaczego lista D4 nie musi być sumą liczbową długości obu list D1/D2. Zachowaj identyfikatory wspólne.
3. Jeżeli D3 zostaje przedstawiona jako „przegląd wszystkich klatek z T”, oceń zgodność opisu z zadeklarowanym celem i wskaż pominięte identyfikatory.
4. Zaproponuj osobne podpisy prezentacji D3 i D4, które opisują ich rzeczywiste zakresy, bez sugerowania reprezentatywności dla całego źródła.

### E. Recenzja raportu

Fikcyjny autor skrótu podaje: „Wszystkie źródłowe zdarzenia przejrzałem w P2; skoro G nie ma w wyborze Z, również w pełnym źródle C go nie było; D3 to cały zakres T; X i Y mają po trzy klatki, zatem są identyczne”. Popraw kolejno cztery twierdzenia, wskazując konkretne tabele i identyfikatory. W każdej poprawce zaznacz, czy problemem jest porządek, brak treści, definicja wyboru lub odmienność zbioru. Na końcu dodaj jedno ograniczenie: na podstawie tych kart nie wolno wnioskować o budowie, stanie, rozpoznaniu lub postępowaniu dotyczącym człowieka. 

### Wskazówki dotyczące zapisu odpowiedzi

Dla każdego stanowiska zachowaj trzy warstwy odpowiedzi: obliczony lub wypisany zbiór, konkretne zdanie z wnioskiem i krótkie uzasadnienie. Używaj oryginalnych identyfikatorów; jeżeli popełnisz błąd, dopisz korektę obok poprzedniego zapisu, aby dało się zobaczyć, czy problem wynikał z pomylenia zakresu, porządku czy treści. Nie jest wymagane przepisywanie całych tabel. W zadaniu C oddziel hipotezę od zapisanego faktu poprzez jednoznaczne oznaczenie H1/H2. W zadaniu E poprawka powinna jasno ograniczać podmiot zdania do określonej prezentacji albo źródła, a nie usuwać niepewność tylko przez ogólne sformułowanie „nie wiadomo”. 

Jeżeli jedna odpowiedź wymaga odwołania do wcześniejszego ćwiczenia, podaj jego literę oraz identyfikator klatki. Nie wprowadzaj nowych symboli do istniejącej tabeli. Dodatkowe hipotezy są dopuszczalne tylko w zadaniu C, w którym zostały wyraźnie wymagane; nie są one powodem zmiany zapisanych treści. W innych pytaniach zakres odpowiedzi wynika z jawnie podanych danych. Prowadzący powinien przyjąć równoważne opisy słowne zachowujące sens i nie oceniać estetyki pisma, zdolności graficznych ani umiejętności używania urządzeń.

## 3. Materiały do recenzji

Źródło główne: DICOM PS3.3 A.32.5/A.32.5.2, odsyłacze w sekcji 1, pojęcie zapisu i selekcji informacji, nie instrukcja techniczna lub medyczna. Multimedia niżej mają zweryfikowane publiczne tytuły i opisy; pełne nagrania nie zostały obejrzane. Nie kopiujemy żadnych nagrań, muzyki ani obrazów i nie potwierdziliśmy ich licencji przedruku; dostęp i napisy zależą od platformy.

| Materiał | Wydawca, data, język | Zakres |
|---|---|---|
| [Field of View](https://www.youtube.com/watch?v=pUuAx_zFnEk) | Udacity, Computational Photography, 23.02.2015, opis EN | zakres obrazu, nie technika kliniczna |
| [Editing in Cinema – Montage, Jumpcut, Part 2](https://www.youtube.com/watch?v=HkIo0bdt8hg) | NPTEL-NOC IITM, 12.10.2022, opis EN, Indie | znaczenie kolejności montażu, wyłącznie pojęcia i metadane; bez odtwarzania przykładów dzieł |
| [Film Preservation at the Library of Congress](https://www.youtube.com/watch?v=ASzFmZKayU8) | Rob Stone, AtYourLibraryOrg, 14.09.2011, opis EN | ogólny kontekst archiwizacji źródeł |

[Mapa H5P](mapa_zrodla_wyboru.h5p) zawiera cztery punkty, slajdy, jednorazową animację i trzy pytania z objaśnieniami. Alternatywa: tekst i statyczny diagram; paczka jest szkicem do późniejszej recenzji, nie została uruchomiona w Moodle. Klucz wraz z rubryką jest osobnym plikiem dla prowadzącego; propozycja GIFT zawiera 12 nowych pytań z informacją zwrotną.
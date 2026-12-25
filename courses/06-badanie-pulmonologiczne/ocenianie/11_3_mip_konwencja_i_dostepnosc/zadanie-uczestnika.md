# 11.3 — Zadanie oceniane: zapis ciśnienia wdechowego, zakres porównania i dostępność

📚 **Praca indywidualna na fikcyjnych kartach, bez wykonywania badania.** Powiązanie z lekcją 11.3, szczególnie warsztatem B. Zadanie ćwiczy analizę dokumentacji MIP i SNIP, a nie wykonywanie pomiaru, ocenę kliniczną czy dobór wsparcia oddechowego. Wszystkie liczby są celowo symboliczne, zapisane w jednostkach modelowych JM, nie są rzeczywistymi ciśnieniami ani wartościami odcięcia. Nie stosuj ich do pacjentów. Nie wykonuj prób wdechowych, kaszlowych, pomiarów na uczestnikach, żadnego treningu, ustawiania aparatury ani zmiany pozycji osoby chorej. Oceniany jest sposób rozumowania, zapis kalkulacji i komunikacja. 

## 🎯 Cele i przygotowanie

Po zakończeniu uczestnik potrafi rozpoznać parametr, metodę i konwencję znaku, uczciwie porównać dwa przyjęte zapisy, zachować odrębność innych metod i przyczyn braku wyniku, udokumentować potrzebę dostępności oraz wskazać co pozostało nierozstrzygnięte. Przygotuj kartkę, kalkulator i tabelę z trzema kolumnami: fakt źródłowy, rozumowanie, granica wnioskowania. Nie są potrzebne przyrządy medyczne ani dostęp do rzeczywistych dokumentów. Można wykonać zadanie w tekście, tabeli, ustnie poprzez dostępny system komunikacji albo przy pomocy osoby zapisującej odpowiedzi uczestnika. Wybór sposobu odpowiedzi nie zmienia wymaganych kryteriów merytorycznych.

## 1. Teoria służąca praktyce

MIP jest miarą maksymalnego ciśnienia wdechowego, w literaturze spotyka się także skrót PImax. MEP dotyczy ciśnienia wydechowego, a SNIP jest inną metodą oceny ciśnienia wdechowego. Są to informacje o funkcji mięśni oddechowych, lecz zależą również od warunków pomiaru i możliwości wykonania badania. European Respiratory Society podkreśla uzupełniający, nie zamienny charakter MIP oraz SNIP [1]. Oznacza to, że dwa raporty zawierające liczbę w podobnej jednostce nie muszą przedstawiać tego samego parametru. Nie wolno ich uśredniać tylko dlatego, że oba dotyczą wdechu. Ocena funkcji całego układu oddechowego wymaga zestawienia różnych rodzajów informacji oraz kwalifikacji klinicznych.

W zapisie ciśnienia różnica względem ustalonego poziomu odniesienia może mieć znak. Wielkość bezwzględna tej różnicy, czyli moduł, jest nieujemna. Na potrzeby zadania przyjmujemy, że dwie fikcyjne pracownie mają jawnie opisane konwencje: pracownia Z zapisuje różnicę ze znakiem, pracownia M zapisuje jej moduł. Symbol -9 w konwencji Z oraz 9 w konwencji M są w modelu równoważne co do modułu. To nie jest twierdzenie o dowolnych aparatach ani instrukcja przeliczania wyników bez sprawdzenia raportu. Jeżeli nie ma deklaracji konwencji, zachowujemy oryginał i zgłaszamy rozbieżność.

Na osi liczb -9 jest mniejsze od -6, lecz moduł 9 jest większy od 6. Zmiana signed -9 na -6 to wzrost o 3 jednostki ze znakiem, podczas gdy moduł zmniejsza się o 3. Oba zdania mogą być matematycznie prawdziwe; odpowiadają na różne pytania. Nie nazywamy tego automatycznie poprawą ani pogorszeniem zdrowia. Najpierw ustalamy, czy mamy ten sam parametr, tę samą konwencję po normalizacji, właściwe jednostki, jawne warunki porównania oraz zaakceptowany wynik. Jeżeli któraś z tych informacji jest nieznana, zadanie może być niewykonalne w aktualnym zestawie danych. To też jest prawidłowy wynik analizy.

Brak wyniku może oznaczać, że nie planowano danej metody, osoba nie wyraziła zgody, nie zapewniono odpowiedniego dostępu, albo uprawnione laboratorium nie zaakceptowało pomiaru. Wszystkie te statusy trzeba odróżniać od wartości liczbowej zero. Niedostępność metody nie jest dowodem osłabienia mięśni, a decyzja o przerwaniu badania nie jest brakiem współpracy. NICE NG42 zawiera szczególne zastrzeżenia dotyczące przydatności interfejsów oraz ograniczeń u osób z chorobą neuronu ruchowego [2]. Nie rozszerzamy tej wytycznej mechanicznie na każdą diagnozę. CHEST 2023 opisuje rolę zróżnicowanej oceny oddechowej w chorobach nerwowo-mięśniowych [3]. W tym warsztacie kursant ma umieć porządkować i przekazywać informacje, nie wyznaczać badań ani leczenia.

## 2. Przykład rozwiązany krok po kroku

Wymyślony model dokumentów E01: pierwsza karta MIP zawiera -16 JM, konwencja Z, warunki P i status zaakceptowany. Druga karta MIP zawiera 12 JM, konwencja M, warunki P, status zaakceptowany. Trzecia karta SNIP zawiera 18 JM, konwencja modułu, warunki Q, status zaakceptowany. Warunki P oraz Q to jedynie umowne etykiety, nie procedury ani pozycje ciała. Redaktor raportu potwierdził porównywalność pierwszych dwóch kart na potrzeby modelu. 

Krok A: zachowujemy oddzielnie wszystkie trzy rekordy z ich oryginalnym opisem. Krok B: dla dwóch MIP obliczamy moduły 16 i 12 JM. Krok C: różnica drugiego modułu względem pierwszego wynosi 12 - 16 = -4 JM. Procentowa różnica = -4 / 16 × 100 = -25%. Mianownikiem jest pierwsza porównywalna obserwacja MIP, a nie SNIP i nie suma wszystkich liczb w raporcie. Krok D: trzecia karta nie jest kolejnym odczytem MIP. Nie wchodzi do tego działania, mimo większego modułu. Krok E: formułujemy ograniczenie: na kartach E01 zaobserwowano mniejszy moduł w drugiej parze MIP, ale nie można z modelu rozstrzygnąć stanu klinicznego, przyczyny zmiany, wyboru pomocy ani wnioskować o metodzie SNIP w czasie. Jeśli warunki P nie byłyby potwierdzone, sama zgodność litery P nie wystarczyłaby do deklarowania porównywalności. 

```mermaid
flowchart TD
 A[Odczytaj identyfikator i nazwe parametru] --> B{Czy to ta sama metoda?}
 B -->|Nie| C[Zapisz oddzielne obserwacje]
 B -->|Tak| D{Czy konwencja znaku i jednostka sa jawne?}
 D -->|Nie| E[Wstrzymaj porownanie i wyjasnij]
 D -->|Tak| F{Czy wynik zaakceptowano i warunki zgodne?}
 F -->|Nie| E
 F -->|Tak| G[Porownaj moduly i zachowaj dane zrodlowe]
 G --> H[Opisz zakres i ograniczenia bez diagnozy]
```

**Alternatywa tekstowa:** Rozpoznaj kartę i parametr. Odmienna metoda pozostaje oddzielną obserwacją. Dla tej samej metody sprawdź jednostkę, konwencję zapisu, akceptację wyniku i warunki. Brak któregokolwiek elementu wymaga wyjaśnienia. Dopiero przy zgodności porównaj moduły, zachowując źródło, a na końcu opisz ograniczenia.

## 3. 📋 Samodzielna praca z dokumentami

Poniższe karty są fikcyjne. Identyfikator F01 oznacza jedną papierową historię, F02 drugą, a litery A i B oznaczają wcześniejszy oraz późniejszy okres tej samej historii. Nie są to dane osób. Symbole P i Q dotyczą warunków modelowych; dla F01-A oraz F01-B tylko rekordy MIP zaakceptowane z P zostały jawnie potwierdzone jako porównywalne. Konwencje Z i M są znane; znak zapytania oznacza brak deklaracji.

| Karta | Historia i okres | Parametr | Wartość pierwotna JM | Konwencja | Warunki | Status |
|---|---|---|---:|---|---|---|
| K1 | F01-A | MIP | -20 | Z | P | zaakceptowany |
| K2 | F01-B | MIP | 15 | M | P | zaakceptowany |
| K3 | F01-B | SNIP | 24 | M | Q | zaakceptowany |
| K4 | F01-B | MIP | -28 | Z | Q | niezaakceptowany |
| K5 | F02-A | MIP | 30 | M | P | zaakceptowany |
| K6 | F02-B | MIP | 29 | ? | P | zaakceptowany |
| K7 | F02-B | SNIP | — | — | — | nie wykonano: brak dostępnego interfejsu |
| K8 | F02-B | MEP | — | — | — | odmowa udziału |

A. Ustal, które dwie karty tworzą porównywalną parę MIP dla F01. Wskaż jawne przesłanki wyboru i oblicz moduły, ich różnicę i zmianę procentową względem okresu A. Wyjaśnij dlaczego K3 i K4 mimo większej liczby bezwzględnej nie wchodzą do obliczenia. Zapisz znak i mianownik. 
B. Dla F02 wskaż co wiadomo o K5 i K6, czego nie wiadomo i czy można potwierdzić zmianę modułu. Podaj jedno konkretne pytanie do autora karty K6. Nie odgaduj konwencji z samego znaku. Czy K7 lub K8 rozstrzyga wartość MIP? Czy można wstawić zero zamiast kreski? 
C. Wyobraź sobie nową kartę K9: F01-B, MIP, -15 JM, konwencja Z, P, zaakceptowana, opisana wprost jako ponowny zapis tego samego zdarzenia K2 po zmianie sposobu prezentacji. Wykaż matematycznie równoważność zapisu. Czy K9 jest nowym niezależnym pomiarem? Opisz jak zachować historię wersji, nie dublując obserwacji.
D. Napisz krótkie przekazanie do fikcyjnego zespołu, oddzielając dane potwierdzone, nieporównywalne, niedostępne i następny krok wyjaśniający. Użyj neutralnego języka. Nie obiecuj zmiany aparatury ani nie stawiaj rozpoznania. Zaproponuj zapytanie o preferowany sposób komunikacji osoby, jej zgodę na udział pomocnika i możliwość zapewnienia dostępu przez kompetentny zespół. Odmowa i brak dostępności muszą pozostać oddzielnymi statusami.

## 4. 💬 Transfer umiejętności

W dodatkowym, niezależnym modelu H pierwsze ciśnienie wynosi -8 umownych jednostek ze znakiem, a drugie -10, przy identycznych potwierdzonych warunkach i metodzie. Wyjaśnij czy zwiększyła się liczba na osi, czy moduł, i podaj obie różnice. Następnie zapisz zdanie, które nie używa słów poprawa ani pogorszenie i identyfikuje dokładnie, którą wielkość porównano. W trzecim modelu otrzymujesz identyczny moduł 10, ale bez nazwy parametru. Wyjaśnij, dlaczego identyczność liczby nie pozwala zastąpić wcześniejszego wyniku i jak poprosić o korektę metadanych. Przed oddaniem zaznacz w odpowiedzi wszystkie miejsca, w których nie można wykonać wiarygodnego obliczenia. W tym ćwiczeniu kompletna odpowiedź to również uczciwie opisane informacje niedostępne.

## 5. Materiały źródłowe i międzynarodowe

- [1] European Respiratory Society, *ERS statement on respiratory muscle testing at rest and during exercise*, 2019, angielskojęzyczne stanowisko naukowe. https://publications.ersnet.org/lookup/pmid/30956204 — porównaj określenia metod i ich uzupełniające funkcje; nie ćwicz opisanych manewrów.
- [2] NICE, Wielka Brytania, NG42, 2016, angielskojęzyczne zalecenia dotyczące MND, sekcja respiratory function. https://www.nice.org.uk/guidance/ng42/chapter/Recommendations — znajdź wymagania kompetencji, ograniczenia i dostępność.
- [3] American College of Chest Physicians, USA, wytyczna 2023, język angielski. https://journal.chestnet.org/article/S0012-3692%2823%2900353-7/fulltext — odróżnij znaczenie różnych badań od pojedynczej liczby.
- [4] Instytut Gruźlicy i Chorób Płuc, Polska, polskojęzyczna karta informacyjna II Kliniki Chorób Płuc, bez widocznej daty publikacji. https://www.igichp.edu.pl/kliniki-oddzialy/2-klinika-chorob-pluc/ — odszukaj nazwy badań mięśni wdechowych i wydechowych oraz rolę specjalistycznej pracowni. Nie jest to norma porównania liczb.
- [5] SMA UK i zespół SMA Care UK, Wielka Brytania, angielskojęzyczny materiał edukacyjny dla rodzin i klinicystów, strona https://smauk.org.uk/sma-care-uk/for-patients-and-families/ oraz wideo z dyskusją zespołu *SMA Care UK; Respiratory, Spines and Hips*, 2025, https://www.youtube.com/watch?v=Pe14spQZqaY — pytanie do refleksji: dlaczego opieka nad osobą wymaga uzgadniania informacji różnych specjalności? Materiał społecznościowy nie jest dowodem klinicznym ani źródłem progów. Zweryfikowano tytuł, opis, związek z inicjatywą SMA Care UK i dostęp do metadanych, nie odtworzono nagrania ani nie skopiowano jego treści. Brak potwierdzenia licencji do ponownego wykorzystania; podajemy jedynie link. Inne niezweryfikowane materiały regionalne pominięto.
 
Źródła sprawdzono 25.12.2026. Materiał do recenzji dydaktycznej i klinicznej; nie jest indywidualną poradą ani formalnym uprawnieniem zawodowym. Import i działanie w Moodle nie zostały sprawdzone na żywo.

# 5.5. Enhanced MR: wspólna wartość czy wartość konkretnej klatki?

**Cel:** dla fikcyjnego obiektu Enhanced MR ustalisz wartość `Number of Averages` dla każdej klatki i rozpoznasz zapis sprzeczny ze standardem.

## Teoria

Szukaj `MR Averages Sequence` (0018,9119), a w niej pola `Number of Averages` (0018,0083). Dla danej klatki pole opisuje maksymalną liczbę akwizycji dowolnego punktu przestrzeni k, czyli danych przed rekonstrukcją obrazu. Nie jest liczbą klatek. W grupie `Shared Functional Groups Sequence` makro stosuje się do wszystkich klatek instancji. W `Per-Frame Functional Groups Sequence` pozycja pierwsza dotyczy pierwszej klatki, druga drugiej itd. Makra umieszczonego we wspólnej grupie nie wolno powtórzyć w grupie poszczególnych klatek. Nie obowiązuje więc zasada „wartość klatki nadpisuje wspólną”.

## Rozwiązany przykład

W fikcyjnej instancji A są trzy klatki. Makro MR Averages jest tylko we wspólnej grupie i zawiera 2. Zapisujesz `[2, 2, 2]`. W instancji B makro jest tylko w grupach klatek, kolejno 1, 2, 3. Zapisujesz `[1, 2, 3]`. Nie przenosisz wartości 2 z drugiej klatki na pozostałe i nie porównujesz jej z liczbą klatek w pliku.

## Ćwiczenie samodzielne

- C ma trzy klatki i zapis wspólny 4. Makra nie ma w grupach klatek.
- D ma zapis wspólny 4 oraz powtórzenie tego samego makra w drugiej klatce, też o wartości 4.
- E nie ma makra wspólnego. W wyciągu widzisz jedynie grupę trzeciej klatki z wartością 2. Wyciąg informuje wprost, że grupy pierwszej i drugiej pominięto w widoku.

Dla każdego przypadku zapisz wartości, które można przypisać, albo wskaż, dlaczego nie wolno tego zrobić bez dodatkowej kontroli.

## Odpowiedź i uzasadnienie

C: `[4, 4, 4]`, bo makro jest wspólne. D: zgłoś niezgodność struktury. Identyczność liczby niczego nie naprawia: standard zabrania podwójnego umieszczenia makra. E: w wyciągu można przypisać tylko 2 do klatki trzeciej. Brak widocznych pozycji nie dowodzi braku danych w pełnym obiekcie. Przy walidacji pełnego obiektu sprawdź też typ klatki: w makrze pole liczby akwizycji jest wymagane, gdy pierwsza wartość `Frame Type` to `ORIGINAL`.

To ćwiczenie wyłącznie z fikcyjnymi metadanymi. Nie pozwala orzekać o jakości obrazu ani o rozpoznaniu.

**Źródła:** [DICOM PS3.3: grupy funkcjonalne wieloklatkowe](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.html), [DICOM PS3.3: MR Averages Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.5.10.html).

# 8.2. Farmakoterapia w endokrynologii

> Szkic dydaktyczny: odczyt dokumentacji produktu, przekazanie planu i opis podejrzenia działania niepożądanego. Bez doboru preparatu, schematu, dawkowania ani decyzji o zmianie leczenia. Decyzje kliniczne należą do uprawnionego zespołu. Kolejne części powinny omówić grupy leków ze źródłami właściwymi dla każdej z nich.

## 1. Cele

Po ćwiczeniu uczestnik potrafi zidentyfikować właściwą charakterystykę produktu leczniczego (ChPL), wskazać sekcję odpowiadającą na postawione pytanie i zapisać czego wciąż nie wiadomo. Rozróżnia zatwierdzoną informację o jednym produkcie od rekomendacji odnoszącej się do określonej populacji. Przed przekazaniem notatki odróżnia relację osoby od sprawdzonego dokumentu.

## 2. Najpierw tożsamość produktu, potem interpretacja

W polskim kontekście punktem wyjścia jest Rejestr Produktów Leczniczych wskazany przez URPL [1]. Zapisz nazwę, moc, postać, źródło dokumentu i datę jego sprawdzenia. Jeżeli nazwy lub postaci nie można rozstrzygnąć, zanotuj informację jako niepotwierdzoną; nie dobieraj charakterystyki „najbardziej podobnego” produktu. Data otwarcia dokumentu nie jest datą jego ostatniej aktualizacji: zapisuj je oddzielnie, a brak widocznej daty oznacz jawnie.

| Pytanie do ćwiczenia | Sekcja ChPL według wzoru EMA [2] | Czego odczyt nie rozstrzyga |
|---|---|---|
| Jaki produkt opisuje dokument? | 1–3: nazwa, skład i postać | Czy tę właśnie postać dana osoba faktycznie stosuje |
| Jakie wskazania ujęto w tym dokumencie? | 4.1: wskazania | Czy odnalezione wskazanie dotyczy konkretnego przypadku |
| Gdzie osobno opisano przeciwwskazania i środki ostrożności? | 4.3: przeciwwskazania; 4.4: ostrzeżenia i środki ostrożności | Jak zespół oceni sytuację, której opis w notatce jest niepełny |
| Gdzie sprawdzić informację o interakcjach i działaniach niepożądanych? | 4.5: interakcje; 4.8: działania niepożądane | Czy zgłoszony objaw wywołał dany produkt |

## 3. Jedno pytanie, trzy różne dokumenty

| Dokument | Do czego służy w ćwiczeniu | Co zapisać przy przekazaniu |
|---|---|---|
| ChPL | Sprawdzenie informacji dotyczącej dokładnie zidentyfikowanego produktu | Nazwa, moc, postać, odsyłacz, punkt dokumentu i data sprawdzenia |
| Wytyczne kliniczne | Ustalenie, czego dotyczy rekomendacja i jaką populację obejmuje | Organizacja, rok, populacja i ograniczenie zastosowania |
| Plan zespołu opieki | Sprawdzenie tego, co uzgodniono w danym przypadku | Autor i data uzgodnienia, osoba odpowiedzialna, stan potwierdzenia |

Rozbieżność między dokumentami zapisz jako pytanie do rozstrzygnięcia i wskaż, z czego pochodzi każde stwierdzenie. Nie doklejaj punktu ChPL do planu jako nowego zalecenia. Analogicznie, brak udokumentowanego planu nie potwierdza, że planu nigdy nie było. O uzgodnieniu listy leków i odpowiedzialności za przegląd była mowa w [8.1](8_1_wprowadzenie_do_zintegrowanego_leczenia.md).

```mermaid
flowchart TD
    A["Ustal pytanie i tożsamość produktu"] --> B{"Czy potwierdzono nazwę i postać?"}
    B -->|Nie| C["Zapisz brak i poproś o weryfikację"]
    B -->|Tak| D["Odszukaj właściwy punkt ChPL"]
    D --> E["Oddziel zapis dokumentu od rekomendacji i planu"]
    E --> F["Przekaż źródło oraz pytanie otwarte"]
```

Alternatywa tekstowa: gdy produktu nie można rozpoznać, przekaż informację o braku zamiast zgadywać. Gdy tożsamość jest potwierdzona, odczytaj odpowiadającą pytaniu sekcję ChPL. W notatce oddziel odczyt dokumentu, rekomendację i aktualny plan.

## 4. Warsztat: informacja a wniosek

Pracuj na [karcie przypadków CSV](materialy/8_2_karta_zrodel_chpl.csv). Wszystkie nazwy zastępcze i dane są fikcyjne. W każdej odpowiedzi podaj ustalony fakt, brakującą informację, dokument potrzebny do weryfikacji i pytanie do osoby odpowiedzialnej. Nie proponuj dawkowania, zamiany ani odstawienia.

- **A. Dwie postacie pod podobną nazwą.** Potwierdzono nazwę z relacji, ale nie postać. Wpisz „postać niepotwierdzona”; poproś o źródło identyfikacji. Nie cytuj dokumentu pierwszego wyniku wyszukiwania.
- **B. Ostrzeżenie zapisano w rubryce „przeciwwskazanie”.** Wskaż 4.3 i 4.4 jako osobne sekcje. Skoryguj opis źródła, nie podejmując samodzielnie decyzji o zastosowaniu leku.
- **C. Ogólna rekomendacja i inna populacja.** Określ, kogo dotyczy zalecenie. Zacytowanie go nie potwierdza zgodności z aktualnym planem.
- **D. Wydruk bez oznaczenia wersji.** Zapisz wersję jako nieustaloną. Odszukaj aktualny dokument z rejestru dla potwierdzonego produktu, odnotuj źródło i datę sprawdzenia.

**Kryterium oceny:** poprawna odpowiedź wskazuje źródło lub jego brak, odróżnia fakt od hipotezy i wskazuje, co może rozstrzygnąć rozbieżność. Wpis „sprawdzono w internecie” bez dokumentu i sekcji nie spełnia kryterium.

## 5. Karta przekazania: kto zamyka pętlę monitorowania?

W tym ćwiczeniu nie ustalamy badań, terminów ani progów klinicznych. Spisujemy istniejący plan i pokazujemy jego luki. Brytyjskie wytyczne NICE NG5 uwzględniają potrzebę monitorowania w przeglądzie lekowym [3]. Używamy ich jako źródła zasad rozmowy i dokumentowania, nie jako polskich wymogów ani zaleceń dla pacjenta.

| Pole | Co wpisujesz | Czego nie dopowiadasz |
|---|---|---|
| Źródło i wersja | Nazwa dokumentu lub notatki zespołu oraz data | Nie utożsamiasz ostrzeżenia w ChPL z indywidualnym zleceniem |
| Uzgodniona czynność | Treść potwierdzonego planu lub „nie potwierdzono” | Nie ustalasz badania lub terminu na podstawie domysłu |
| Odpowiedzialność | Osobno kto organizuje kontrolę, kto ma odebrać wynik i kto potwierdza przekazanie | Nie zakładasz, że są to te same osoby |
| Stan wykonania | Odróżniasz zlecono, wykonano, wynik dostępny i odebrano | Nie nazywasz wyniku prawidłowym tylko dlatego, że jest dostępny |

**Przykład zapisu zamknięcia pętli:** „Plan zawiera uzgodnioną kontrolę. W notatce brak osoby, która odbierze wynik. Zespół ma potwierdzić właściciela zadania; nie odnotowano dotąd odebrania wyniku.” To opis obiegu informacji, nie plan leczenia.

| Przykład fikcyjny | Spodziewana reakcja uczestnika |
|---|---|
| E. Wypis potwierdza uzgodnienie kontroli, ale nie wskazuje osoby odbierającej wynik. | Wskaż lukę odpowiedzialności i poproś właściwy zespół o potwierdzenie. Nie wpisuj nazwiska z założenia. |
| F. Wynik jest widoczny, ale brak śladu jego odbioru. | Rozdziel dostępność dokumentu i potwierdzoną czynność. Nie wpisuj „sprawa zamknięta”. |
| G. Dwie notatki z różnych dni przypisują zadanie różnym członkom zespołu. | Zapisz daty i rozbieżność; poproś o ustalenie aktualnego właściciela. Nie ogłaszaj, że najnowsza notatka uchyla inną bez sprawdzenia. |
| H. Uczestnik czyta ostrzeżenie w ChPL, ale nie widzi indywidualnego planu. | Wskaż punkt źródła i zapytaj, jakie czynności uzgodniono. Nie zmieniaj planu. |

[Karta śladu przekazania (CSV)](materialy/8_2_karta_monitorowania.csv) zawiera fikcyjne wiersze E–H. W każdym ćwiczeniu oceniaj identyfikowalność źródła, jasność odpowiedzialności i wskazanie następnego kroku komunikacji, nie wybór terapii.

## 6. Podejrzenie działania niepożądanego: relacja, zgłoszenie i ocena

„Po zmianie produktu zauważono dolegliwość” opisuje następstwo w czasie. „Osoba podejrzewa związek z produktem” wiernie oddaje jej interpretację. Żadne z tych zdań samo nie dowodzi związku przyczynowego. URPL nie oczekuje od osoby zgłaszającej oceny przyczynowości i rozróżnia informacje potrzebne do przyjęcia zgłoszenia od informacji przydatnych do oceny przypadku [4,5].

| Co sprawdzasz | Co zanotować w ćwiczeniu | Co pozostaje nierozstrzygnięte |
| --- | --- | --- |
| Minimalne dane zgłoszenia | Czy można wskazać pacjenta i zgłaszającego oraz podać podejrzewany produkt i opisać reakcję. Używaj wyłącznie fikcyjnych identyfikatorów; zgłoszenie rzeczywiste ma osobny oficjalny formularz. | Kompletność minimum nie potwierdza mechanizmu ani rozpoznania. |
| Oś czasu | Co osoby relacjonują, co sprawdzono w dokumentacji, czy czas jest dokładny czy przybliżony. | Sam porządek zdarzeń nie rozstrzyga przyczyny. |
| Dane dodatkowe | Przydatne szczegóły potwierdzone w źródle, np. postać produktu i czas stosowania. Brak zapisz jawnie. | Nie zastępuj danych domysłem i nie utożsamiaj pełniejszego opisu z już przeprowadzoną oceną. |
| Dwa tory komunikacji | Oddziel zgłoszenie do nadzoru nad bezpieczeństwem leków od kontaktu z zespołem opieki w sprawie bieżącego stanu. | Złożenie zgłoszenia nie jest poradą medyczną, oceną pilności ani decyzją o zmianie leczenia. |

**Warsztat:** przygotuj jedno zdanie obserwacyjne i jedno zdanie o braku informacji. Oznacz, czy każdy element pochodzi z relacji osoby, z dokumentu, czy z własnej interpretacji. Ćwiczenie nie polega na wysłaniu zgłoszenia, zalogowaniu się do formularza lub dopisywaniu prawdziwych danych.

| Kod | Fikcyjna sytuacja | Oczekiwany wniosek |
| --- | --- | --- |
| I | Osoba wiąże nową dolegliwość z produktem A; kolejność zdarzeń jest orientacyjna. | relacja i podejrzenie; czas przybliżony. Nie potwierdzaj przyczyny na podstawie kolejności. |
| J | W opisie jest dolegliwość i grupa leków; brak nazwy podejrzewanego produktu. | brakuje identyfikacji produktu. Nie wybieraj produktu na podstawie podobnej nazwy. |
| K | Uczestnik podaje nazwę produktu i dolegliwość; brak kontaktu zgłaszającego. | brakuje pola identyfikacji zgłaszającego w ćwiczeniu. Nie wpisuj prawdziwego kontaktu do publicznego ćwiczenia. |
| L | Ktoś odnalazł dolegliwość w sekcji działań niepożądanych ChPL. | odczyt dokumentu nie potwierdza przyczyny u osoby. Nie zastępuj rozmowy z zespołem odsyłaczem do ChPL. |

[Karta ćwiczeń z podejrzeniem działania niepożądanego (CSV)](materialy/8_2_karta_podejrzenia.csv) jest kopią dydaktyczną tabeli, a nie formularzem URPL ani rejestrem pacjentów.

## Piśmiennictwo (Vancouver)

1. Urząd Rejestracji Produktów Leczniczych, Wyrobów Medycznych i Produktów Biobójczych. Rejestr produktów leczniczych [Internet; cyt. 4 gru 2026]. [Informacja URPL i dostęp do rejestru](https://www.gov.pl/web/urpl/rejestr-produktow-leczniczych3).
2. European Medicines Agency. QRD product-information annotated template, version 10.4 [Internet; cyt. 4 gru 2026]. [Wzorzec ChPL dla produktów leczniczych stosowanych u ludzi, sekcje 1–4](https://www.ema.europa.eu/en/documents/template-form/qrd-product-information-annotated-template-english-version-104_en.pdf). Źródło struktury dokumentu, nie rekomendacja terapeutyczna.
3. National Institute for Health and Care Excellence. Medicines optimisation. NG5. Zalecenie 1.4.3 [Internet; cyt. 4 gru 2026]. [Tekst wytycznych](https://www.nice.org.uk/guidance/ng5/resources/medicines-optimisation-the-safe-and-effective-use-of-medicines-to-enable-the-best-possible-outcomes-51041805253). Źródło brytyjskie; zakres przeglądu lekowego, bez przenoszenia procedur organizacyjnych.
4. Urząd Rejestracji Produktów Leczniczych, Wyrobów Medycznych i Produktów Biobójczych. [Jak zgłosić działanie niepożądane](https://www.gov.pl/web/urpl/jak-zglosic-dzialanie-niepozadane2) [Internet; cyt. 4 gru 2026]. Polska instrukcja zgłaszania; materiał nie jest poradą kliniczną.
5. Urząd Rejestracji Produktów Leczniczych, Wyrobów Medycznych i Produktów Biobójczych. [Minimum informacji](https://www.gov.pl/web/urpl/minimum-informacji3) [Internet; cyt. 4 gru 2026]. Rozróżnienie danych minimalnych i dodatkowych oraz roli zgłaszającego.

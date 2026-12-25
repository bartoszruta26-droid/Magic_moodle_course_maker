# 26.1 — Zadanie oceniane: okno obserwacji, dostępny zapis i powiązanie ze zgłoszeniem

📚 Powiązanie: [26.1 — Diagnostyka kardiologiczna](../../26_1_diagnostyka_kardiologiczna.md), moduł 26, rok II, semestr III czteroletniego kursu. Czas 80 minut. Materiał do niezależnej recenzji klinicznej i dydaktycznej. Ćwiczenie sprawdza teorię rodzajów informacji oraz praktyczną umiejętność czytania dokumentów. Nie wykonujemy badań EKG, pomiarów, zakładania urządzeń, wysiłku, prowokacji, dotyku ani terapii. Wszystkie osoby, wydarzenia i dokumenty są fikcyjne. Jednostki T to abstrakcyjne odcinki czasu na papierze, nie sekundy, minuty czy godziny badania. Symbol Z oznacza umowną cechę kartonika, nie kliniczny typ rytmu.

## 1. Cele i zasady wykonania

Po zadaniu potrafisz rozróżnić czas objęty planem obserwacji, czas z dostępnym zapisem, czas z ocenionym zapisem i czas zgłoszonego wydarzenia. Obliczasz pokrycie każdego z tych zakresów, potrafisz odczytać znaczenie dwóch identycznych odsetków dla innych pytań oraz wyjaśniasz, dlaczego brak dopasowanego zapisu nie jest dowodem braku objawu. Uczysz się przygotować odpowiedzialne przekazanie informacji z określeniem czasu, rodzaju danych, źródła i ograniczeń, bez interpretacji konkretnych krzywych medycznych. Nie wolno generować faktycznych pomiarów, pobierać danych pacjentów ani przeprowadzać czynności na uczestnikach.

Zapisz odpowiedzi na sześć zadań na papierze, podając tok rachunku i jedno zdanie interpretacji tam, gdzie jest wymagane. W badaniu rzeczywistym przy podejrzeniu ostrego zagrożenia zdrowia lub życia pomoc medyczna ma pierwszeństwo przed kompletowaniem dokumentów. Nie opóźnia się jej w oczekiwaniu na zapis z urządzenia lub na odczyt. W Polsce w sytuacji nagłego zagrożenia właściwy jest kontakt 112 lub 999 [1].

## 2. Teoria wprowadzenia

Elektrokardiografia rejestruje aktywność elektryczną serca w określonym okresie. Krótszy zapis i monitorowanie dłuższego okresu służą odmiennym pytaniom i mają różne ograniczenia; dobór metody, interpretacja sygnałów i decyzje kliniczne należą do kompetentnego zespołu [2,3]. Nie wszystkie odczucia osoby muszą mieć odpowiadające im jednoznaczne zdarzenie w dostępnym zapisie. Nie każde zdarzenie opisane w raporcie musi też zostać zauważone przez osobę. Odczucie jest informacją z wywiadu, a wynik oceny zapisu informacją o konkretnej metodzie i konkretnym przedziale. Wykrycie zbieżności czasowej nie stanowi samo w sobie dowodu przyczyny.

W naszej grze wyróżniamy następujące zbiory: P to planowany okres obserwacji, D to część P posiadająca dane, A to część D oceniona według reguły gry, S to odcinki zgłoszone w fikcyjnym dzienniku. E oznacza kartę przypisaną konkretnemu wydarzeniu, a Z jest umowną cechą oznaczoną po ocenie A. Nie oceniamy surowego sygnału, tylko czytamy gotową kartę. W szczególności zakładamy, że A zawiera się w D. Okres dostępny niekoniecznie jest oceniony, a okres oceniony niekoniecznie zawiera zgłoszenie.

Wszystkie przedziały zapisujemy jako [a,b), z początkiem włączonym i końcem niewłączonym. Długość jest różnicą b−a. Dla przedziałów rozłącznych dodajemy długości, a dla nakładających się liczymy ich sumę bez podwójnego zliczenia części wspólnej. Zdarzenie o określonym identyfikatorze i chwili może być przywołane w różnych raportach; kopia tej samej karty nie jest nowym zdarzeniem.

Mianowniki, których będziemy używać: długość P dla pokrycia dostępnością D albo oceną A, długość S dla pokrycia zgłoszenia i liczba unikalnych kart wydarzeń dla odsetka kart posiadających odpowiadającą ocenę. Rachunki te są definicjami szkoleniowymi, nie testami jakości klinicznej ani miarami skuteczności konkretnego produktu. Brak danych nie jest negatywnym wynikiem. Nie przypisujemy cechy Z odcinkowi poza A. Jeśli P lub S jest zbiorem pustym, odpowiedni iloraz jest nieokreślony, a nie automatycznie zerowy.

### Rozwiązany przykład

Plan P = [0,12), dane D = [0,10), ocena A = [0,6) oraz [8,10), zgłoszenie S = [5,9). Długość P wynosi 12 T, D wynosi 10 T (83,33% P), A wynosi 8 T (66,67% P), a S wynosi 4 T. D pokrywa cały S. A pokrywa jednak tylko [5,6) i [8,9), razem 2 T, czyli połowę S. Pozostałe 2 T zgłoszenia mają zapis dostępny, ale nieoceniony. Nie możemy nazwać tych dwóch jednostek ujemnym wynikiem. W drugim fikcyjnym odcinku S2 = [10,12) brakuje D i A w całym zgłoszeniu, choć zapis istnieje dla innych części P. W obu przypadkach zapisujemy zgłoszenie bez zastępowania go wnioskiem o braku wydarzenia.

```mermaid
flowchart TD
    A["Ustal plan P i okres zgloszenia S"] --> B["Sprawdz zakres D"]
    B --> C["Sprawdz oceniona czesc A"]
    C --> D["Porownaj A ze zgloszeniem S"]
    D --> E{"Czy ocena pokrywa cale zgloszenie?"}
    E -->|Tak| F["Podaj zakres i opis z raportu"]
    E -->|Nie| G["Oznacz luke, brak lub nieoceniony zapis"]
    F --> H["Przekaz bez diagnozy"]
    G --> H
```

Alternatywa tekstowa: ustal P oraz S, następnie odróżnij dostępny zapis D od ocenionej części A. Porównaj A ze zgłoszeniem; przy pełnym pokryciu podaj zakres i treść kompetentnego raportu, przy niepełnym nazwij lukę. W obu przypadkach przekazuj informację bez samodzielnego rozpoznania. Jeśli istnieje rzeczywisty alarm zdrowotny, uzyskanie pomocy ma pierwszeństwo przed tym schematem.

## 3. Zadania oceniane — 12 pkt

### Zadanie 1. Dwie różne kompletności (2 pkt)

Plan P = [0,16), D = [0,12), A = [0,8). Oblicz pokrycie D względem P i A względem P. Wyjaśnij różnicę między zakresem bez danych oraz zakresem z danymi, ale bez oceny. Podaj oba przedziały na osi. Nie badasz rzeczywistych sygnałów.

### Zadanie 2. Zgłoszenie a ocena (2 pkt)

W osobnym przypadku plan P = [0,14), D = [0,12), A = [1,5) oraz [7,11). Dziennik S = [4,8). Oblicz długość S, część wspólną D i S oraz część wspólną A i S. Wskaż przedział zgłoszenia mający dane, lecz pozbawiony oceny. Wyjaśnij, dlaczego pełne pokrycie danych nie musi dawać pełnego pokrycia oceną.

### Zadanie 3. Takie same odsetki, odmienne miejsca (2 pkt)

Plan w obu światach M i N to [0,10), a D obejmuje cały plan. W M oceniono A = [0,6), w N oceniono A = [4,10). W obu światach zgłoszenie S = [1,3). Oblicz pokrycie A względem P i pokrycie S oceną w każdym świecie. Czy jednakowy wskaźnik pokrycia P daje jednakowe informacje dotyczące S?

### Zadanie 4. Zdarzenie, kopia i źródło (2 pkt)

Karta R1 odnosi się do E01, chwila 2, ocena A dostępna. R2 jest kopią R1 z inną datą eksportu. R3 dotyczy E02, chwila 4, brak oceny A. R4 dotyczy E03, chwila 8, ocena A dostępna; R5 to dopisek późniejszego komentarza do E03, bez nowej obserwacji. Ile jest raportów, ile unikalnych zdarzeń i ile zdarzeń z przypisaną oceną? Podaj odsetek unikalnych zdarzeń z oceną. Uzasadnij, dlaczego nie wolno podwójnie liczyć powielonych kart.

### Zadanie 5. Uzupełnienie brakującej oceny (2 pkt)

W fikcyjnej karcie P = [0,10), D = [0,10), A1 = [0,4), S = [3,7). Wersja v2 dodaje ocenę odcinka [4,6), bez nowego zdarzenia i bez zmiany okresu D. Oblicz pokrycie S oceną przed i po uzupełnieniu. W obu przypadkach wskaż lukę. Wyjaśnij czy wzrost pokrycia jest dowodem zmiany rytmu, stanu klinicznego lub liczby zgłoszeń.

### Zadanie 6. Przekazanie z zachowaniem bezpieczeństwa (2 pkt)

Fikcyjna karta W mówi, że osoba obecnie zgłasza nagły ból w klatce piersiowej i ciężką duszność. Urządzenie konsumenckie nie wyświetla powiadomienia, a dokument medyczny ma dawne pochodzenie. Napisz dwa lub trzy zdania o priorytecie pomocy oraz o rodzaju informacji, które można przekazać. Nie formułuj rozpoznania, nie zalecaj leków, procedur ani sprawdzania reakcji na wysiłek. Nie sugeruj oczekiwania na bardziej przekonujący wynik.

## 4. Źródła i materiały uzupełniające

1. Kardiologia.gov.pl, [Zawał serca – objawy, co zrobić i dlaczego liczy się czas](https://kardiologia.gov.pl/pl/aktualnosci/zawal-serca-objawy-co-zrobic-i-dlaczego-liczy-sie-czas), PL — pilność, wezwanie pomocy.
2. Steinberg i in., [2017 ISHNE-HRS expert consensus statement on ambulatory ECG and external cardiac monitoring/telemetry](https://pubmed.ncbi.nlm.nih.gov/28480632/), 2017, EN — rodzaje monitorowania i znaczenie informacji o rytmie.
3. [Electrocardiogram (ECG)](https://www.nhs.uk/tests-and-treatments/electrocardiogram/), NHS, UK, EN — rodzaje zapisu i zakres informacji.
4. [ambulantní monitorování EKG](https://www.nzip.cz/rejstrikovy-pojem/1935), NZIP, Czechy, CS — terminologia dłuższej rejestracji.
5. Ministerstwo Zdrowia Federacji Rosyjskiej, [informacja o monitorach Holtera w obwodzie tiumeńskim](https://minzdrav.gov.ru/en/regional_news/18460-v-tyumenskuyu-oblastnuyu-bolnitsu-23-postupili-novye-holterovskie-monitory), RU, 2022 — opis dostępności usługi, nie niezależne badanie skuteczności.
6. National Health Commission, [WS/T 892—2026](https://www.nhc.gov.cn/fzs/c100048/202603/a7d6e2615e9e474fba624d2e0e5bfc83/files/WST%20892%E2%80%942026.pdf#page=6), ZH, 2026 — przykład zagranicznego standardu organizacji pracowni i raportowania alarmów; nie stosujemy jego terminów w Polsce.
7. NHS, [Heart palpitations](https://www.nhs.uk/symptoms/heart-palpitations/), EN, 2026 — informacja o objawach i potrzebie odpowiedniej oceny, numery brytyjskie nie zastępują polskich.
8. Manipal Hospitals India, [What is Holter Monitor? and Uses](https://www.youtube.com/watch?v=2IfspYIK2x4), EN, YouTube, 2021 — porównanie języka edukacji; potwierdzony publiczny opis wydawcy, bez odtwarzania i bez kopiowania chronionego nagrania.

Data sprawdzenia odnośników: 25.12.2026. Materiały międzynarodowe służą rozpoznaniu terminologii i organizacji informacji, nie odtwarzaniu procedur lub zagranicznych zasad kwalifikowania. Źródła nie definiują naszych kart P, D, A, S; jest to autorska symulacja.

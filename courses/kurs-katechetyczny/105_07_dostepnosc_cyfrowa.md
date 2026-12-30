# 105.7. Dostępność cyfrowa

## 🧩 Pracownia pojęciowa: dodatkowa treść pojawiająca się przy wskazaniu lub fokusie

*Materiał edukacyjny do recenzji dostępności i pedagogiki. Wyłącznie analiza fikcyjnych stanów papierowych.*

Materiały do katechezy mogą zawierać objaśnienia pojęć, podpisy ilustracji oraz dodatkowe informacje dotyczące źródeł. Niekiedy informacja jest widoczna stale, a niekiedy pojawia się dopiero po skierowaniu wskaźnika na wybrany element albo po otrzymaniu przez ten element fokusu klawiatury. Tego drugiego sposobu prezentacji dotyczy określone rozróżnienie w standardzie dostępności WCAG 2.2. Dla czytelnika może być istotne nie tylko to, czy dodatkowa treść się pojawiła, lecz również jak można ją zamknąć, czy można na nią przenieść wskaźnik i jak długo pozostaje widoczna.

W niniejszym rozdziale nie tworzymy ani nie modyfikujemy rzeczywistej strony internetowej. Nie piszemy kodu, nie uruchamiamy aplikacji, nie prowadzimy audytów produktów i nie stwierdzamy zgodności rzeczywistego serwisu z normą lub prawem. Analizujemy dokument W3C i długą serię wymyślonych papierowych zapisów zachowania hipotetycznych kart dostępu do informacji. Nie badamy ludzi, ich zdolności czy potrzeb zdrowotnych. Nie zbieramy danych użytkowników, nie prosimy uczestników o ujawnienie niepełnosprawności ani o symulowanie jej.

Po pracy uczestnik potrafi:

- wskazać zakres kryterium WCAG 2.2 nr 1.4.13 i jego warunek stosowania;
- rozdzielić trzy warunki dotyczące dodatkowej treści: możliwość jej zamknięcia, możliwość wskazania oraz utrzymanie widoczności;
- rozpoznać, kiedy warunek jest opisany jako nieistotny w konkretnym modelu, kiedy brakuje obserwacji, a kiedy umowne zachowanie jest z nim sprzeczne;
- wskazać wyjątki przewidziane w tekście źródłowym bez rozszerzania ich na inne wymagania;
- odczytać sekwencje stanów w fikcyjnym modelu i uzasadnić każde rozstrzygnięcie oddzielnie;
- przygotować tekstową alternatywę schematu oraz krótką notę o granicach wyniku.

## 1. Gdzie szukać rozróżnienia?

W rekomendacji W3C *Web Content Accessibility Guidelines (WCAG) 2.2* [1] kryterium 1.4.13 nosi nazwę *Content on Hover or Focus* i należy do poziomu AA. Szczegółowe objaśnienie intencji, wyjątków i zakresu znajduje się w materiale W3C WAI *Understanding SC 1.4.13* [2]. Materiał objaśniający nie zastępuje jednak brzmienia rekomendacji. W razie wątpliwości najpierw ustalamy zakres zapisu normatywnego, a następnie korzystamy z opisów pomagających zrozumieć jego zastosowanie.

W kursie zajmujemy się wyłącznie konkretną cechą dodatkowej treści. Nie jest to lekcja o kolejności przechodzenia pomiędzy kontrolkami, widoczności obramowania bieżącego elementu czy zmianie kontekstu wywołanej przez uzyskanie fokusu. Pojęcia te mogą się pojawiać w podobnych opisach interfejsu, ale odnoszą się do innych zagadnień.

W zapisach papierowych używamy słowa „wyzwalacz” jako krótkiego określenia elementu, którego wskazanie lub ustawienie na nim fokusu powoduje pojawienie się dodatkowej treści. Sam fakt, że informacja jest dodatkowa, nie przesądza jeszcze o zakresie kryterium. W 1.4.13 mowa o sytuacji, gdy uzyskanie, a następnie usunięcie wskazania lub fokusu powoduje pokazanie, a potem ukrycie dodatkowej treści. Informacje stale przedstawione na karcie albo wyświetlane jedynie po odrębnej świadomej aktywacji nie stanowią tego samego przypadku. W szczególności nie wystarcza sam rysunek prostokąta z podpowiedzią. Nota 3 rozróżnia ponadto dodatkową zawartość od samego elementu, który dopiero staje się widoczny po otrzymaniu fokusu; to drugie nie jest objęte tym kryterium.

### 2. Trzy warunki i ich granice

Nazwy angielskie będą nam pomagać w identyfikacji fragmentów standardu. Poniższe polskie oznaczenia są autorskimi pomocami dydaktycznymi, nie oficjalnymi kodami technicznymi.

| Symbol | Warunek | Pytanie do zapisu papierowego |
|---|---|---|
| Z | możliwość zamknięcia (dismissible) | czy dodatkowa treść może zniknąć bez konieczności przesunięcia wskaźnika lub fokusu? |
| W | możliwość wskazania (hoverable) | jeśli treść wywołano wskazaniem, czy można przenieść wskaźnik na tę treść tak, by nie zniknęła? |
| T | utrzymanie widoczności (persistent) | czy treść pozostaje widoczna do zajścia wskazanego w kryterium warunku zakończenia? |

Każdy z tych warunków dotyczy innego aspektu zachowania. Wyobraźmy sobie kartę, przy której objaśnienie nie znika po przeniesieniu wskaźnika na dodatkową treść. Nie wiemy jeszcze na tej podstawie, czy można zamknąć je bez zmiany położenia wskaźnika. Podobnie fakt, że dodatkowa treść pozostaje widoczna przez pewien czas, nie informuje sam w sobie o możliwości przeniesienia wskaźnika na jej obszar.

Warunek Z przewiduje dwa określone wyjątki: gdy dodatkowa treść informuje o błędzie wprowadzania danych albo nie zasłania i nie zastępuje innej treści. Nie należy rozciągać wyjątku Z na warunki W lub T. Warunek W dotyczy przypadku, gdy dodatkowa treść może być wywołana wskazaniem. Jeżeli w opisie występuje jedynie wywołanie przez fokus, nie przypisujemy automatycznie wymogu W na podstawie takiego opisu.

Warunek T mówi o utrzymaniu widoczności do chwili usunięcia wyzwalającego wskazania lub fokusu, zamknięcia dodatkowej treści przez użytkownika albo utraty aktualności informacji. Nie należy traktować arbitralnie ustawionego krótkiego czasu jako odpowiednika utraty aktualności. W zadaniach papierowych aktualność jest założeniem podanym wprost. Nie mierzymy rzeczywistych czasów czytania, nie ustalamy uniwersalnej liczby sekund i nie radzimy nikomu, jak długo powinien czytać.

Osobny wyjątek dotyczący zakresu całego kryterium występuje w przypadku, w którym sposób wizualnego przedstawienia dodatkowej treści jest kontrolowany przez program użytkownika i nie został zmieniony przez autora. W ćwiczeniach nie badamy żadnej rzeczywistej przeglądarki: odpowiednia własność jest podana w treści karty. Nie zakładamy, że każda informacja narysowana obok innej treści ma taki status.

### 3. Mapa interpretacji kart

```mermaid
flowchart TD
 A["Papierowy opis dodatkowej treści"] --> B{"Wywołanie i ukrycie przy wskazaniu lub fokusie?"}
 B -->|Nie| C["Poza tym modelem kryterium"]
 B -->|Brak danych| U["Nieustalone"]
 B -->|Tak| D{"Wyjątek kontroli prezentacji przez program użytkownika?"}
 D -->|Tak| C
 D -->|Nie| Z["Z: możliwość zamknięcia; osobno wyjątki"]
 D -->|Nie| W["W: możliwość wskazania, jeśli wywołuje ją wskaźnik"]
 D -->|Nie| T["T: utrzymanie widoczności"]
 Z --> R["Oddzielne ustalenia; nie ocena całej witryny"]
 W --> R
 T --> R
```

**Podpis i alternatywa tekstowa:** autorski schemat lektury wybranych zapisów standardu. Najpierw ustalamy, czy opisane zachowanie mieści się w zakresie, i czy nie zachodzi wyjątek dotyczący prezentacji kontrolowanej przez program użytkownika. Następnie dla każdego warunku sporządzamy niezależną notę. Jeżeli nie znamy koniecznych danych, pozostawiamy odpowiedź nieustaloną. Schemat nie stanowi algorytmu audytu i nie rozstrzyga o całym interfejsie.

## 4. 📝 Przykład rozwiązany: trzy próby dotyczące jednego objaśnienia

W fikcyjnym modelu kartonika A pojawia się etykieta z objaśnieniem po wskazaniu wyzwalacza. Jest dodatkową treścią autora, zasłania istotny fragment opisu i nie przekazuje informacji o błędzie wprowadzania danych. W umownie zapisanych stanach mamy następujące dane:

| Próba | Stan opisany |
|---|---|
| A1 | przy nieruchomym wskaźniku wybrano umowne polecenie zamknięcia; objaśnienie znika |
| A2 | w niezależnej próbie przeniesiono wskaźnik z wyzwalacza na obszar dodatkowej treści; objaśnienie pozostaje widoczne |
| A3 | w odrębnej próbie pozostawiono wskazanie wyzwalacza, nie wybrano zamknięcia, a informacja zachowuje aktualność; objaśnienie znika samo |

Na podstawie A1 można potwierdzić Z w opisanej sytuacji. A2 odnosi się do W i także dostarcza pozytywnej informacji. Natomiast A3 jest sprzeczna z T, ponieważ nie zaszedł żaden z opisanych w kryterium powodów zakończenia widoczności. Zatem nie wolno zamienić wszystkich trzech wyników w ogólną odpowiedź, że skoro można zamknąć objaśnienie, wszystkie właściwości są potwierdzone.

Zapisujemy: w modelu Z potwierdzone, W potwierdzone, T niezgodne z badanym warunkiem. Ten wynik dotyczy wyłącznie podanych obserwacji. Nie wynika z niego nic na temat innych elementów hipotetycznej witryny, różnych sposobów jej używania ani poszczególnych osób. Przy braku któregoś z zapisów nie wprowadzalibyśmy ani automatycznego wyniku pozytywnego, ani automatycznej odpowiedzi negatywnej.

## 5. 🔎 Sześć stacji papierowych

Na osobnej kartce sporządź tabelę: identyfikator przypadku, zakres, Z, W, T, uzasadnienie i brakujące dane. Użyj oznaczeń „T” dla potwierdzenia warunku (tak), „N” dla podanej sprzeczności z warunkiem, „?” dla braku informacji, „–” dla warunku niewystępującego w określonym przypadku. Gdy litera T występuje w nazwie kolumny, oznacza trwałość widoczności. W żadnej stacji nie wykonujemy działań na rzeczywistym produkcie.

### Stacja A. Najpierw ustal zakres

Rozpatrz cztery fikcyjne fragmenty. A1: podpis obrazu jest stale widoczny w dokumencie. A2: dodatkowa treść autora włącza się po uzyskaniu i wyłącza po utracie wskazania. A3: dodatkowy tekst otwiera się wyłącznie po świadomym uruchomieniu osobnego polecenia, a nie przy najechaniu lub fokusie. A4: dodatkowa prezentacja kontrolowana jest całkowicie przez program użytkownika i nie została zmodyfikowana przez autora.

1. Wskaż, w którym opisie występuje badany zakres i w którym zastosowano opisany wyjątek. Nie utożsamiaj wszystkich dodatkowych informacji ze zjawiskiem objętym kryterium.
2. Przy A2 wypisz trzy pytania, na które nie mamy jeszcze odpowiedzi. Samo określenie wyzwalacza nie mówi, czy można zamknąć objaśnienie, wskazać jego zawartość ani jak długo pozostaje widoczne.
3. Zredaguj krótką notę odróżniającą sytuację poza zakresem od pozytywnego wyniku badania. Nie przedstawiaj wykreślenia pytania z tabeli jako dowodu zgodności danego rozwiązania.

### Stacja B. Kiedy znamy tylko jeden warunek?

W trzech niezależnych modelach B1–B3 dodatkowa treść autora pojawia się po wskazaniu, zasłania istotny tekst, nie jest komunikatem o błędzie. W B1 zapisano wyłącznie, że można zamknąć objaśnienie bez przesuwania wskaźnika. W B2 zapisano, że przeniesienie wskaźnika na objaśnienie natychmiast je ukrywa. W B3 podano, że tekst zachowuje widoczność do chwili celowego zamknięcia; wskazanie nie zostaje w tym czasie usunięte.

1. Dla każdej karty wypełnij tylko odpowiednie pole Z, W lub T. Przy pozostałych zachowaj znak zapytania.
2. Wytłumacz, dlaczego pozytywny wynik B1 nie jest dowodem pozytywnego wyniku W. Przy B2 odróżnij treść obserwacji od wniosku o przyczynie jej zniknięcia; znamy zapis zachowania, nie mechanizm techniczny.
3. Zaproponuj dwie różne hipotetyczne wersje brakujących danych w B3: jedną zgodną z W i drugą z nim sprzeczną. Czy obie mogą współistnieć z podaną obserwacją T, jeśli odnoszą się do odrębnych prób?

### Stacja C. Wyjątki nie są przenośne

C1 opisuje dodatkową treść wywoływaną wskazaniem, która nie zasłania ani nie zastępuje innej treści. C2 opisuje dodatkowy komunikat o błędzie wprowadzania danych, również wywołany wskazaniem. C3 opisuje objaśnienie zasłaniające istotny tekst, nie będące komunikatem o błędzie. Wszystkie trzy są prezentowane przez autora. W każdym przypadku zapisano, że nie ma możliwości zamknięcia bez przesuwania wskaźnika. Brak danych o utrzymaniu widoczności i możliwości przeniesienia wskaźnika.

1. Rozpatrz osobno Z dla C1, C2 i C3. Wskaż, dlaczego nie wolno stwierdzić sprzeczności Z dla każdego z tych przypadków.
2. Wyjaśnij, dlaczego wyjątek od Z nie pozwala zastąpić znaków zapytania w kolumnach W i T kreskami. Zapisz hipotezę o zachowaniu W, której nie rozstrzygają dane C1.
3. Sporządź poprawioną notę do zdania „Komunikat o błędzie jest zwolniony z całego kryterium”. Podaj dokładnie, którego warunku dotyczy wyjątek w analizowanym źródle.

### Stacja D. Faktyczna przyczyna zakończenia widoczności

Każdy z pięciu opisów D dotyczy treści, która przed chwilą pojawiła się przy wyzwalaczu. D1: treść zniknęła po celowym zamknięciu. D2: zachowała widoczność, dopóki wyzwalające wskazanie nie zostało usunięte; następnie zniknęła. D3: zniknęła, gdy informacja według danych modelu utraciła aktualność. D4: zniknęła mimo pozostawienia wskazania, bez zamknięcia i przy zachowanej aktualności. D5: opis mówi tylko „treść zniknęła”, bez wyjaśnienia kiedy i dlaczego.

1. Dla każdej karty ustal związek z T. Dozwolony w opisie warunek zakończenia nie musi dostarczać informacji o wszystkich innych zachowaniach treści, ale nie jest tym samym co utrata widoczności bez powodu wymienionego w źródle.
2. Oddziel D3 od D4. Nie traktuj każdej zmiany czasu jako utraty ważności informacji. Wskaż, jakie jawne założenie występuje tylko w D3.
3. Napisz pytanie redakcyjne dla D5. Nie twórz uniwersalnego czasu wyświetlania na podstawie swoich przyzwyczajeń. Zadaj pytanie o warunek zakończenia, nie o cechy lub szybkość konkretnego czytelnika.

### Stacja E. Wskaźnik a fokus

E1 przedstawia dodatkową treść wywoływaną wyłącznie przez fokus, którą można zamknąć bez zmiany fokusu. Zasłania istotny fragment i nie jest komunikatem o błędzie. Nie podano, kiedy znika sama. E2 przedstawia dodatkową treść wywoływaną wskazaniem; po przeniesieniu wskaźnika na dodatkową treść znika. Nie ma informacji o jej samoczynnym znikaniu przy pozostawieniu wskazania.

1. Wskaż, dlaczego W w modelu E1 nie jest tym samym przypadkiem co W w E2. Jak zapisać ten brak warunku w E1 oraz sprzeczność z wymaganiem W w E2?
2. Porównaj Z w E1 i E2. W pierwszej karcie znamy określone zachowanie przy fokusie, w drugiej nie znamy mechanizmu zamknięcia. Nie uzupełniaj tego pola na podstawie opisu W.
3. Dopisz do obu kart oddzielną notę o T. Jeżeli nie ma wystarczających danych, zachowaj „?”. Nie przedstawiaj przykładu jako kompletnego badania dostępności przy użyciu różnych sposobów obsługi.

### Stacja F. Recenzja końcowego arkusza

Wymyślony arkusz F opisuje tę samą dodatkową treść autora, wywoływaną przez wskazanie. Nie dotyczy błędu i zakrywa istotny opis. Podano, że użytkownik może ją zamknąć bez przesunięcia wskaźnika. W niezależnej próbie treść pozostaje na ekranie, kiedy wskaźnik przechodzi na jej obszar. W trzeciej próbie znika pomimo trwającego wskazania i aktualnej informacji, bez polecenia zamknięcia. Pod arkuszem znajduje się zdanie: „Wszystkie wymagania WCAG są spełnione, ponieważ objaśnienie da się zamknąć”.

1. Wypełnij trzy pola Z, W i T, podając po jednym fakcie uzasadniającym każde ustalenie. Oddziel korzystne i niekorzystne wyniki w tym jednym opisie.
2. Popraw końcowe zdanie, odróżniając trzy właściwości od pełnej zgodności z kryteriami. Nie wyprowadzaj wniosku dotyczącego jakiejkolwiek istniejącej witryny.
3. Przygotuj krótką alternatywę tekstową dla czytelnika, który nie korzysta z diagramu. Zapis nie musi przedstawiać kształtu kart, lecz powinien zachować ten sam zakres, trzy wyniki i ich uzasadnienie.

## 6. ✅ Klucz i rubryka

**A.** A2 jest przykładem badanego zakresu, choć nie znamy jego wyników. A1 i A3 nie opisują wskazanego mechanizmu uzyskania i utraty wskazania lub fokusu. A4 przedstawia osobny wyjątek dotyczący kontroli prezentacji przez program użytkownika. Odpowiedź „poza zakresem” nie oznacza pozytywnego wyniku innej oceny.

**B.** B1: Z potwierdzone, pozostałe nieustalone. B2: W sprzeczne, pozostałe nieustalone. B3: T potwierdzone w opisanej próbie do zamknięcia, Z i W nieustalone. Próbę przeniesienia wskaźnika na dodatkową treść można opisać pozytywnie lub negatywnie niezależnie od podanej próby utrzymania wskazania. Żadna z tych możliwości nie jest nowym faktem w zadaniu.

**C.** C1 i C2: stosuje się wyjątek dotyczący Z. C3: w podanym przypadku nie potwierdzono żadnego wyjątku, a niemożność zamknięcia bez ruchu jest sprzeczna z Z. W i T pozostają nieustalone we wszystkich kartach. Wyjątek nie obejmuje automatycznie pozostałych warunków.

**D.** D1, D2 i D3 przedstawiają zakończenia dopuszczone w T; ich opisy samodzielnie nie potwierdzają innych wymaganych zachowań. D4 jest sprzeczne z T. D5 nie pozwala ustalić wyniku. Pytanie redakcyjne powinno dotyczyć tego, czy usunięto wyzwalacz, zamknięto treść albo utraciła ona aktualność.

**E.** W E1 warunek W nie znajduje zastosowania, ponieważ treść jest wywoływana wyłącznie przez fokus. E2 opisuje konkretną sprzeczność z W. Z w E1 potwierdzono; Z w E2 pozostaje otwarte. Nie ma wystarczających danych o T w obu przypadkach.

**F.** Z i W potwierdzone, T sprzeczne. Poprawiona nota: „W modelu opisano możliwość zamknięcia i przeniesienia wskaźnika na treść, lecz dodatkowa treść znika bez wymaganego warunku zakończenia widoczności. Wynik dotyczy wyłącznie podanych stanów. Nie stanowi potwierdzenia zgodności całej witryny”. Pełna alternatywa tekstowa powinna zawierać wszystkie trzy ustalenia.

| Kryterium | 2 punkty | 1 punkt | 0 punktów |
|---|---|---|---|
| Zakres | poprawnie oddzielone przypadki | jedno niejasne | brak |
| Z | warunek i wyjątki | częściowe | pomieszane |
| W | uwzględnia wywołanie wskazaniem | częściowe | brak |
| T | prawidłowe warunki zakończenia | niepełne | dowolny czas |
| Nieustalone | nie zastępuje braku odpowiedzi domysłem | jedno przeoczenie | domysły |
| Granice | bez realnych audytów i roszczeń | brak zastrzeżenia | nieuzasadnione twierdzenia |

Maksymalnie 12 punktów. Oceniana jest tylko poprawność odczytania zadanych opisów, nie zdolność obsługi rzeczywistego produktu ani kompetencje zawodowe.

## 7. 📚 Źródła i materiały uzupełniające

1. W3C, [WCAG 2.2 — 1.4.13 Content on Hover or Focus](https://www.w3.org/TR/WCAG22/#content-on-hover-or-focus), EN, rekomendacja W3C, tekst normatywny kryterium i wyjątków.
2. W3C WAI, [Understanding SC 1.4.13](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus.html), EN, dokument objaśniający zakres oraz intencję warunków.
3. W3C WAI, [Failure F114](https://www.w3.org/WAI/WCAG22/Techniques/failures/F114), EN, przykład problemu z zamknięciem treści; w pracowni wyłącznie źródło interpretacyjne, bez przeprowadzania rzeczywistych prób.

Zweryfikowano 30.12.2026. Multimedia pomocnicze, niewymagane do pracy:

| Materiał | Język, data | Dostęp i znaczenie |
|---|---|---|
| [Testing 1.4.13 Content on Hover or Focus](https://www.youtube.com/watch?v=2uM2mHNiSO4), Accessible Web, Manual Audit Mondays | tytuł EN, indeks wskazuje 2025, dokładny dzień niepotwierdzony | tematyka trzech warunków; tylko metadane, bez odtwarzania i bez potwierdzenia licencji; nie wykonujemy demonstracji |
| [WCAG 1.4.13 Content on Hover](https://www.youtube.com/watch?v=fDW4HUkLmKo), materiał opisany w katalogu Designed.org [karta wideo](https://prism.designed.org/videos/wcag-1-4-13-content-on-hover) | tytuł EN, indeks wskazuje 2025, autor nagrania i dokładna data niepotwierdzone | kontekst trzech pojęć; bez potwierdzenia odtwarzania/licencji |
| [WCAG 1.4.13 Content on Hover or Focus: menu, tooltip, Escape and a mixed test](https://designed.org/videos/wcag-1-4-13-content-on-hover-or-focus-menu-tooltip-escape-and-a-mixed-test-w), DockAccess (karta Designed.org) | EN, indeks wskazuje grudzień 2026, dokładny dzień niepotwierdzony | publiczna karta materiału; nie odtwarzamy ani nie powielamy technicznego pokazu, licencja niepotwierdzona |

Treści multimedialne nie zastępują pierwotnego standardu. Publiczny adres nie daje automatycznie prawa do kopiowania. Nie pobierano filmów, muzyki ani grafik. Diagram i zestawy stanów są autorskie.

**Podsumowanie:** możliwość zamknięcia, możliwość wskazania i utrzymanie widoczności to odrębne właściwości. Należy odczytywać je wraz z zakresem i wyjątkami źródła, nie zastępując brakujących danych domysłem. Materiał nie stanowi audytu ani porady prawnej i wymaga recenzji przed użyciem w kursie.

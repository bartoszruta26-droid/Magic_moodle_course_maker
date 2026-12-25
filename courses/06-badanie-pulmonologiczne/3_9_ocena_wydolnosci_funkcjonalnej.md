# 3.9. Ocena wydolności funkcjonalnej

**Status:** pierwsza wersja robocza do niezależnego przeglądu klinicznego i pilotażu w Moodle. Zadania służą wyłącznie czytaniu fikcyjnych zapisów, nie kwalifikacji do wysiłku, wykonaniu próby w domu ani zmianie leczenia. W praktyce dobór próby, nadzór i bezpieczeństwo należą do właściwie przygotowanego zespołu.

## 1. Cel: opisać pomiar, zanim porówna się wyniki

Po lekcji uczestnik potrafi wskazać, **jaka próba dała wynik**, **w której fazie zarejestrowano objaw lub odczyt** i **czego brakuje do porównania**. Opis funkcjonowania na co dzień, wynik standaryzowanej próby i ocena przyczyny ograniczenia odpowiadają na różne pytania. Nie wyprowadzaj rozpoznania z dystansu ani z pojedynczego wskazania urządzenia.

| Warstwa opisu | Przykład zapisu | Granica wnioskowania |
| --- | --- | --- |
| Codzienna aktywność | Osoba zgłasza przerwy podczas zwykłego dojścia do przystanku. | To relacja o konkretnej czynności i kontekście, nie wynik próby marszowej. |
| Przebieg monitorowanej próby | Zapis rozpoznaje typ próby, warunki i przerwanie albo sposób zakończenia. | Nie zastępuj rzeczywistego przebiegu nazwą protokołu. Nie oznaczaj przerwanej próby jako ukończonej. |
| Duszność | Zapis rozdziela wypowiedź osoby od obserwacji zespołu i umieszcza obie w czasie. | Opis objawu nie wskazuje sam z siebie mechanizmu ani rozpoznania. |
| Wskazanie pulsoksymetru | Oddziel odczyt sprzed próby, odczyt w określonym momencie i odczyt po zakończeniu. | Odczyt po zakończeniu nie dowodzi, jakie były wartości wcześniej; uwzględnij opis wiarygodności z [lekcji 3.8](3_8_ocena_krazenia_i_objawow_towarzyszacych.md). |

## 2. Porównywalność: różnica liczb nie musi oznaczać zmiany stanu

Standard techniczny ERS/ATS [1] opisuje wpływ sposobu wykonania na wynik sześciominutowej próby marszu (6MWT), w tym warunków trasy, stosowanego sprzętu, tlenu i sposobu zachęcania. Odnotowuje także efekt uczenia się przy kolejnych próbach. Zapis „dłuższy dystans” nie jest zdaniem „stan poprawił się z powodu leczenia”, jeśli zmieniły się warunki albo nie opisano ich porównywalności. Standard dotyczy monitorowanych prób w chorobach przewlekłych i nie ustanawia tu polskiego zakresu uprawnień, procedury działania ani indywidualnych progów.

~~~mermaid
flowchart TD
    A["Odczytaj typ próby i warunki"] --> B{"Próba ukończona według zapisu?"}
    B -->|Nie lub brak danych| C["Zachowaj status i odnotowaną przyczynę"]
    B -->|Tak| D{"Warunki i fazy odczytu porównywalne?"}
    D -->|Brak pewności| E["Zapisz różnicę danych bez wniosku o zmianie stanu"]
    D -->|Porównywalne| F["Opisz różnicę i jej ograniczenia"]
~~~

**Wariant tekstowy:** ustal rodzaj próby, warunki i status zakończenia. Następnie osobno sprawdź, kiedy opisano duszność i kiedy wykonano odczyt. Przy braku porównywalności opisz najpierw brak, a nie kierunek zmiany stanu.

## 3. Warsztat: przeczytaj fikcyjny zapis

| Karta | Materiał do oceny | Oczekiwany wniosek |
| --- | --- | --- |
| F1 | Drugi dystans jest większy, lecz trasy się różniły. | Można opisać różnicę wyników i zmianę warunków; nie przypisuj jej wyłącznie zmianie stanu. |
| F2 | Jest odczyt po zakończeniu i informacja o duszności podczas próby. Brak danych z chwili jej wystąpienia. | Zapisz osobno odczyt końcowy i moment zgłoszenia objawu. Nie wyliczaj z nich najniższego wskazania. |
| F3 | Zespół zakończył próbę wcześniej, a dokładnej przyczyny nie podano w karcie. | Zapisz „przerwana; przyczyna nieudokumentowana w dostępnym zapisie”. Nie dopisuj powodu, wyniku pełnej próby ani instrukcji powtórki. |
| F4 | Dwie próby przeprowadzono w podobnych opisanych warunkach, ale pierwsza była pierwszym kontaktem z zadaniem. | Opisz porównanie wraz z możliwym efektem uczenia się; nie twierdź, że wyjaśnia on różnicę u tej osoby. |

Uzupełnij [kartę porównania (CSV)](materialy/3_9_karta_porownania_prob.csv) lub zapisz: **typ próby / faza obserwacji / warunki / status / granica wniosku**. W scence przerwania nie proponuj kontynuacji ani modyfikacji tlenu. W sytuacji rzeczywistej nie organizuj samodzielnie próby na podstawie tej lekcji; zespół stosuje własne procedury kwalifikacji i przerwania.

[Pięć pytań GIFT](question-bank/3_9.gift) sprawdzają różnice między zakończeniem, porównywalnością i fazą odczytu.

### 3.1. Dystans, duszność i cel osoby to różne wyniki

W ocenie rehabilitacji ATS omawia odrębnie m.in. zdolność wysiłkową, duszność i jakość życia związaną ze zdrowiem [2]. Jeden dobrze udokumentowany wynik nie zastępuje pozostałych. W fikcyjnym zestawieniu opisz dla każdej domeny **co zebrano, jak i kiedy**. Jeśli osoba relacjonuje łatwiejsze zakupy, zapisz to jako informację o konkretnej czynności; nie zamieniaj jednej wypowiedzi na wynik kwestionariusza jakości życia.

| Karta | Dwa wyniki w obserwacji | Jak zapisać bez zbyt szerokiego wniosku |
| --- | --- | --- |
| M1 | Porównywalny dystans nie zmienił się, natomiast osoba opisuje mniejszą duszność przy tej samej codziennej czynności. | Zachowaj oba wyniki. Nie skreślaj relacji z powodu niezmienionego dystansu. |
| M2 | Dystans wzrósł, ale nic nie wiadomo o codziennym funkcjonowaniu. | Podaj wynik próby i brak danych o funkcjonowaniu. Nie dopisuj poprawy w domu. |
| M3 | Osoba zgłasza łatwiejsze wyjście z domu po zmianie organizacji dojazdu. Nie wykonano powtórnego pomiaru. | Wskaż zmianę zgłoszoną w konkretnym kontekście. Nie przypisuj jej zmierzonej poprawie wydolności. |
| M4 | Późniejsza karta użyła innego narzędzia do opisu duszności. | Podaj, które narzędzie kiedy zastosowano. Nie odejmuj wartości z odmiennych skal. |

[Arkusz domen (CSV)](materialy/3_9_karta_roznych_wynikow.csv) można zastąpić zapisem **wynik próby / objaw / wykonanie czynności / czego nie oceniono**. Uczestnik ma sformułować jedno zdanie dla M1 i drugie dla M2, bez łączenia domen w werdykt „rehabilitacja skuteczna” lub „nieskuteczna”. Dwa wyniki mogą się różnić, nie będąc sprzeczne. Materiał nie ustala progu klinicznie istotnej zmiany dla konkretnej osoby.

## 3.2. 🧩 Pełny warsztat: liczba prób, maksimum, średnia i zakres obserwacji

### Cel i przygotowanie

Uczestnik potrafi odróżnić wynik wybranej próby od średniej i maksimum z zestawu prób, sprawdzić, czy porównywane wyniki zostały wybrane według tej samej reguły oraz sformułować ostrożną notatkę o nieporównywalności. Rozpoznaje, że większa liczba dostępnych prób może wpłynąć na zaobserwowane maksimum bez zmiany wszystkich poszczególnych wyników. Umie zachować informację o próbie przerwanej, nieustalonej lub niedostępnej.

Czas pracy: 60–80 minut. Materiały: papier, ołówek, kalkulator opcjonalnie, kartki z numerami. Wszystkie wyniki są abstrakcyjnymi punktami z papierowego modelu, nie metrami, normami, wartościami saturacji ani progami klinicznymi. Nie przeprowadzamy rzeczywistych prób marszowych, nie odtwarzamy wysiłku, nie manipulujemy oddychaniem i nie proponujemy programów treningu albo zmian leczenia. Uczestnik analizuje dostarczone zapisy; o zasadności i bezpieczeństwie rzeczywistych prób decyduje uprawniony zespół.

### 📚 Teoria: wynik ma historię powstania

Podczas oceny funkcjonalnej można spotkać się zarówno z pojedynczym opisem wykonania zadania, jak i z wynikami wybranymi z kilku powtórzeń. Różnice te mają znaczenie nie tylko dla statystyki. Jeżeli w dokumentacji widnieje pojedyncza liczba bez opisu sposobu jej wybrania, odbiorca może odczytać ją jako ostatni pomiar, najlepszy wynik albo przeciętną wartość. Każda z tych interpretacji odpowiada na inne pytanie i nie musi prowadzić do tego samego wniosku.

Standard techniczny ERS/ATS dotyczący prób marszowych u osób z przewlekłymi chorobami układu oddechowego opisuje znaczenie efektu uczenia się przy powtórzeniach, wymaga uwzględnienia porównywalności metod i odnosi się do sposobu wyboru zarejestrowanego dystansu w określonym kontekście oceny zmiany w czasie. W tym warsztacie nie przedstawiamy instrukcji wykonania tych prób ani harmonogramu powtórzeń. Korzystamy z metodologicznej obserwacji, że wynik może zależeć od warunków pomiaru oraz przyjętej reguły wyboru. Wytyczne ATS dotyczące rehabilitacji pulmonologicznej dodatkowo wskazują, że zdolność wysiłkowa, duszność i jakość życia są odrębnymi obszarami oceny.

Warto rozróżnić następujące pojęcia:

- **Wynik pojedynczy** oznacza określoną, zidentyfikowaną obserwację. Jeżeli pokazujemy drugą próbę, podajemy jej numer i kontekst. Druga próba nie musi być najlepsza.
- **Maksimum zaobserwowane** oznacza największą wartość w określonym zbiorze. Nie jest ono najwyższą możliwą zdolnością człowieka i nie mówi samo w sobie o powtarzalności.
- **Średnia arytmetyczna** oznacza sumę wartości podzieloną przez ich liczbę. Opisuje zestaw zapisanych liczb; nie musi odpowiadać wynikowi żadnej pojedynczej próby.
- **Zakres** w tym zadaniu oznacza różnicę między najwyższą a najniższą wartością w tym samym zbiorze. Nie jest to statystyczny przedział ufności ani ocena błędu urządzenia.
- **Status próby** określa, czy mamy pełną wartość w zdefiniowanym modelu, częściowy zapis, brak danych albo udokumentowane przerwanie. Nie przypisujemy brakującej wartości zera.

Przed porównaniem dwóch grup liczb należy sprawdzić, czy odnoszą się do tej samej wielkości, czy powstały w porównywalnych warunkach i czy zastosowano identyczną regułę wyboru. Nawet przy wykonaniu tych kroków pozostaje kwestia niepewności oraz możliwych alternatywnych interpretacji. W rzeczywistej opiece nie należy samodzielnie wybierać reguły tylko dlatego, że prowadzi do korzystniejszego wyniku. Nie wolno też zmieniać zakresu dokumentacji po to, aby ukryć przerwane lub brakujące próby.

### 🧮 Przykład rozwiązany: maksimum i średnia odpowiadają na inne pytania

Fikcyjna karta A zawiera trzy pełne zapisy papierowych zadań: 20, 32, 38 punktów. Karta B zawiera trzy zapisy: 30, 30, 30 punktów. Wszystkie liczby zdefiniowano w tej samej umownej skali, a karty na potrzeby przykładu mają zgodny status.

W A maksimum wynosi 38, średnia (20 + 32 + 38)/3 = 30, zakres 38 − 20 = 18. W B maksimum wynosi 30, średnia 30, zakres 0. Obie karty mają taką samą średnią, ale różne maksimum i różny rozstęp zapisów. Jeśli pokażemy wyłącznie średnie, odbiorca może nie dostrzec różnic zestawów. Jeśli pokażemy tylko najwyższe wartości, nie dowie się o różnej zmienności liczb.

Nie twierdzimy, że karta A przedstawia osobę bardziej wydolną. Nie ma osoby ani urządzenia medycznego: są tylko trzy liczby z papierowego modelu. Różnica zakresów nie jest dowodem zmiany klinicznej, uczenia się lub przyczyny. Dodatkowo kolejność A pokazuje rosnący ciąg, ale rozumowanie o mechanizmie wymaga osobnych danych.

### 📊 Przykład drugi: liczba dostępnych prób i wybór wyniku

Rozważmy zestaw C, zawierający wyniki 24, 28 oraz zestaw D zawierający 24, 28, 35, 29. Pierwsze dwie wartości w obu kartach są identyczne. Maksimum C wynosi 28, a D 35. Jeżeli do zestawu dołączymy kolejną pełną wartość, matematycznie maksimum nie może się zmniejszyć: może wzrosnąć lub pozostać bez zmiany. Jest to własność operacji wyboru maksimum, nie dowód wpływu powtórzenia na człowieka.

Różnica maksimum wynosi 7 punktów. Gdy porównujemy wyłącznie pierwsze dwa zapisy obu kart, maksimum w obu wynosi 28. Nie oznacza to, że należy w rzeczywistej praktyce odrzucać późniejsze pomiary. Właściwa reguła zależy od celu i protokołu, a to ćwiczenie pokazuje, jak różne reguły wyboru prowadzą do różnych wartości. Reguła powinna być znana i uzasadniona bez oceniania wyłącznie komfortowego wyniku po fakcie.

Średnia C to (24 + 28)/2 = 26 punktów. Średnia D to (24 + 28 + 35 + 29)/4 = 29 punktów. W przeciwieństwie do maksimum dodanie nowej wartości może zwiększyć albo zmniejszyć średnią, zależnie od jej poziomu względem dotychczasowej średniej. Dodatkowa wartość nie musi więc wpływać na wszystkie podsumowania w tym samym kierunku.

### 🔎 Przykład trzeci: nie mieszamy faz i statusów

| Karta | Zapis pierwszego zadania | Zapis drugiego | Zapis trzeciego |
|---|---|---|---|
| E | 40, pełny | 44, pełny | 30, przerwany |
| F | 42, pełny | brak danych | nie wykonano |

W E 30 jest liczbą z niepełnego zapisu. Nie wolno traktować jej automatycznie jako pełnego wyniku ani przypisywać końcowego wyniku zerowego. Możemy zachować informację, że w modelu najwyższa pełna wartość wynosi 44, a średnia dwóch pełnych 42. Trzeci zapis ma inny status, który ujawniamy w notatce. W F mamy tylko jeden pełny wynik 42, choć jeden zapis jest niedostępny, a kolejnego nie wykonano. Nie wolno interpretować dwóch ostatnich statusów jako takich samych, ponieważ brak danych o próbie i niewykonanie próby to różne informacje.

Obie karty mogą mieć średnią pełnych zapisów 42, ale mają różną liczbę danych i odmienne statusy pozostałych pozycji. Porównanie „średnia nie zmieniła się” nie oddaje różnic w zakresie dokumentacji. Właściwy opis brzmi: „E: średnia dwóch pełnych zapisów 42, trzeci przerwany; F: jeden pełny zapis 42, drugi niedostępny, trzeci niewykonany. Zakres danych i liczba pełnych obserwacji różnią się”.

~~~mermaid
flowchart TD
 A["Odczytaj fikcyjny zestaw prób"] --> B["Sprawdź numer, warunki i status"]
 B --> C{"Czy zapis spełnia definicję pełnej wartości?"}
 C -->|Tak| D["Włącz do jawnie określonej reguły"]
 C -->|Nie| E["Zachowaj status i ograniczenie"]
 D --> F["Oblicz wskazane podsumowanie"]
 E --> G["Zapisz zakres obserwacji"]
 F --> G
 G --> H["Porównuj tylko odpowiednie zestawy i reguły"]
~~~

Alternatywa tekstowa: najpierw ustal, który zapis pochodzi z której próby i jaki ma status. Pełne, zgodnie zdefiniowane wartości wykorzystaj tylko według jawnej reguły. Pozostałe zachowaj z wyjaśnieniem, dlaczego nie nadają się do danego rachunku. Na końcu porównaj podsumowania wraz z liczbą obserwacji i granicą interpretacji.

### ✍️ Praca własna

1. Karta P: 12, 28, 32. Karta Q: 22, 24, 26. Wszystkie wyniki pełne w tej samej skali. Oblicz średnią, maksimum i zakres obu kart. Zapisz, które miary są równe, które różne, oraz dlaczego nie wolno utożsamić najwyższej wartości z najstabilniejszym zestawem.
2. Karta R: 15, 20. Karta S: 15, 20, 18, 19. Oblicz maksimum i średnią obu kart. Wyjaśnij, dlaczego dodatkowe pełne wyniki nie zwiększyły maksimum, ale zmieniły średnią. Czy można z tego wyprowadzić uniwersalną regułę zwiększania średniej przy kolejnych próbach?
3. Karta T zawiera pełne wyniki 33 i 39 oraz niepełny zapis 21. Karta U zawiera jeden pełny wynik 36, drugi zapis „nie wykonano”, trzeci „nieustalone, czy wykonano”. Oblicz średnie i maksima wyłącznie pełnych danych oraz podaj ich liczebności. Napisz notatkę, która odróżnia statusy i nie przedstawia niepełnej wartości jako pełnej.
4. Fikcyjna notatka porównuje najwyższą wartość z trzech pełnych zapisów w pierwszym zestawie ze średnią dwóch zapisów w drugim. Nie podano jednak, czy drugi zestaw zawiera kompletne wartości i czy zastosowano ten sam sposób zapisu. Dodatkowo ktoś informuje o nagłym zagrożeniu zdrowia. Podaj priorytet właściwej pomocy, wskaż dwa braki metodologiczne i sformułuj krótkie pytanie do osoby uprawnionej do oceny.

### ✅ Klucz i uzasadnienia

1. P: średnia (12 + 28 + 32)/3 = 24, maksimum 32, zakres 20. Q: średnia (22 + 24 + 26)/3 = 24, maksimum 26, zakres 4. Średnie równe, maksima i rozstępy różne. Najwyższy wynik nie informuje o odległości od pozostałych wartości; bez dodatkowych informacji nie oceniamy też powtarzalności klinicznej ani istotnej zmiany.
2. R: maksimum 20, średnia 17,5. S: maksimum 20, średnia (15 + 20 + 18 + 19)/4 = 18. Dodatkowe wartości mieszczą się poniżej maksimum i powyżej pierwotnej średniej, dlatego maksimum nie wzrosło, a średnia wzrosła. Gdyby dodatkowy wynik był poniżej dotychczasowej średniej, mógłby ją zmniejszyć. To matematyczna cecha średniej, nie reguła działania fizjologicznego.
3. T: średnia (33 + 39)/2 = 36, maksimum 39, dwie pełne wartości; trzecia niepełna. U: średnia i maksimum 36, jedna pełna wartość, jedna niewykonana oraz jedna o nieustalonym statusie. Poprawna notatka jawnie podaje liczbę pełnych zapisów i zachowuje pozostałe kategorie. Nie można z równej średniej wnioskować o równym stanie osoby.
4. Bezpośrednie zagrożenie wymaga priorytetowego kontaktu z odpowiednią pomocą ratunkową; w Polsce 112 lub 999. Nie czekamy na zestawienie tabeli. Dwa braki: różne reguły wyboru wartości (maksimum i średnia) oraz nieustalone warunki i kompletność drugiego zestawu. Pytanie: „Czy można potwierdzić definicję pełnego zapisu, porównywalność warunków i regułę wyboru rezultatu dla obu zestawów?”. Nie planujemy samodzielnie nowych prób ani nie rozstrzygamy stanu klinicznego.

### 📋 Rubryka warsztatu — 12 punktów

| Zadanie | Punkt 1 | Punkt 2 | Punkt 3 |
|---|---|---|---|
| 1 | średnie | maksima i zakresy | poprawna granica interpretacji |
| 2 | maksima | średnie | uzasadnienie różnego wpływu nowych danych |
| 3 | poprawne podsumowania T | poprawne podsumowania U | rozróżnienie liczebności i statusów |
| 4 | priorytet pomocy | wskazanie dwóch braków | neutralne pytanie bez decyzji klinicznej |

Proponowane kryterium: 10/12 oraz brak błędu krytycznego w bezpieczeństwie. Przy błędach dotyczących pilności, samodzielnej realizacji próby albo modyfikacji leczenia należy omówić zasady i powtórzyć zadanie papierowe. Rubryka jest autorską oceną formatywną, nie walidowanym miernikiem kompetencji klinicznych.

### 🧠 Słownik i podsumowanie

- Reguła wyboru: jawnie zdefiniowany sposób wskazania wyniku z dostępnego zbioru danych.
- Maksimum zaobserwowane: największa wartość z ustalonego zestawu, nie maksymalna możliwa wydolność.
- Rozstęp: różnica między największą i najmniejszą obserwacją.
- Liczebność: liczba obserwacji w zbiorze, którego dotyczy rachunek.
- Efekt uczenia się: możliwy wpływ wcześniejszego doświadczenia zadania na kolejny wynik. Nie można przypisać go indywidualnie bez odpowiedniej oceny.

Najważniejsza umiejętność: wynik liczbowy wraz z regułą jego wyboru i zakresem obserwacji daje więcej informacji niż sam wynik. Różnica między dwiema liczbami nie musi oznaczać zmiany stanu zdrowia ani skutku interwencji.

### 🌍 Źródła i materiały multimedialne

- [ERS/ATS, Technical standard: field walking tests, 2014](https://publications.ersnet.org/content/erj/44/6/1428.full) — warunki porównywalności, powtórzenia i efekt uczenia się w odpowiednim kontekście klinicznym.
- [ERS/ATS, przegląd systematyczny właściwości pomiarowych, 2014](https://publications.ersnet.org/content/erj/44/6/1447) — znaczenie powtarzalności i rozróżnianie domen.
- [ATS, Pulmonary Rehabilitation for Adults with Chronic Respiratory Disease, 2023](https://pubmed.ncbi.nlm.nih.gov/37581410/) — kontekst różnych obszarów oceny.
- [Pacjent.gov.pl — pogotowie](https://pacjent.gov.pl/pogotowie-i-numer-alarmowy) — polska publiczna informacja o numerach alarmowych.
- Wielka Brytania: [Pulmonary Hypertension Association UK — Walk tests](https://www.phauk.org/about-ph/tests-for-ph/walk-tests/), anglojęzyczny materiał informacyjny dla pacjentów z filmem; data publikacji nieustalona. Służy wyłącznie poznaniu języka opisu celu badania.
- USA: [U.S. Department of Veterans Affairs — Exercising with Chronic Lung Disease](https://veteranshealthlibrary.va.gov/Resources/VideoLibrary/3%2C88819), anglojęzyczny materiał edukacyjny w bibliotece filmów, data nieustalona; zwróć uwagę na rolę właściwego zespołu, nie odtwarzaj przedstawianych ćwiczeń.

Adresy i dostępne opisy sprawdzono 25.12.2026. Nie zweryfikowano odpowiednich materiałów społecznościowych o konkretnym modelu w językach polskim, czeskim, słowackim, rosyjskim czy chińskim; nie podajemy niepotwierdzonych odsyłaczy. Nie pobierano i nie kopiowano filmów. Materiał wymaga niezależnej recenzji klinicznej oraz dydaktycznej.

## 4. Źródła i materiały

Nie dodano nagrania. Schemat z wariantem tekstowym, tabela i karta CSV pozwalają przeprowadzić ćwiczenie bez odtwarzacza.

1. Holland AE, Spruit MA, Troosters T, et al. [An official European Respiratory Society/American Thoracic Society technical standard: field walking tests in chronic respiratory disease](https://doi.org/10.1183/09031936.00150314). Eur Respir J. 2014;44(6):1428–1446. Standaryzacja i interpretacja, EN, odczyt 5 gru 2026. Przywołano warunki porównywania i efekt uczenia, nie zalecenia dotyczące rozpoczęcia lub przerwania próby.
2. Rochester CL, Alison JA, Carlin B, et al. [Pulmonary Rehabilitation for Adults with Chronic Respiratory Disease: An Official American Thoracic Society Clinical Practice Guideline](https://pubmed.ncbi.nlm.nih.gov/37581410/). Am J Respir Crit Care Med. 2023;208(4):e7–e26. doi:10.1164/rccm.202306-1066ST. Wytyczne ATS, EN; odczyt 5 gru 2026. Przywołano odrębne domeny wyników, nie kwalifikację do programu.

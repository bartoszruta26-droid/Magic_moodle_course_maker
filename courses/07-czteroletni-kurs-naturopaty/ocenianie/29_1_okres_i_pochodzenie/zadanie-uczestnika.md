# 29.1 — zadanie oceniane: dwie osie czasu i pochodzenie zestawienia 🗂️

**Kurs:** Czteroletni kurs naturopaty, semestr III, [lekcja 29.1. Diagnostyka endokrynologiczna](../../29_1_diagnostyka_endokrynologiczna.md). Zadanie ćwiczy rozumienie różnicy pomiędzy zapisem punktowym, podsumowaniem pewnego okresu i właściwościami sposobu przedstawienia informacji. Nie wykorzystuje realnych danych, wartości biologicznych ani procedur medycznych. Wszystkie liczby są umownymi punktami katalogowymi, a postacie i zdarzenia są wymyślone. Jest to zadanie z analizy dokumentów i arytmetyki, nie z rozpoznawania zaburzeń zdrowotnych. Nie wolno stosować jego modelu do wyników osób rzeczywistych.

**Czas pracy:** 110 minut. **Materiały:** niniejsze karty tekstowe, papier, kalkulator lub arkusz do rachunków bez danych osobowych. **Ocenianie:** sześć stacji po 2 pkt, maksymalnie 12 pkt, odrębny klucz prowadzącego. Dwanaście dodatkowych pytań GIFT służy powtórzeniu umiejętności; ich wyniki nie są oceną kliniczną. Nie trzeba korzystać z nagrania ani z narzędzia informatycznego, by wykonać zadanie. Możliwa jest odpowiedź pisemna lub tekstowa w uzgodnionym dostępnym formacie.

## 1. Cel i podstawy

Uczestnik rozróżnia czas zdarzenia, czas przygotowania zestawienia i czas jego udostępnienia. Ustala zakres obserwacji, rozpoznaje, co uśredniono i z jakimi wagami, a także zauważa, że właściwości nośnika mogą wpływać na to, jakie informacje zostaną odczytane. Potrafi wyjaśnić rozbieżność bez powoływania się na przyczynę, której nie potwierdzono.

W odniesieniu do teorii endokrynologicznej główna lekcja uczy, że różne wielkości laboratoryjne mogą dotyczyć różnych aspektów i okresów. NIDDK w materiale o HbA1c odróżnia informację obejmującą okres od zapisu aktualnego stanu, a NGSP opisuje ograniczenia interpretacji tego parametru zależne również od właściwości materiału i metod. Zapoznanie się z tymi źródłami służy rozumieniu pojęć, nie dobieraniu badań, nie uzyskiwaniu wyników biologicznych ani ich interpretacji dla konkretnej osoby. Nie podajemy wartości referencyjnych, procedur, granic decyzyjnych lub wskazań do leczenia. W modelu papierowym liczby i relacje są zdefiniowane umownie. Nie przedstawiają mechanizmu organizmu.

W codziennej pracy z raportami można spotkać dwie liczby mające identyczną etykietę „wynik”, chociaż powstały na podstawie różnych zbiorów danych. Jedna może odnosić się do jednego zdarzenia, druga do przebiegu obejmującego wiele zdarzeń. Jeszcze inna może być poprawioną wersją poprzedniego zapisu, a nie odrębnym zdarzeniem. Pierwszym krokiem nie jest obliczenie różnicy; jest ustalenie, czego każda liczba dotyczy. Prawidłowe odejmowanie nie zapewnia poprawności wniosku, jeżeli jednostki lub zakresy nie są wspólne.

Poniższy diagram ma służyć uporządkowaniu pracy. Nie jest algorytmem oceny zdrowia.

~~~mermaid
flowchart TD
    A["Dokument i liczba"] --> B["Jakie zdarzenie lub okres opisano?"]
    B --> C["Jaki zbiór, metoda i wersja?"]
    C --> D{"Czy porównanie jest określone?"}
    D -->|Tak| E["Opis i rachunek w modelu"]
    D -->|Nie| F["Zachowaj ograniczenie"]
    E --> G["Oddziel wynik od interpretacji"]
    F --> G
~~~

*Rysunek 1. Autorski schemat kontroli zakresu raportu.* Alternatywa tekstowa: najpierw ustala się, jakie zdarzenie lub okres opisuje liczba, następnie zbiór, metodę i wersję. Jeżeli porównanie jest określone, wykonuje się rachunek na danych modelowych. Jeśli nie, odnotowuje się ograniczenie. W obu przypadkach wynik pozostaje oddzielony od interpretacji.

## 2. Rozwiązany przykład przygotowawczy — katalog sali A

Fikcyjna pracownia przygotowuje ilustracje do wystawy. W poniedziałek zapisano w katalogu cztery wartości znaczników X: 2, 4, 8, 10. Ich średnia wynosi 6. W ostatniej chwili tego samego dnia zapis punktowy wynosił 10. Raport przygotowano we wtorek, a odbiorcy przekazano go w środę. W czwartek autor poprawił literówkę w nazwie sali, nie zmieniając danych. Katalog posługuje się punktami, bez odniesienia do organizmu.

Krok 1: średnia dotyczy wszystkich czterech znaczników, wartość 10 tylko ostatniego. Różnica pomiędzy nimi wynosi 4 punkty, ale nie jest różnicą między stanem wcześniejszym a późniejszym. Nie można uznać, że stan „wzrósł z 6 do 10”, gdyż 6 jest podsumowaniem, które już zawiera ostatnią obserwację. Krok 2: data przygotowania raportu nie jest datą ostatniego zdarzenia. Krok 3: czwartkowa korekta nie wprowadza nowego zdarzenia, ponieważ dotyczyła opisu sali. Krok 4: notatka brzmi „Poniedziałkowe cztery znaczniki X: średnia 6, ostatni 10; raport sporządzono we wtorek, udostępniono w środę; czwartkowa zmiana dotyczy opisowej etykiety”. Zauważ, że nie użyto tu określenia „poprawa” ani „pogorszenie”.

## 3. Stacja A — cztery różne zegary ⏱️

Archiwum ma zestaw raportów o fikcyjnej wystawie:

| Dokument | Czego dotyczy | Data zdarzenia lub okres | Sporządzono | Udostępniono |
|---|---|---|---|---|
| A1 | znacznik punktowy X = 18 | 5 kwietnia | 5 kwietnia | 6 kwietnia |
| A2 | średnia X = 12 | 1–5 kwietnia | 6 kwietnia | 6 kwietnia |
| A3 | kopia A2, bez zmian danych | 1–5 kwietnia | 7 kwietnia | 8 kwietnia |
| A4 | znacznik punktowy X = 9 | 7 kwietnia | 8 kwietnia | 9 kwietnia |

Twoim zadaniem jest utworzenie osi dotyczącej zakresu danych oraz drugiej osi dotyczącej udostępnienia dokumentów. Wskaż, która liczba opisuje najpóźniejsze zdarzenie punktowe, a która obejmuje przedział. Podaj, dlaczego A3 nie stanowi trzeciej niezależnej obserwacji punktowej. Sporządź jedno porównanie liczbowe dosłownie zgodne z zakresem A1 i A4 przy założeniu ich porównywalności oraz drugi komentarz, tłumaczący, czemu nie należy porównywać A1 z A2 jako dwóch kolejnych punktów.

Uważaj na notatkę redaktora „wartość po ósmej dacie = 12”. Odbiorca może mylnie przypisać liczbę dacie udostępnienia. Przepisz zdanie tak, aby określało okres 1–5 kwietnia, datę kopii i rodzaj wartości. Wszystkie dni są datami umownymi archiwum.

## 4. Stacja B — jeden wynik zbiorczy, różny rozkład

Mamy dwie teczki, w każdej cztery znaczniki X. Wagi są równe. Celem jest odróżnienie średniej od kolejności oraz skrajnych wartości, a nie modelowanie żadnych wielkości biologicznych.

| Teczka | Pierwszy | Drugi | Trzeci | Czwarty |
|---|---:|---:|---:|---:|
| B1 | 2 | 4 | 12 | 14 |
| B2 | 14 | 12 | 4 | 2 |
| B3 | 8 | 8 | 8 | 8 |

Oblicz średnią każdej teczki i różnicę między ostatnim a pierwszym znacznikiem. Wskaż, które teczki mają równy wynik zbiorczy, a które różny rozkład i kolejność. Zapisz krótki wniosek wyjaśniający, dlaczego sama średnia nie pozwala określić przebiegu. Następnie wymień, jakie informacje dodatkowe należałoby zachować, gdy w raporcie pozostawiono tylko średnią. Nie nadawaj punktom znaczenia medycznego.

## 5. Stacja C — podsumowanie przedziałów o różnej długości

W fikcyjnym archiwum opisano dwa obszary ekspozycji. W każdym czas podzielono na dwa przedziały. Liczba obok okresu oznacza stałe, wyłącznie modelowe natężenie koloru na karcie w całym przedziale. Nie jest pomiarem fizycznym ani żadnym wskaźnikiem biologicznym.

| Ekspozycja | Przedział pierwszy | Czas 1 [jednostki umowne] | Przedział drugi | Czas 2 |
|---|---:|---:|---:|---:|
| C1 | 4 | 1 | 10 | 3 |
| C2 | 4 | 3 | 10 | 1 |

Oblicz dla obu ekspozycji średnią prostą liczb 4 i 10 oraz średnią ważoną długością przedziału. Wskaż, jaka informacja ginie, gdy redaktor zapisuje wyłącznie średnią prostą. Napisz, dlaczego średnia ważona jest dopuszczalna w tym ćwiczeniu, w którym długości są znane, a natężenie w obrębie każdego przedziału jawnie zdefiniowano jako stałe. Nie stosuj tych rachunków do innych typów materiałów bez ustalenia ich definicji.

Istnieje dodatkowa karta C3, na której zapisano jedynie 4, 10 oraz łączny czas 4, ale nie zapisano długości dwóch części. Czy można obliczyć dokładną średnią ważoną? Podaj, czego brakuje. Wskaż dwie różne hipotetyczne wersje rozkładu czasu zgodne z łącznym czasem, oznaczając je wyraźnie jako przykłady, nie uzyskane dane.

## 6. Stacja D — nośnik i odczyt to odrębne właściwości

Zestaw ilustracji opisano dwoma kartami. Znaki X i Y są wymyślone. Nie są nazwami markerów laboratoryjnych. W tym modelu papierowa nakładka N powoduje dodanie dwóch punktów do każdego wyświetlanego znacznika X; nakładka M pozostawia zapis bez takiego przesunięcia. To celowo zdefiniowana reguła zagadki. Nie odpowiada żadnemu rzeczywistemu procesowi analitycznemu ani biologicznemu.

| Dokument | Odczyt X na karcie | Nakładka | Wersja |
|---|---:|---|---|
| D1 | 9 | M | 1 |
| D2 | 11 | N | 1 |
| D3 | 11 | brak informacji | 1 |
| D4 | 9 | M | korekta D1 |

Oblicz modelową wartość przed nałożeniem N dla D2 i porównaj ją z D1. Wyjaśnij, dlaczego w tej zagadce różnica wyświetlanych liczb nie musi oznaczać różnicy wartości wyjściowych. Dla D3 nie ma informacji o nakładce: zaproponuj dwie możliwości wyłącznie przy założeniu, że mogła to być M lub N. Nie twierdź, że którakolwiek jest potwierdzona. D4 odnosi się do D1, dlatego wskaż, ile niezależnych dokumentowanych zdarzeń opisują D1 i D4 razem.

Prowadzący dopowie: w rzeczywistych źródłach naukowych istnieją różne zagadnienia oznaczania oraz interpretacji informacji, ale niniejszy prosty model dodawania dwóch punktów nie odtwarza żadnego z nich. Nie wolno z niego tworzyć wzorów korekty realnych wyników. Zadanie sprawdza jedynie logiczne odróżnienie wartości od sposobu jej przedstawienia.

## 7. Stacja E — nieznany wpis i zakres wniosku

Redaktor podał w zleceniu, że cztery znaczniki należą do zbioru wartości 0–10 punktów, włącznie. Jest to umowny zbiór do zagadki, nie norma, próg ani jednostka zdrowotna. W karcie E1 zapisano trzy znaczniki: 2, 6, 8. Czwarty pozostał pusty.

Oblicz średnią jedynie znanych trzech znaczników, a następnie najmniejszą i największą możliwą średnią czterech, korzystając z jawnych reguł papierowego zadania. Wskaż, dlaczego pierwsza średnia odpowiada na pytanie o dostępne trzy wartości, a dwie ostatnie wartości opisują wyłącznie skrajne możliwości dla pełnego zestawu. Nie mów, że nieznany znacznik jest na pewno zerem. Nie nazywaj granic przedziałem ufności, ponieważ nie wprowadzono modelu probabilistycznego.

W E2 pozostały tylko trzy znane liczby, a nie podano żadnego zakresu możliwej czwartej. Wskaż, czego nie można obliczyć. Napisz krótkie porównanie E1 i E2, wyjaśniające różnicę w zakresie informacji, a nie w wartości obiektu.

## 8. Stacja F — komunikacja ograniczeń

Otrzymujesz zdanie: „Ostatnia liczba jest wyższa od średniej, więc mamy dowód zmiany. Dodatkowo drugi dokument opisuje to samo; można już mieć pewność co do przyczyny”. Twoim zadaniem jest przeredagowanie go na neutralną notatkę. Przyjmij informacje z B1, a jako drugi dokument wykorzystaj kopię A3 tylko w odniesieniu do zakresu pojęcia kopii — dokumenty dotyczą różnych ekspozycji, więc nie wolno połączyć ich jako danych jednego obiektu.

W notatce zachowaj: nazwę obiektu, rodzaj wartości, okres lub kolejność, zakres dostępnej informacji, brak danych o przyczynie i status kopii. Napisz także dwa pytania do autora dokumentacji, które pomogłyby doprecyzować porównanie w przypadku braku wiedzy o zakresie albo wersji. Jedno pytanie powinno dotyczyć tego, czy zestawienie obejmuje ostatni punkt, a drugie tego, czy drugi raport jest odrębnym zdarzeniem, kopią czy korektą.

Na koniec wyjaśnij partnerowi swoimi słowami różnicę pomiędzy średnią równych przedziałów a średnią ważoną nierówną długością. Partner ma ustalić, czy usłyszał warunek porównywalności oraz jawne założenia modelu. Po uwadze przeredaguj zdanie. Nie oceniamy rzeczywistych kompetencji zdrowotnych partnera ani nie rejestrujemy jego danych.

## 9. Co oddać i gdzie szukać wyjaśnień

Oddaj sześć zatytułowanych części A–F. Zachowuj wyniki, krótkie uzasadnienia, obliczenia oraz brakujące informacje. Możesz dołączyć prosty własny schemat osi czasu. Nie korzystaj z autentycznych formularzy medycznych ani nie wprowadzaj rzeczywistych wyników. Kryterium zaliczenia dotyczy rachunku, zakresu i rzetelnej komunikacji, nie pamięci klinicznych progów.

Źródła do pojęć: [NGSP — Factors that Interfere with HbA1c Test Results](https://ngsp.org/factors.asp), USA/międzynarodowe, EN; [NIDDK — The A1C Test & Diabetes](https://www.niddk.nih.gov/health-information/diagnostic-tests/a1c-test), USA, EN; [NIDDK — Interpreting A1C: Principles of the A1C Assay](https://www.niddk.nih.gov/health-information/professionals/diabetes-discoveries-practice/interpreting-a1c-principles-of-a1c-assay?dkrd=www2.niddk.nih.gov), David B. Sacks, 5.02.2020, EN. Zapoznanie się z opisami ma pomóc odróżnić okres odniesienia i właściwości materiału, nie podejmować czynności medycznych.

| Zasób multimedialny | Autor, język, data | Zastosowanie |
|---|---|---|
| [Interpreting A1C: Principles of the A1C Assay](https://www.youtube.com/watch?v=Tvk-CNRz_t0) | NIDDK, David B. Sacks, USA, EN, 2020 | Teoria pochodzenia i zakresu informacji; wyłącznie po omówieniu przez prowadzącego, nie zadanie kliniczne. |
| [Weighted Mean/Average](https://www.khanacademy.org/math/up-math-class-9-2026/xc7c92af49bcb06bf%3Ahow-quantities-combine-understanding-data/xc7c92af49bcb06bf%3Acombining-things/v/weighted-mean-average) | Khan Academy, kurs NCERT, Indie, EN, oznaczenie kursu 2026 | Zasada ważenia liczb, poza kontekstem medycznym. |
| [Statistics: The average](https://www.youtube.com/watch?v=uhxtUt_-GyM) | Khan Academy / Sal Khan, USA, EN, ok. 2009 | Średnia jako podsumowanie, odróżnienie od kolejności wartości. |

Adresy i publiczne opisy sprawdzono 26.12.2026. Nagrania nie zostały obejrzane w całości; brak potwierdzonej licencji na kopiowanie, osadzanie lub tłumaczenie. Używamy tylko odnośników. Nie znaleziono w tym przebiegu zweryfikowanych polskich, czeskich, słowackich, rosyjskojęzycznych, chińskich ani japońskich nagrań dokładnie odpowiadających bezpiecznemu zakresowi zadania. Nie uzupełniamy tej listy przypadkowymi materiałami. Własny diagram jest autorski. Wymagana niezależna recenzja przed użyciem w kursie.

# 📝 4.8. Zadanie oceniane: wynik graniczny, niedostępny i próba przerwana

**Powiązanie:** lekcja [4.8. Testy prowokacyjne oskrzeli](../../4_8_testy_prowokacyjne_oskrzeli.md). Zadanie sprawdza poprawność odczytu raportu, nie wykonywanie testów. Czas przewidywany: 55–70 minut. Materiały: niniejsze karty, kartka, ołówek, opcjonalnie kalkulator. Wszystkie osoby, liczby i raporty w ćwiczeniach są fikcyjne. Wartości modelu oznaczają wyłącznie żetony; nie są dawkami, stężeniami ani progami klinicznymi. Nie przeprowadzamy żadnej próby prowokacyjnej, wysiłkowej ani manipulacji leczeniem na uczestnikach. 

## 🎯 Oczekiwane efekty

Po wykonaniu zadania potrafisz odczytać ograniczenie wyniku zapisane słowami „większy niż” bez traktowania go jako dokładnej liczby, rozróżnić brak punktu końcowego w ukończonej obserwacji od przerwania badania, zachować jednostkę pomiaru i pochodzenie interpretacji oraz sformułować krótką informację dla specjalisty. Umiesz również wyjaśnić, dlaczego identyczna liczba zapisana na dwóch raportach nie wystarcza do porównania, jeśli oba raporty opisują odmienne wielkości. Wynik edukacyjny stanowi umiejętność zarządzania informacją, nie kwalifikację do diagnozowania ani przeprowadzania procedur.

## 📚 Podstawa teoretyczna

W niektórych badaniach pracownia poszukuje odpowiedzi mierzalnej według ustalonego protokołu. Jeżeli odpowiedź występuje w obserwowanym zakresie, raport może zawierać oszacowanie wielkości odpowiadającej punktowi końcowemu. Jeśli odpowiedź nie wystąpiła w całym przewidzianym zakresie, raport może zamiast oszacowania zawierać ograniczenie. W standardzie ERS dotyczącym metacholiny taki zapis nie uprawnia do ekstrapolacji poza ostatnią podaną dawkę [1]. Oznacza to, że dokument stanowi źródło konkretnej informacji o granicy, choć nie dostarcza liczby dokładnej. Za znaczenie kliniczne i prawidłowość metody odpowiada odpowiednio wykwalifikowany zespół.

Istnieje zasadnicza różnica między „wynik większy niż granica, obserwacja ukończona i zaakceptowana” a „obserwacja przerwana, nie uzyskano interpretowalnego wyniku”. W drugim przypadku nie mamy podstaw do przeniesienia reguły dotyczącej pełnej obserwacji. Nie można domniemywać, że warunki zostały spełnione, ani samodzielnie proponować dalszej ekspozycji. Również pustego pola nie wolno traktować jako wartości zero. Zero ma określone znaczenie arytmetyczne, brak oznacza niedostępność informacji. 

W raporcie klinicznym PD20 i PC20 odnoszą się do różnie zdefiniowanych wielkości punktu końcowego. Pierwszy zapis dotyczy dostarczonej dawki, drugi stężenia; sama liczba nie pozwala obliczyć drugiej wielkości ani przenieść interpretacji między metodami. Standard ERS [1] i strategia GINA [2] są źródłami służącymi do zrozumienia zależności między oceną reaktywności a procesem diagnostycznym. Dodatnia odpowiedź nie jest sama w sobie rozpoznaniem astmy, a interpretacja wyniku zależy od kontekstu klinicznego i jakości danych. W tym zadaniu nie stosujemy kryteriów diagnostycznych do kart, nie wyznaczamy dawki ani nie proponujemy postępowania terapeutycznego.

## 🧩 Przykład rozwiązany krok po kroku

Wyobraź sobie papierową grę polegającą na odczytywaniu gotowych kart z numerami. Na karcie M zapisano: „punkt R większy niż 12 żetonów, zakres ukończony, dane zaakceptowane”. Na karcie N: „obserwacja przerwana; brak punktu R, końcowa karta 12 żetonów”. Na karcie O: „punkt R równy 15 żetonów, wynik zaakceptowany”. Nie odtwarzaj gry na osobach i nie przypisuj żetonom znaczenia medycznego.

1. Wypisz status każdej obserwacji. M i O są zaakceptowane według fikcyjnego autora raportu; N jest przerwana.
2. Ustal rodzaj danych. M zawiera dolne ograniczenie punktu R, O liczbę dokładną w ramach modelu, N brak oszacowania.
3. Porównaj M z O. Punkt M może wynosić 13, 15 albo 19 żetonów, więc jego uporządkowanie względem O nie jest jednoznaczne. Nie można zastąpić zapisu większy niż 12 przez 12.
4. Porównaj N z kartą M. Identyczny numer ostatniej karty nie jest wystarczający do stwierdzenia, że oba raporty zawierają to samo. Ograniczenie M jest treścią raportu, a nie automatycznym wynikiem przeczytania numeru ostatniej karty.
5. Przygotuj zdanie: „M: zaakceptowana obserwacja, R większy niż 12 żetonów; N: przerwana obserwacja, R niedostępny; O: R 15 żetonów. Wzajemne uporządkowanie M i O nie zostało określone”.

W praktyce dokumentacyjnej zawsze zachowujemy znak ograniczenia. Skrócenie zapisu do liczby mogłoby stworzyć pozorną precyzję, która w dalszej części dokumentu wyglądałaby jak rzeczywisty wynik.

```mermaid
flowchart TD
 A["Odczytaj status i wielkość"] --> B{"Co rzeczywiście zapisano?"}
 B -->|"Liczbę"| C["Zachowaj wartość i jednostkę"]
 B -->|"Ograniczenie"| D["Zachowaj kierunek nierówności i jednostkę"]
 B -->|"Brak lub przerwanie"| E["Zachowaj status bez imputacji"]
 C --> F["Porównuj wyłącznie zgodne wielkości"]
 D --> F
 E --> G["Zgłoś brak informacji właściwemu odbiorcy"]
 F --> G
```

**Opis alternatywny:** sprawdź status, następnie typ zapisu i jednostkę. Każdy typ wymaga innego przedstawienia. Porównuj wyłącznie wielkości zgodne, a braki przekaż jawnie.

## ✍️ Zadanie samodzielne A. Papierowe karty

| Karta | Wielkość modelowa | Treść raportu | Status |
|---|---|---|---|
| A | R w żetonach | większy niż 18 | ukończona, zaakceptowana |
| B | R w żetonach | 22 | ukończona, zaakceptowana |
| C | R w żetonach | większy niż 26 | ukończona, zaakceptowana |
| D | R w żetonach | brak; ostatnia karta 26 | przerwana |
| E | S w żetonach na pudełko | 22 | ukończona, zaakceptowana |
| F | R w żetonach | puste pole | status niepodany |

Przepisz dla każdej karty: nazwę wielkości, jednostkę, typ danych (liczba, ograniczenie, brak) i status. Następnie:

- Zdecyduj, czy na pewno R na karcie A jest mniejszy od R na karcie B. Jeżeli nie, podaj dwie dopuszczalne wartości A prowadzące do przeciwnych uporządkowań.
- Zdecyduj, czy R na karcie C jest większy od R na karcie B. Uzasadnij bez przypisywania C dokładnej liczby.
- Wyjaśnij, dlaczego nie wolno utożsamić C z D, B z E ani F z zerem.
- Napisz, o co poprosisz autora karty F, aby móc ją prawidłowo opisać.

Nie obliczaj średniej z ograniczeń i braków. W zadaniu nie ma uzasadnienia dla przypisywania im liczb zastępczych.

## 📋 Zadanie B. Fikcyjne kopie skróconych raportów

Poniższe karty są wyłącznie opisami otrzymanych dokumentów; nie zawierają wartości substancji ani parametrów wykonania.

| Dokument | Zapis pracowni | Ograniczenia |
|---|---|---|
| P | „PD20: większy niż raportowana granica” | jednostka i granica pozostają na nieprzesłanym załączniku; status pełnej obserwacji potwierdzony |
| Q | „PC20: wynik liczbowy” | pełna kopia wartości oczekiwana; status zaakceptowany przez pracownię |
| R | „Badanie przerwane, wynik niedostępny” | brak szczegółowego opisu |
| S | „Wynik dodatni” | brak nazwy metody i innych danych klinicznych |
| T | „Próba pośrednia: ujemna” | brak informacji o przygotowaniu i jakości |
 
Ułóż tabelę pięciu krótkich, odrębnych komunikatów. W każdym zapisz co rzeczywiście otrzymano, czego nie wiadomo, pytanie do odpowiedzialnej pracowni i czego nie wnioskujesz. Nie dopisuj rozpoznania. Rozważ, czy jedna tabela podsumowująca byłaby właściwa, gdyby jej kolumna „wynik” dopuszczała wyłącznie liczby. Zaproponuj strukturę, która zachowa odmienny charakter danych (status, operator nierówności, wartość opcjonalna, jednostka, źródło).

## 🗣️ Zadanie C. Komunikacja i bezpieczeństwo

W scence prowadzonej na kartce wymyślony odbiorca mówi: „Przecież oba raporty mają tę samą granicę, więc wpisz je jako ujemne. A jeśli ktoś ma wątpliwości, niech odtworzy próbę we własnym zakresie”. Napisz profesjonalną odpowiedź w 4–6 zdaniach, która wyjaśni pomyłkę i granice kompetencji. Zakończ wskazaniem, że rzeczywiste nowe objawy zagrożenia życia wymagają natychmiastowej pomocy, a dokumentacja może poczekać. W Polsce w bezpośrednim zagrożeniu życia należy korzystać z numeru alarmowego 112 lub 999 [4].

## 📚 Materiały źródłowe i edukacyjne

1. Coates i wsp., ERS technical standard on bronchial challenge testing, *European Respiratory Journal*, 2017, [DOI](https://doi.org/10.1183/13993003.01526-2016). Oficjalny standard dla specjalistów, punkt końcowy i ograniczenia.
2. Global Initiative for Asthma, [GINA 2026 Strategy Report](https://www.ginasthma.org/wp-content/uploads/2026/05/GINA-2026-Strategy-Report-WMS.pdf). Kontekst diagnostyczny, nie instrukcja dla uczestnika.
3. MoodleDocs, [GIFT 5.2](https://docs.moodle.org/502/en/GIFT). Dokumentacja formatu banku pytań.
4. [Numery alarmowe, gov.pl](https://www.gov.pl/web/numer-alarmowy-112/inne-numery-alarmowe). Krajowe informacje o pomocy alarmowej.
5. St. Elizabeth Healthcare, USA, angielski, 7.04.2024, [film informacyjny o badaniu](https://www.youtube.com/watch?v=biWGMfPSpy4). Przeczytaj opis filmu jako przykład wyjaśnienia nadzoru przez personel. Nie odtwarzaj pokazanych czynności i nie traktuj materiału jako standardu klinicznego.
6. Vancouver Coastal Health, Kanada, angielski, 17.04.2024, [Materiał edukacyjny pracowni](https://www.youtube.com/watch?v=rvcmgbPvEfg). Analiza metadanych instytucjonalnego materiału: kto publikuje, dla kogo i w jakiej roli. Nie wykonuj demonstracji.

Źródła i metadane wideo sprawdzono 25 grudnia 2026 r.; nie oceniano pełnej ścieżki filmowej. Nie znaleziono w tym przebiegu porównywalnego zweryfikowanego materiału regionalnego w językach polskim, rosyjskim, czeskim, słowackim i chińskim, dlatego nie wpisano fikcyjnych odnośników. Odpowiedzi przekazujesz jako osobny plik tekstowy. Rubryka i klucz pozostają u prowadzącego; test GIFT jest odrębnym materiałem, nie zastępuje zadania opisowego.

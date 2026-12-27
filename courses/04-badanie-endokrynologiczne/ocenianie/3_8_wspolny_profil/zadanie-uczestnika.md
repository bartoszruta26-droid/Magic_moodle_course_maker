# 3.8. Profil wspólny, liczność klasy i granice poufności — zadanie oceniane

**Kurs:** badanie endokrynologiczne, M3, cel edukacyjny związany z poufnością opisu w 3.8. Pakiet niezależny od pliku lekcji. Wszystkie dane stanowią wymyślone karty papierowych opraw w katalogu wystawy. Nie dotyczą ludzi, zdrowia, cech biologicznych, dokumentacji rzeczywistej ani jakiegokolwiek badania. Nie pozyskuj żadnych zewnętrznych danych i nie próbuj nikogo identyfikować. Przedmiotem oceny jest umiejętność rozróżnienia profilu, zakresu i granic matematycznej własności tabeli.

## 🎯 Cele

Uczestnik odróżnia własny kod identyfikatora papierowej karty od opisowych cech, których kombinacje tworzą klasy wspólnego profilu, określa liczność klas w zadanym widoku, rozpoznaje skutki ograniczenia szczegółowości, zachowuje odrębność brakujących danych i wierszy. Uczestnik wyjaśnia, dlaczego własność matematyczna nie jest gwarancją poufności prawdziwych danych, uprawnieniem do ich przekazania ani potwierdzeniem skuteczności anonimizacji.

## Teoria: wspólny profil i poziom szczegółowości

Kiedy usuwamy numer konkretnej karty z wydruku, w tabeli mogą pozostać opisowe pola, których wartości nie wyróżniają samej karty pojedynczo, ale ich wspólne wystąpienie jest charakterystyczne. W tym ćwiczeniu nie poszukujemy żadnej tożsamości. Analizujemy jedynie rozkład klas wyznaczonych przez wybrany zestaw jawnie określonych cech fikcyjnych obiektów. Klasa obejmuje wszystkie wiersze z identycznym profilem względem tych cech. Wiersz może zawierać dodatkowe informacje, których nie bierzemy pod uwagę w danym podziale, ale ich obecność ogranicza interpretację wyniku. Nie oznacza to, że wolno je udostępniać.

W literaturze ochrony danych znany jest formalny model k-anonimowości. Wprowadzona przez Latanyę Sweeney w 2002 roku własność daje ograniczenie liczności klas określonych względem przyjętych quasi-identyfikatorów: każdy odpowiedni profil w modelu należy do klasy o liczności przynajmniej k. NIST zwraca uwagę na ograniczenia tej własności. Do naszego zamkniętego, całkowicie abstrakcyjnego katalogu przenosimy tylko pojęcie liczności klasy wspólnego profilu. Nie przeprowadzamy rzeczywistej anonimizacji i nie określamy żadnego progu bezpieczeństwa. Litera k oznacza tutaj najmniejszą liczność klasy w danym papierowym widoku, nie rekomendowaną wartość ochrony.

W tabeli nie ma ludzi. Każdy ID oznacza inną, nieistniejącą kartę umownej oprawy. Oprawy mają dwa pola opisowe, rodzaj wzoru oraz kształt naklejki. Dla każdej tabeli liczymy klasy tak, aby należące do klasy wiersze miały identyczne wartości wszystkich wskazanych pól. Liczymy wiersze odrębnych kart, nie kopie tego samego wiersza. Jeśli usuniemy jedno pole z zakresu porównania, wcześniej różne klasy mogą zostać połączone. Taka zmiana może zwiększyć najmniejszą liczność, lecz ogranicza możliwość odpowiedzi na pytania o szczegóły. Nie wolno przedstawiać utraconego szczegółu jako uzyskanego wyniku ani nowych klas jako rzeczywistych zbiorów cech biologicznych.

Własność dotycząca wspólnych profili nie potwierdza poufności wszystkich pozostałych pól, nie rozstrzyga o dodatkowej wiedzy, nie jest oceną ryzyka i nie zastępuje odpowiedniej ochrony danych. Klasy i najniższe liczności odnoszą się do konkretnej tabeli, ustalonej projekcji i przyjętych założeń. Nie wyciągamy z nich praktycznych wniosków o realnych osobach lub danych. 

![Cztery kroki: odrębne karty, wspólny profil, ograniczenie pola, granica wniosku](../../materialy/3_8_wspolny_profil.svg)

```mermaid
flowchart TD
 A["📄 Fikcyjna tabela opraw"] --> B["Wskazane pola porównania"]
 B --> C["Klasy identycznych profili"]
 C --> D["Liczności odrębnych kart"]
 D --> E["🔍 Porównanie widoków o różnej szczegółowości"]
 E --> F["Raport zakresu, utraty informacji i ograniczeń"]
```

Alternatywa tekstowa: wybierz dokładnie pola widoku, przypisz karty do wspólnych profili, policz liczności odrębnych kart, porównaj je po zmianie zakresu pól. Następnie zapisz, które informacje zachowano, które utracono i czego wynik nie potwierdza. 

[Mapa H5P](../../h5p/3_8_wspolny_profil.h5p) pokazuje cztery fazy na autorskiej infografice. Animacja nie zastępuje tabeli; można pracować wyłącznie na tekście. Importu ani renderu w Moodle nie sprawdzano.

## Rozwiązany przykład

| ID | Wzór | Naklejka |
|---|---|---|
| A | paski | koło |
| B | paski | koło |
| C | paski | kwadrat |
| D | kropki | koło |
| E | kropki | kwadrat |
| F | kropki | kwadrat |

Po pominięciu numeru karty w zakresie porównania, widok zawierający oba pola opisowe ma cztery klasy: paski/koło dwie karty, paski/kwadrat jedna, kropki/koło jedna, kropki/kwadrat dwie. Najmniejsza liczność wynosi jeden. Jeżeli oglądam tylko wzór, obie klasy mają po trzy karty. Jeżeli oglądam tylko naklejkę, obie klasy także mają po trzy karty. Różne projekcje dają różne wyniki, mimo że wszystkie pochodzą z tej samej fikcyjnej tabeli. Nie ma gwarancji, że własność widoku jednego pola pozostaje zachowana w widoku dwóch pól.

W raporcie piszę: „W tym katalogu sześciu odrębnych opraw minimalna liczność klasy dla widoku wzoru wynosi trzy, natomiast dla widoku wzoru i naklejki jeden. Ograniczony widok nie pozwala ustalić rozkładu wspólnego obu pól”. Nie stwierdzam, że cokolwiek zostało bezpiecznie zanonimizowane, skoro zadanie dotyczy jedynie modelowych opraw. Nie odtwarzam pominiętych wartości.

## Zadania praktyczne 🧩

Każdą stację wykonaj na oddzielnej kartce. Najpierw zapisz zakres pól, następnie klasy i ich liczności, na końcu krótką notatkę o ograniczeniu. Łącznie 12 punktów według odrębnego klucza. Modelowe liczby nie są wymaganiami dotyczącymi poufności. 

### 1. Dwie cechy, jeden wspólny profil

| ID | Wzór | Naklejka |
|---|---|---|
| G | fala | trójkąt |
| H | fala | trójkąt |
| I | fala | koło |
| J | krata | trójkąt |
| K | krata | koło |
| L | krata | koło |
| M | krata | koło |

Podaj klasy według samego wzoru, samej naklejki oraz obu pól jednocześnie. Wskaż najmniejszą i największą liczność każdej z trzech projekcji. Czy brak jednowierszowej klasy w obu pojedynczych projekcjach wystarcza do wykluczenia jednowierszowej klasy w widoku wspólnym? Nie szukaj żadnych indywidualnych identyfikacji, jedynie liczności klas. Sformułuj notatkę zachowującą różnicę między rozkładami oraz wskazującą, czego nie dowiemy się z jednego pola.

### 2. Ograniczona szczegółowość i utrata informacji

| ID | Wzór | Naklejka |
|---|---|---|
| N | pionowe paski | koło |
| O | poziome paski | koło |
| P | pionowe paski | kwadrat |
| Q | poziome paski | kwadrat |
| R | duże kropki | koło |
| S | małe kropki | koło |
| T | duże kropki | kwadrat |
| U | małe kropki | kwadrat |

Ustal liczności klas w widoku dwóch pierwotnych pól. Następnie przyjmij umowny słownik zastępujący oba rodzaje pasków kategorią paski, a oba rodzaje kropek kategorią kropki. Naklejki pozostają niezmienione. Podaj klasy oraz najmniejszą liczność dla nowej wersji. Jaki szczegół zachowano, a jaki utracono? Czy ograniczona tabela pozwala odtworzyć podział na pionowe i poziome paski bez innego źródła? Podaj alternatywną fikcyjną tabelę szczegółową o tych samych licznościach klas po uogólnieniu, ale innym rozkładzie podtypów. Nie uzupełniaj rzeczywistych danych; jest to jedynie kontrprzykład matematyczny.

### 3. Kopia wiersza nie zwiększa liczby kart

Katalog V1 zawiera pięć odrębnych opraw: V (krata, gwiazda), W (krata, gwiazda), X (fala, koło), Y (fala, koło), Z (fala, kwadrat). Wydruk V2 zawiera łącznie trzy wystąpienia wiersza Z z tym samym identyfikatorem i wartościami, bez powstania dodatkowych kart. Wydruk V3 pomija widoczne identyfikatory, ale ma udokumentowaną tę samą historię kopii. 

Policz klasy i najmniejsze liczności w V1. Oblicz liczności samych drukowanych wierszy V2, a następnie liczności odrębnych kart V2. Czy uzasadnione jest twierdzenie o zwiększeniu liczności klasy odrębnych kart? Jak opisać V3, jeżeli nie widać identyfikatorów, ale znana jest historia kopiowania? Czy inny wydruk bez żadnej informacji o kopiach pozwala na taki sam wniosek o liczbie odrębnych kart? Rozróżnij jednostkę papierowego obiektu i jego reprezentację.

### 4. Nieznana wartość a ograniczony widok

| ID | Wzór | Naklejka |
|---|---|---|
| AA | fala | koło |
| AB | fala | koło |
| AC | fala | ? |
| AD | krata | kwadrat |
| AE | krata | kwadrat |

Znak zapytania oznacza brak wartości, nie odrębną kategorię naklejki. Rozpatrz widok samego wzoru oraz dwie hipotetyczne wersje pełnej tabeli: AC ma koło lub AC ma trójkąt. Podaj liczności klas w każdym przypadku, wskaż najmniejszą liczność. Następnie określ, co można powiedzieć o klasach dwóch pól przy nierozstrzygniętej wartości AC. Uzasadnij dlaczego nie wolno zamienić znaku zapytania na koło tylko po to, aby zwiększyć liczność. Nie proponuj sposobu uzyskania brakującej informacji.

### 5. Równa minimalna liczność, inne zachowane informacje

Papierowa tabela ma dwa typy wzoru A i B, dwie naklejki C i D. Każdy z czterech profili A/C, A/D, B/C, B/D obejmuje dwie odrębne karty. Wydruk E zachowuje wyłącznie wzór, wydruk F wyłącznie naklejkę. Oba zawierają wszystkie osiem kart. 

Policz klasy i najmniejszą liczność w obu wydrukach. Zastanów się, która projekcja pozostawia odpowiedź na pytanie o liczby kart według wzoru, a która według naklejki. Czy obie są identyczne informacyjnie tylko dlatego, że mają tę samą najmniejszą liczność? Wymyśl drugą pełną tabelę, której rozkład pojedynczego wzoru oraz rozkład pojedynczych naklejek jest taki sam jak w pierwszej, lecz rozkład wspólny inny. Nie łącz rzeczywistych publikacji ani danych, pracujesz na własnych arbitralnych liczbach.

### 6. Granica modelu

W ostatnim katalogu istnieją cztery klasy opisowe (paski/koło, paski/kwadrat, kropki/koło, kropki/kwadrat). Każda zawiera trzy odrębne wiersze kart. Dodatkowe pole „numer wydruku” nie należy do wybranego profilu. Każdy z dwunastu numerów wydruku jest inny. Kolejny widok nie zawiera żadnego numeru, ale zawiera jedynie dodatkową umowną cechę koloru okładki, która w każdej klasie jest stała.

Odpowiedz: jaka jest minimalna liczność w pierwotnym dwucechowym profilu? Co zmienia objęcie numeru wydruku definicją profilu? Czy warunek liczności dla dwóch cech daje własność całego wydruku z numerami? Co można stwierdzić o rozkładzie koloru w klasie, jeśli wiadomo, że jest stały? Sformułuj cztery zdania końcowe: zakres, liczności, utrata informacji, ograniczenie gwarancji. Nie podawaj żadnych wskazówek identyfikacji ani oceny bezpieczeństwa danych rzeczywistych.

## Źródła i materiały uzupełniające

* Latanya Sweeney, [k-Anonymity: A Model for Protecting Privacy](https://www.hks.harvard.edu/publications/k-anonymity-model-protecting-privacy), 2002: pojęcie formalne wspólnego profilu.
* [NIST CSRC — k-anonymity](https://csrc.nist.gov/glossary/term/k_anonymity), [NIST SP 800-188](https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.800-188.pdf): ograniczenia modelu i kontekst ochrony danych. Nie stanowią instrukcji dla tego ćwiczenia.
* [McGill University — Reducing Risk: An Introduction to Data Anonymization](https://www.youtube.com/watch?v=IAmxErXPvHU), Kanada, angielski, 6.11.2023, metadane CC BY 4.0, link fakultatywny.
* [FAU — k-anonymity, l-diversity, differential privacy I](https://www.fau.tv/series/introduction-to-data-privacy-w21/12-k-anonymity-l-diversity-differential-privacy-i-w21), Niemcy, angielski tytuł, rok 2021/22 według oznaczenia serii.
* [UPV — Anonymization for Data Usage Without Compromising Privacy](https://www.youtube.com/watch?v=eDzJ4PH2AxM), Hiszpania, angielskojęzyczny tytuł i hiszpańskojęzyczna seria, data 2023 według metadanych; język nagrania niepotwierdzony.

Sprawdzono publiczne metadane, nie pełne odtwarzanie ani prawa do dalszego kopiowania. Nie kopiowano materiałów i nie odtwarzamy przykładów źródłowych o prawdziwych danych. Pełne zadanie jest samodzielne, bez konieczności obejrzenia wideo. Infografika i animacja bez dźwięku są autorskie. Nie importowano pakietu do Moodle.

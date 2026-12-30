# 8.1. Skóra owłosiona — pracownia porównywalności dokumentacji

[Oryginalny rozdział 8.1 (main, wersja d68b55d)](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/blob/d68b55db3c854135d28d583969d1a1b2b7200774/courses/12-badanie-dermatologiczne/modul-08/08-01/rozdzial.md) · [Oryginalna pracownia](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/blob/d68b55db3c854135d28d583969d1a1b2b7200774/courses/12-badanie-dermatologiczne/modul-08/08-01/praktyka.md)

> Uzupełnienie do niezależnego rozdziału i materiałów istniejących w main, których nie nadpisujemy. Materiał do recenzji dermatologicznej; ćwiczenia dotyczą wyłącznie fikcyjnych diagramów i zapisów, nie badania osób. Docelowo 2500–3500 słów w niniejszej pracowni.

## 1. Obszar, obserwacja i wynik

Rozdział 8.1 wyróżnia przedziałki, ujścia mieszków oraz łuszczenie. Uzupełnienie dotyczy jakości informacji, którą później porównuje uprawniony personel. W zapisie warto odróżnić obszar opisany od obszaru nieocenionego. Nieobecność informacji o ujściach mieszków może wynikać z ograniczonej widoczności. Z samego braku zapisu nie wynika ani prawidłowy wygląd, ani obecność choroby. Wniosek o zmianie w czasie wymaga porównywalności danych, a nie tylko obecności dwóch obrazów w rejestrze.

Badanie z Chin [1] zestawiło ilościowe wyniki trichoskopii z oceną histopatologiczną w grupie 23 ochotników bez łysienia. Dla okolicy potylicznej średnia liczba włosów na cm² w pomiarze obrazowym wynosiła 163,07, a w ocenie histopatologicznej 214,97. Są to oszacowania w określonym badaniu, nie normy dla każdej osoby. Autorzy wskazali, że wyników różnych metod nie można w pełni zastępować nawzajem. W kursie nie wykonujemy żadnej z badanych procedur ani nie określamy klinicznych granic wyniku.

## 2. Stacja A — metryka modelowych obrazów

| Pole | Modelowy zapis | Co pozostaje nieznane |
|---|---|---|
| Obszar | Schemat A, kwadrat o boku 2 jednostek | Niezapisane pozostałe fragmenty |
| Obraz | Wersja B2, widoczne znaczniki | Kształt elementów zasłoniętych |
| Metoda | Policzone punkty na abstrakcyjnej karcie | Odpowiednik medyczny nie istnieje |
| Status | Kontrola liczby wykonana dwukrotnie | Brak niezależnej oceny obrazu |

```mermaid
flowchart TD
 A[Abstrakcyjna karta] --> B[Zakres i jednostki]
 B --> C[Widoczność i wersja]
 C --> D[Metoda i ograniczenia]
 D --> E[Porównywalne?]
 E -->|Nie| F[Zachowaj oddzielne zapisy]
 E -->|Tak| G[Porównaj wyłącznie wspólną właściwość]
```

Dane dwóch kart: na pierwszej o powierzchni czterech jednostek kwadratowych znajduje się 20 zaznaczonych punktów, na drugiej o powierzchni dwóch jednostek kwadratowych 10. W obu przypadkach liczba punktów na jednostkę powierzchni wynosi pięć, mimo odmiennej liczby całkowitej. Zmiana liczby znaków nie świadczy automatycznie o zmianie gęstości. Są to wyłącznie figury geometryczne, nie próbki skóry.

## 3. Stacja B — sześć kart korekty

| Karta | Modelowy błąd | Rozwiązanie |
|---|---|---|
| SG1 | Niewidoczne ujścia nazwano nieobecnymi. | Zapisz ograniczenie widoczności. |
| SG2 | Dwa obszary mają różną powierzchnię, porównano liczniki. | Sprawdź jednostkę i zakres. |
| SG3 | Dwa odczyty różnymi metodami uznano za zamienne. | Zachowaj metodę i źródło. |
| SG4 | Średnie badania 23 ochotników przyjęto jako granicę rozpoznania. | Nie przenoś grupowego oszacowania na pojedynczą osobę. |
| SG5 | Brak zapisu o łuszczeniu nazwano prawidłowym wynikiem. | Status pozostaje nieustalony. |
| SG6 | Nagłe poważne pogorszenie stanu ma czekać na fotografię. | W sytuacji faktycznego zagrożenia natychmiast wezwać 112/999. |

## 4. Praca własna i informacja zwrotna

Uczestnik otrzymuje trzy abstrakcyjne karty zawierające znaczniki, oznaczenie obszaru i informację o wersji. Na jednej brakuje jednostki, na drugiej źródła, na trzeciej jawnie ograniczono widoczność. Opracuj uzupełnione metryki bez wymyślania brakujących wartości. Następnie zapisz, które porównania są możliwe, a które nie. Prowadzący ocenia poprawność identyfikacji zakresu, jednostek, źródła i ograniczeń w skali 0–2 za każde pole. Nie ocenia się rozpoznania ani wyboru procedury klinicznej.

**[H5P — cztery pola porównywalności](porownywalnosc_skory_glowy.h5p)**: klikalna infografika, cztery wybierane etapy, trzy decyzje z indywidualnymi objaśnieniami i GIF 4 klatki/3,2 s bez zapętlenia. Alternatywa tekstowa: metryka i sześć kart. Pakiet content-only wymaga bibliotek z manifestu; próba importu, renderowania oraz dostępności w Moodle nie została wykonana.

## 5. Stacja C — zakres populacji, obszaru i zdolności detekcji

Badanie przekrojowe Asfiyi i wsp. [2] objęło 120 mężczyzn bez zgłaszanych dolegliwości włosów i skóry głowy, rekrutowanych w indyjskim ośrodku szpitalnym. Średni wiek wynosił 24,6 lat. Porównywano cztery okolice, a autorzy odnotowali różnice między nimi w zakresie części analizowanych właściwości. Wskazali także ograniczenie oprogramowania, które nie wykrywało siwych włosów. Nie oznacza to nieobecności tych włosów ani możliwości ustalenia ich liczby z samego niepełnego wyniku. Badanie nie zapewnia uniwersalnych norm dla wszystkich osób.

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| SG7 | Cztery okolice nazwano czterema osobami. | Rozdziel jednostki. |
| SG8 | Średni wiek 24,6 lat przypisano każdemu uczestnikowi. | Dotyczy grupy. |
| SG9 | Ograniczenie detektora nazwano potwierdzeniem braku obiektu. | Zapisz ograniczenie zdolności wykrycia. |
| SG10 | Wartość z jednego obszaru przeniesiono na każdy obszar. | Zachowaj lokalizację. |
| SG11 | Wąską populację referencyjną uznano za normę dla wszystkich. | Uwzględnij dobór. |
| SG12 | Wynik syntetycznej karty ma przesądzić o rozpoznaniu. | Nie dokonuj diagnozy na podstawie ćwiczenia. |

**Ćwiczenie:** w modelowych 20 kartach 16 ma określoną okolicę, 12 podaje ograniczenie detektora, 10 oba. Oba: 50%; tylko okolica: sześć; tylko ograniczenie: dwie; żadne: dwie. Przygotuj krótkie porównanie dostępnych informacji, bez analizy zdjęć skóry lub włosów osób. H5P pozostaje powiązany.

## Źródła

1. Comparison Between Trichoscopic and Histopathological Evaluations of Hair Parameters. [PMID 35592733](https://pubmed.ncbi.nlm.nih.gov/35592733/), EN, abstrakt odczytano 30.12.2026. Parafraza autorska; przykłady i grafiki fikcyjne. Recenzja kliniczna otwarta.

2. Asfiya A, Pinto M, Shenoy ML i wsp. Trichoscopic Analysis of Healthy Indian Males for Standardization of the Measurable Parameters: An Observational, Cross-sectional Study. Indian Dermatol Online J. 2025;16(1):81–86. [PMID 39850670](https://pubmed.ncbi.nlm.nih.gov/39850670/), DOI 10.4103/idoj.idoj_201_24. EN, abstrakt odczytano 30.12.2026. Parafraza autorska; recenzja kliniczna otwarta.

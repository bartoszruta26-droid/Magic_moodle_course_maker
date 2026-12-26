# 12.1 — Zaliczana pracownia: co oznacza puste pole dokumentu?

**Powiązanie:** [12.1 Dokumentacja badania pulmonologicznego](../../12_1_dokumentacja_badania_pulmonologicznego.md), zwłaszcza część 1 o strukturze, część 4 o redagowaniu niepełnego zapisu i część 5 o korekcie i ochronie informacji. Materiał jest osobnym zadaniem ocenianym, nie modyfikuje lekcji. Wszystkie karty odnoszą się do fikcyjnego katalogu dokumentów edukacyjnych przeznaczonego do pracy na papierze. Nie ma danych zdrowotnych, parametrów fizjologicznych, osób rzeczywistych, próby rozpoznania ani decyzji o leczeniu. Żaden formularz nie jest wzorem prawdziwej dokumentacji medycznej.

## 🎯 Efekty uczenia i materiały

Uczestnik odróżnia nieobecność treści od wartości równej zero, brak po stronie źródła od braku w eksporcie, brak czasowy od nieadekwatności pola do zakresu obiektu. Rozumie różnicę między nieustalonym faktem i ustalonym faktem negatywnym. Potrafi zachować informację, że treść istnieje, lecz nie należy do danego widoku lub nie jest dostępna w określonym kontekście. Oddziela dowód istnienia źródła od dowodu tego, co zapisano w źródle. Sporządza tabelę porównawczą bez imputowania wartości i opisuje prawidłowy mianownik kompletności dla jawnie zdefiniowanego zbioru.

Na stole przygotuj sześć kartek, długopis i cztery kartoniki z napisami: wartość, brak, zakres i źródło. Używaj znaków słownych zamiast samych kolorów, by tekst pozostał czytelny dla osoby korzystającej z wydruku monochromatycznego lub czytnika. Nie używaj telefonu do wyszukiwania odpowiedzi w prawdziwych dokumentach. Wszystkie wymagane informacje zostały zawarte w treści. Zadanie wolno oddać jako tabele tekstowe, wykres z podpisami lub odręczne karty. Nie ocenia się wyglądu niestandardowego formularza ani szybkości wypełnienia.

## 📘 Pięć pojęć porządkujących niekompletny zapis

Treść pola może być rzeczywiście znana i zapisana, może istnieć poza dokumentem widocznym odbiorcy albo może nie istnieć. Zero jest wartością wtedy, gdy definicja pola dopuszcza liczbę zero jako wynik. Puste pole nie jest liczbą, lecz miejscem, w którym nie zapisano treści. Pusta rubryka nie mówi samodzielnie, czy źródło znało wartość, odmówiło odpowiedzi, czy pole przypadkiem pominięto, a także czy pytanie w ogóle dotyczyło danych obiektu. Powód braku wymaga odrębnej informacji.

W dokumentacji edukacyjnej używamy rozróżnienia między następującymi stanami: wartość dostępna, oczekiwana lecz nieznana, oczekiwana lecz nieudostępniona w tym widoku, pole nieadekwatne do obiektu, oraz błąd eksportu. To umowne kategorie zadania, inspirowane pojęciem powodu nieobecności treści. Standard HL7 FHIR zawiera odrębną listę przyczyn braku danych, ale nasza tabela nie implementuje FHIR i nie odtwarza jego wszystkich kodów. Kategorie tworzymy tylko na podstawie jawnych danych scenariusza.

Nieadekwatność pola nie może być arbitralnym sposobem poprawiania statystyki. Jeżeli w katalogu książek pole „czas trwania nagrania” z definicji nie dotyczy książki drukowanej, jest to brak wynikający z zakresu modelu. Jeżeli kataloguje się nagranie, a nie znamy czasu trwania, pole jest adekwatne, lecz wartość pozostaje nieznana. Jeśli treść jest niedostępna z powodu ograniczenia dostępu, nie oznacza to upoważnienia do uzyskiwania jej innym kanałem. Uczymy się zapisywać granicę dostępności, nie obchodzić jej.

Pochodzenie informacji, pojęcie opisywane między innymi w modelu W3C PROV, obejmuje związki między obiektem, działaniem tworzącym lub zmieniającym zapis i aktorem. Nasza pracownia wykorzystuje jedynie ogólną ideę: podaj źródło i zakres twierdzenia, zanim rozszerzysz jego znaczenie. Nie jest to opis implementacji systemu informatycznego.

![Cztery pola kontroli dokumentu: zakres, obecność, źródło, granica wniosku](../../materialy/12_1_ocena_brak_i_zakres.svg)

~~~mermaid
flowchart TD
 A["Czy pole dotyczy obiektu?"] -->|Nie| B["Zapisz nieadekwatność według modelu"]
 A -->|Tak| C{"Czy wartość jest widoczna?"}
 C -->|Tak| D["Odczytaj wartość, także zero, o ile zdefiniowane"]
 C -->|Nie| E{"Czy znamy przyczynę braku?"}
 E -->|Tak| F["Zapisz przyczynę i jej źródło"]
 E -->|Nie| G["Zapisz nieustaloną przyczynę"]
~~~

Alternatywa: najpierw ustal adekwatność pola do obiektu. Dla pola adekwatnego sprawdź obecność wartości. Jeżeli wartość jest nieobecna, ustal czy źródło dokumentuje powód braku. Bez dowodu nie wybieraj powodu przez domysł.

## 🗂️ Stacja 1. Katalog publikacji szkoleniowych

Biblioteka fikcyjna prowadzi kartoteki obiektów. Pole „liczba ilustracji” dotyczy każdej książki w modelu. Pole „czas nagrania” dotyczy tylko nagrań. Każdy wiersz ma własny identyfikator. Dane są zamknięte: nic ponadto nie jest znane.

| Karta | Typ obiektu | Pole | Zapis |
|---|---|---|---|
| A1 | książka | liczba ilustracji | 0 |
| A2 | książka | liczba ilustracji | puste, bez wyjaśnienia |
| A3 | książka | czas nagrania | puste |
| A4 | nagranie | czas nagrania | autor dokumentuje trwanie, brak liczby w eksporcie |
| A5 | nagranie | czas nagrania | autor nie zna liczby |
| A6 | książka | liczba ilustracji | 4 |

### Zadanie 1

Uzupełnij tabelę o status adekwatności, status obecności wartości oraz przyczynę braku, jeśli podano. Dla każdej karty zapisz wyłącznie wniosek uzasadniony przez tekst. Porównaj A1 i A2. Czy obie oznaczają książkę bez ilustracji? Wyjaśnij różnicę A3 i A5. W A4 określ, czy brak dotyczy obiektu, jego autora czy prezentowanego eksportu. Zapisz dwa zdania, których nie wolno wyprowadzić z tabeli, np. łączących pustą rubrykę z brakiem cechy. Jeżeli dla A4 nie znamy czasu nagrania, nie przypisuj mu liczby ani innej kategorii liczbowej.

## 🕰️ Stacja 2. Czas braku i czas poznania

W wersji A rejestru redaktor widział trzy wiersze z opisem kart. Wersja B powstała później. Odpowiedzi dokumentują stan wiedzy w określonym czasie; w klasie używamy chwil T1, T2, T3 bez dat rzeczywistych.

| Karta | T1, pierwszy eksport | T2, nowa informacja | T3, drugi eksport |
|---|---|---|---|
| B1 | pole puste | autor przekazał liczbę 7 | wpis 7 |
| B2 | wpis 3 | autor zgłosił pomyłkę i wskazał 5 | wpis 5 |
| B3 | pole puste | nie uzyskano informacji | pole puste |
| B4 | wpis 0 | brak zmiany informacji | wpis 0 |

### Zadanie 2

Dla każdej karty zaznacz, czy późniejsza wersja stanowi uzupełnienie brakującej informacji, korektę wcześniejszej wartości, brak zmiany stanu wiedzy czy utrzymanie znanej wartości. Wyjaśnij, dlaczego B1 nie oznacza wzrostu wartości z zera do siedmiu. W B2 podaj, czego dotyczy zmiana: poprawionego zapisu czy zmiany obiektu w świecie. Czy możemy z tabeli ustalić, kiedy powstała rzeczywista cecha? Zapisz wersję pierwotną i zmienioną bez zamiany czasu poznania na czas zdarzenia.

## 🔎 Stacja 3. Widok prezentacji i źródło

Model obejmuje kartę źródłową i dwa odrębne widoki. W pierwszym edycja pola może być ukryta przez ustawienia filtru; w drugim pole zostało pominięte ze względu na ograniczony zakres publikacji. Nie badamy danych ukrytych w rzeczywistych plikach i nie zmieniamy uprawnień.

| Karta | Źródło | Widok P | Widok Q |
|---|---|---|---|
| C1 | liczba 2 | 2 | 2 |
| C2 | liczba 6 | 6 | nie pokazano |
| C3 | wartość nieznana | puste | puste |
| C4 | liczba 0 | nie pokazano | 0 |
| C5 | brak informacji o źródle | puste | puste |

### Zadanie 3

Zestaw różnice między źródłem, widokiem P i widokiem Q. Oblicz liczbę kart z udokumentowaną wartością w źródle, liczbę widocznych wartości w P i w Q. Ile kart ma jednocześnie wartość widoczną w obydwu widokach? Czy dwa widoki mają identyczne pokrycie, jeżeli pokazują po dwie wartości? Wyjaśnij na podstawie identyfikatorów. Dla C3 i C5 podaj różnicę zakresu wiedzy o pustym polu. Zapisz zdanie wyjaśniające, dlaczego liczba nieudostępniona w widoku nie jest automatycznie nieistniejącą cechą.

## 📊 Stacja 4. Dwa poprawne mianowniki

W zbiorze fikcyjnych obiektów sześć kart zawiera pole przewidziane dla nagrań, cztery są kartami książek. Spośród sześciu pól adekwatnych do nagrań cztery zawierają liczbę (w tym jedno zero), jedno ma udokumentowaną przyczynę braku, jedno pozostaje puste bez wyjaśnienia. Cztery nieadekwatne pola opisano odpowiednią etykietą.

### Zadanie 4

Policz udział pól adekwatnych wśród dziesięciu wszystkich kart. Oblicz udział znanych liczbowych wartości wśród sześciu adekwatnych pól i wśród dziesięciu pól całego zbioru. Oblicz także udział adekwatnych pól z udokumentowanym stanem: liczba albo udokumentowana przyczyna braku. Porównaj wyniki, nazwij każdy mianownik i zinterpretuj wyłącznie jako cechę opisanego zbioru katalogowego. Zapisz, dlaczego udokumentowana przyczyna braku nie staje się wartością liczbową. Nie próbuj poprawiać kompletności przez wyłączenie nieznanych pól z mianownika bez zdefiniowania innego pytania.

## 🧩 Stacja 5. Formalny stan a dowód treści

| Wiersz | Informacja o dokumencie | Właściwy zakres pytania |
|---|---|---|
| E1 | istnieje karta z identyfikatorem | czy znamy treść pola? |
| E2 | karta w katalogu, pole opisane „liczba 4” | czy znamy liczbę? |
| E3 | karta odczytana, pole nie dotyczy obiektu | czy brak jest nieadekwatnością? |
| E4 | widok eksportu nie ma kolumny | czy źródło zawiera pole? |
| E5 | wersja v2 ma puste pole, v1 wartość 2 | czy znamy status v2? |

### Zadanie 5

Dla każdego wiersza odpowiedz na pytanie w ostatniej kolumnie. Przy odpowiedzi „nieustalone” dopisz jeden brakujący dowód. W E5 nie przenoś wartości v1 do v2, chyba że jest jawna deklaracja wersji o zachowaniu tej wartości, której w tabeli nie ma. Zaproponuj dwie neutralne notatki: pierwszą o E1, drugą o E4. Nie dopisuj nazwy brakującego dokumentu, której nie otrzymałeś. Wskaż analogię do rozróżnienia dokumentu i jego treści w lekcji 12.1.

## 🧭 Stacja 6. Raport końcowy

Prowadzący przekazuje zbiór pięciu fikcyjnych kart z jednego wydania katalogu: F1 zawiera liczbę 0, F2 liczbę 8, F3 jest adekwatna lecz źródło nazywa wartość nieznaną, F4 jest adekwatna lecz w widoku pominięto pole, F5 jest nieadekwatna według jawnej definicji obiektu. Nie ma innych informacji.

### Zadanie 6

Przygotuj raport składający się z czterech części: zbiór i jednostka, tabela pięciu stanów, liczby i mianowniki oraz granice wniosku. Policz odrębne karty, adekwatne pola, widoczne wartości liczbowe i pola adekwatne bez widocznej liczby. Nazwij różnicę między F3 i F4. Wskaż, czy można obliczyć średnią dla wszystkich adekwatnych pól. Jeśli obliczasz średnią wyłącznie dwóch dostępnych liczb, nazwij ją w sposób niebudzący wątpliwości co do mianownika. Zapisz przynajmniej jedno zdanie, które przedstawia ograniczenie bez obwiniania autora dokumentu.

## 📦 Oddanie

Oddaj sześć samodzielnych rozwiązań i raport. Po otrzymaniu informacji zwrotnej możesz przejść do [banku GIFT](../../question-bank/12_1.gift) z dwunastoma pytaniami. [H5P: cztery pola kontroli](../../h5p/12_1_ocena_brak_i_zakres.h5p) jest dodatkowym sposobem utrwalenia; alternatywą jest diagram i pełny opis słowny powyżej. Animacja nie jest konieczna do wykonania zadania. Nie używamy żadnych rzeczywistych danych ani nie zmieniamy dokumentacji w systemie zewnętrznym.

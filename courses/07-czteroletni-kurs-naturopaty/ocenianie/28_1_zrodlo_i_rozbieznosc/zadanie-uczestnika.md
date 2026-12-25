# 28.1 — zadanie oceniane: źródło obserwacji, kopia wpisu i rozbieżności

Powiązanie: [lekcja 28.1](../../28_1_diagnostyka_neurologiczna.md), pracownie A i C, odczyt raportów specjalistycznych oraz dokumentacja. Czteroletni kurs naturopaty, semestr III. Materiał do recenzji. Jest to zadanie z organizacji informacji, nie sprawdzian uprawnień do rozpoznawania choroby ani do wykonywania badania neurologicznego.

## 🎯 Cel i organizacja

Po rozwiązaniu zadania potrafisz przypisać twierdzenie do jego pierwotnego źródła, odróżnić bezpośrednią obserwację od jej powtórzenia w późniejszym dokumencie, zidentyfikować grupy wpisów opisujące ten sam obiekt oraz zachować rozbieżność bez bezpodstawnego wskazywania, kto ma rację. Przygotujesz również krótkie neutralne przekazanie, w którym brak informacji nie zostanie utożsamiony z zaprzeczeniem obserwacji.

Czas pracy: około 60–80 minut. Materiały: papier, ołówek, tabele, kalkulator w razie potrzeby i publiczne odsyłacze poniżej. Wszystkie dane odnoszą się do fikcyjnej wystawy plakatów, nie do osób lub objawów. Nie wykonujemy badań, nie interpretujemy obrazów, EEG ani rzeczywistych nagrań. Nie kontaktujemy się z rzeczywistymi świadkami i nie zbieramy danych osobowych. W przypadku rzeczywistych nagłych objawów neurologicznych należy natychmiast uzyskać pomoc ratunkową, w Polsce 112 lub 999; żaden formularz edukacyjny nie jest warunkiem wezwania pomocy.

## 🧠 Podstawy: informacja a jej nośnik

Lekcja 28.1 rozróżnia wypowiedź osoby, obserwację oraz wniosek profesjonalisty. W ocenie neurologicznej wywiad i dodatkowe informacje mogą mieć różne znaczenie, zależnie od sposobu uzyskania i kontekstu. NICE wskazuje na wartość relacji świadków w profesjonalnej ocenie podejrzenia napadu, jednocześnie podkreślając ograniczenia EEG jako narzędzia wykluczania padaczki [1]. Nie daje to osobie szkolącej się prawa do samodzielnej interpretacji badania. Naszym zadaniem jest zachowanie w dokumentacji różnicy pomiędzy informacją przekazaną przez kogoś, jej źródłem i tym, co faktycznie pozostaje nieznane.

Na zajęciach użyjemy papierowych kart wystawy. Jedna osoba może odnotować określony kolor plakatu w określonym czasie. Druga może przepisać ten wpis, trzeci dokument może go włączyć do podsumowania. Powstają trzy dokumenty, lecz nie powstają z tego powodu trzy niezależne obserwacje. Jeżeli inna osoba rzeczywiście widziała ten sam plakat w tym samym czasie, jej zapis może stanowić odrębną relację. Nawet wtedy nie wolno zakładać, że różne dokumenty mają pełną niezależność; w rzeczywistych danych wymaga to ustalenia, jak powstały.

| Pojęcie | Znaczenie w ćwiczeniu |
|---|---|
| Obiekt | Plakat oznaczony niepowtarzalną literą. |
| Cechy i warunki | Umowny kolor etykiety, strona plakatu albo termin odczytu. |
| Dokument pierwotny | Zapis osoby, która według scenariusza bezpośrednio widziała oznaczenie. |
| Kopia | Wpis powstały przez przepisanie wskazanego źródła bez ponownej obserwacji. |
| Samodzielna relacja | Odrębny zapis bezpośredniej obserwacji według danych zadania. |
| Rozbieżność | Różne odpowiedzi dotyczące tej samej cechy, obiektu i warunków, bez ustalonego wyjaśnienia. |
| Brak statusu | Nie wiadomo, czy informacja jest bezpośrednia, pochodzi z kopii albo czy dana cecha została oceniona. |

Sformułowanie „nie zauważono niebieskiej etykiety” nie jest automatycznie równoważne zdaniu „etykieta była innego koloru”. W pierwszym przypadku ważny jest zakres obserwacji: czy widziano obiekt, czy widziano właściwą stronę, czy w ogóle oceniano kolor. W drugim należy mieć wprost potwierdzony inny kolor. W dokumentacji edukacyjnej warto pozostawić dokładny opis zamiast następnego poziomu interpretacji.

## 📚 Rozwiązany przykład

| Dokument | Obiekt i termin | Informacja | Źródło według opisu |
|---|---|---|---|
| D1 | Plakat A, termin T1, przód | Etykieta niebieska | Bezpośrednia relacja R1 |
| D2 | Plakat A, T1, przód | Etykieta niebieska | Kopia D1 |
| D3 | Plakat A, T1, przód | Etykieta zielona | Bezpośrednia relacja R2 |
| D4 | Plakat A, T1, tył | Etykieta żółta | Bezpośrednia relacja R3 |
| D5 | Plakat A, T2, przód | Etykieta zielona | Bezpośrednia relacja R1 |
| D6 | Plakat A, T1, przód | Kolor nieznany | Nie ustalono pochodzenia wpisu |

Patrząc na wszystkie dokumenty, znajdziemy sześć wpisów. Są cztery potwierdzone zapisy bezpośredniej obserwacji, jedna kopia i jeden zapis nieznanego pochodzenia. D1 i D2 nie stanowią dwóch różnych relacji. D3 stanowi odrębne źródło dotyczące tej samej cechy (koloru etykiety z przodu plakatu A w terminie T1). Dlatego D1 i D3 są ze sobą rozbieżne. D4 odnosi się do innej strony plakatu i nie jest bezpośrednio sprzeczny z D1. D5 dotyczy późniejszego terminu, więc nie dowodzi, jaki kolor był o wcześniejszej porze. D6 nie potwierdza żadnego koloru. Nie wybieramy wersji na podstawie liczby kopii, późniejszej daty raportu ani preferencji organizatora.

Przykładowa neutralna notatka brzmi: „Dla plakatu A, przód, T1 relacja R1 podaje kolor niebieski, relacja R2 zielony. D2 jest kopią D1. Relacja R3 dotyczy tyłu plakatu, a kolejny zapis R1 terminu T2, więc nie rozstrzygają wcześniejszej rozbieżności. W D6 nie ustalono koloru ani źródła. Potrzeba wyjaśnienia relacji R1/R2 w odpowiednim zakresie”. To jest opis archiwalny, nie diagnoza.

~~~mermaid
flowchart TD
    A["Ustal obiekt, cechę i termin"] --> B["Sprawdź pochodzenie dokumentu"]
    B --> C{"Czy potwierdzono ponowną obserwację?"}
    C -->|"Nie, kopia"| D["Połącz wpis z pierwotnym źródłem"]
    C -->|"Tak"| E["Zachowaj jako odrębną relację"]
    C -->|"Nie wiadomo"| F["Oznacz nieustalone pochodzenie"]
    D --> G["Porównaj wyłącznie zgodne zakresy"]
    E --> G
    F --> G
    G --> H["Zapisz różnicę lub brak bez rozstrzygania"]
~~~

Alternatywa tekstowa: najpierw ustal, jakiego obiektu i jakich warunków dotyczy wpis. Sprawdź, czy jest powtórzeniem informacji, bezpośrednią relacją lub czy pochodzenia nie ustalono. Następnie porównuj tylko dokumenty o zgodnym zakresie i odnotuj rozbieżność lub brak. Nie decyduj o prawdziwości na podstawie liczby kopii.

## ✍️ Część oceniana

### A. Liczenie dokumentów i źródeł (3 pkt)

| Dokument | Treść | Pochodzenie |
|---|---|---|
| A1 | Plakat P, przód, T1: czerwony | Relacja K1 bezpośrednia |
| A2 | Plakat P, przód, T1: czerwony | Kopia A1 |
| A3 | Plakat P, przód, T1: czerwony | Przepisano A2 |
| A4 | Plakat P, przód, T1: niebieski | Relacja K2 bezpośrednia |
| A5 | Plakat P, przód, T1: niebieski | Streszczenie A4 |
| A6 | Plakat P, przód, T1: czerwony | Nieznane pochodzenie |

Podaj liczbę dokumentów, bezpośrednich relacji, zidentyfikowanych kopii pośrednich i bezpośrednich oraz wpisów o nieznanym pochodzeniu. Narysuj rodzinę A1 i rodzinę A4, wskazując, które wpisy powtarzają to samo źródło. Czy liczba dokumentów popierających czerwony kolor pozwala rozstrzygnąć spór? Wyjaśnij różnicę pomiędzy liczbą nośników i liczbą potwierdzonych relacji.

### B. Zgodność zakresów (3 pkt)

| Dokument | Obiekt | Termin | Strona | Kolor |
|---|---|---|---|---|
| B1 | Plakat R | T1 | przód | zielony |
| B2 | Plakat R | T1 | tył | czerwony |
| B3 | Plakat R | T2 | przód | czerwony |
| B4 | Plakat S | T1 | przód | czerwony |
| B5 | Plakat R | T1 | przód | czerwony |

W zadaniu wszystkie pięć zapisów to odrębne relacje. Porównaj B1 z każdym pozostałym dokumentem i wskaż, w którym przypadku zakres jest identyczny. Dla każdej innej pary nazwij konkretną różnicę. Jeśli dwie relacje dotyczą różnego czasu, wyjaśnij, dlaczego nie wolno na tej podstawie przypisać zmiany obiektu bez dodatkowej obserwacji i informacji o warunkach.

### C. Brak, zaprzeczenie, brak obserwacji (3 pkt)

W trzech kartach opisano ten sam plakat. Karta C1 mówi „sprawdzono przód w terminie T1: brak niebieskiej etykiety”. C2 mówi „w terminie T1 nie sprawdzono koloru”. C3 mówi „sprawdzono przód w terminie T1: niebieska etykieta widoczna”. Wybierz parę, w której występuje rozbieżność co do tej samej cechy w tych samych warunkach. Wyjaśnij, jak należy potraktować brak w C2. Czy można wywnioskować, że w C1 i C2 nie było niebieskiej etykiety? Uzasadnij.

### D. Neutralne przekazanie (3 pkt)

Organizator odczytał zestaw A i napisał: „Na pewno plakat był czerwony, bo cztery wpisy to potwierdzają. Niebieska relacja jest błędna”. Przygotuj krótkie przekazanie, maksymalnie sześć zdań, w którym poprawisz ten wniosek, uwzględnisz obie znane relacje, pochodzenie kopii i nieustalone źródło, a na końcu wskażesz neutralne pytanie do osoby, która może wyjaśnić rozbieżność. Nie używaj rzeczywistej dokumentacji zdrowotnej ani przykładów diagnoz.

## 📎 Forma oddania

Odpowiedzi uporządkuj według części A–D. Przy każdym wniosku podaj numer dokumentu i jego zakres. Wskaż jawnie, czy istnieje potwierdzona relacja, kopia, brak obserwacji lub nieustalone pochodzenie. Nie dopisuj wiedzy, której nie ma w scenariuszu. W razie pomyłki zachowaj pierwotny zapis i pokaż, co poprawiono. Odpowiedzi prowadzącego są w osobnym pliku.

### Źródła i materiały uzupełniające

1. NICE, Wielka Brytania, [NG217 — Diagnosis and assessment of epilepsy](https://www.nice.org.uk/guidance/ng217/chapter/diagnosis-and-assessment-of-epilepsy), znaczenie wywiadu i relacji świadka oraz granice EEG; nie jako instrukcja wykonania badania.
2. WHO, międzynarodowe [ICF](https://www.who.int/standards/classifications/international-classification-of-functioning-disability-and-health), rozróżnianie rodzaju informacji o funkcjonowaniu.
3. Pacjent.gov.pl, Polska, [Udar? Reaguj szybko](https://pacjent.gov.pl/aktualnosc/udar-reaguj-szybko), znaczenie natychmiastowej pomocy.
4. Epilepsy Foundation of America, USA, [What is Epilepsy — Understanding Epilepsy](https://www.youtube.com/watch?v=kmTuOGLQuqY), publiczny materiał edukacyjny z 2009 r. według metadanych wyszukiwania. Wskazuje w opisie na odrębność zdarzenia i rozpoznania choroby; nie należy traktować tego starszego filmu jako aktualnych wytycznych.
5. WHO, [Clinician Documentation Hub](https://www.who.int/standards/classifications/clinician-documentation-hub), międzynarodowy materiał o różnicach między informacją o chorobie i funkcjonowaniu.

Sprawdzono publiczne adresy i opisy 25.12.2026. Nie oglądano całego filmu i nie potwierdzano uprawnień do osadzania nagrania; nie kopiowano treści. Nie importowano materiału do Moodle.

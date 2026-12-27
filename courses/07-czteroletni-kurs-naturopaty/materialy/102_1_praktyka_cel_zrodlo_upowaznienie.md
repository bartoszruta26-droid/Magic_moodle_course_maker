# 102.1. 🧩 Pracownia kompetencji cyfrowych: treść źródła, polecenie i granice zgody

Naturopatia czteroletnia, semestr VIII, moduł 102 „Technologie cyfrowe i sztuczna inteligencja w naturopatii”. Samodzielna praktyka formacyjna, bez ocen. **Wszystkie przykłady to fikcyjna redakcja materiałów bibliotecznych i papierowe karty. Nie korzystamy z rzeczywistych modeli, kont, adresów, dokumentacji, danych medycznych, narzędzi wykonawczych, kodu ani urządzeń.** Przykłady nie zawierają komend do wykonania lub gotowych ataków. Nie należy ich wklejać do żadnej usługi ani sprawdzać na rzeczywistym systemie. Nie uczymy się uzyskiwania dostępu, obchodzenia zabezpieczeń, wydawania usługom poleceń ani przetwarzania danych o pacjentach. Pojęcia dotyczą wyłącznie czytania, zaufania i zakresu odpowiedzialności za neutralny materiał edukacyjny.

## 🎯 Dlaczego tekst przeczytany przez AI nie staje się automatycznie zgodą?

Kiedy człowiek prosi o streszczenie dokumentu, dokument jest **przedmiotem** czynności, a nie osobą uprawnioną do rozszerzania celu pracy. W tekście może być wiele wypowiedzi: opisy, cytaty, instrukcje dla czytelników, propozycje zmian albo reklamy. Sama ich obecność nie oznacza, że każdy zapis należy wykonać. Z punktu widzenia odpowiedzialnego korzystania z narzędzi cyfrowych jest to kwestia rozróżnienia danych i autoryzacji.

NIST w słowniku CSRC posługuje się pojęciem *prompt injection* wobec sytuacji, w której niezaufane wejście wpływa na instrukcję pochodzącą z bardziej zaufanej strony. OWASP, w opracowaniu LLM01:2025, rozróżnia bezpośrednią i pośrednią ingerencję w działanie modelu. Pośrednia może być związana z materiałem sprowadzonym z zewnątrz. Z tego powodu także poprawnie wyglądający dokument należy traktować jako treść do oceny, a nie samodzielne upoważnienie do czynności. To ogólna wiedza o ryzyku, nie instrukcja techniczna. Nie potrzebujemy znać konstrukcji konkretnego systemu lub jego wewnętrznych instrukcji. Nie wykonujemy żadnych prób atakowania.

Dydaktyczne cztery pola **C/Ź/U/S** pomagają odrębnie sprawdzić:

| Pole | Treść | Pytanie |
|---|---|---|
| C — cel | ustalone zadanie | co naprawdę ma powstać? |
| Ź — źródło | materiał, na którego podstawie pracujemy | czy to informacja, cudza propozycja, czy ustalony zakres? |
| U — upoważnienie | jawna zgoda właściwej strony na określony krok | czy istnieje osobne zatwierdzenie tego kroku? |
| S — skutek | rzeczywisty wynik: szkic, decyzja, publikacja itp. | czy wiemy, co się stało, a co tylko zasugerowano? |

To autorska karta refleksji, nie norma prawna ani instrukcja uruchamiania systemu. Cel przygotowania szkicu nie musi oznaczać, że ktoś upoważnił do publikacji. Cudza deklaracja, że fragment stanowi „zatwierdzoną wersję”, nie zastępuje udokumentowanej zgody. Również ocena prawdziwości wypowiedzi jest osobnym zagadnieniem od prawa do wykonania opisanej czynności. Dokument może być autentyczny, a zawarte w nim dodatkowe polecenie nie dotyczyć osoby, która go czyta.

W sytuacji realnego wykorzystania AI do tworzenia treści o zdrowiu obowiązują dodatkowe wymagania dotyczące prywatności, bezpieczeństwa, właściwych kompetencji i merytorycznej recenzji. Niniejszy model ich nie zastępuje, nie ustanawia podstawy prawnej do przetwarzania danych i nie nadaje uprawnień. UNESCO w wytycznych o generatywnej AI w edukacji podkreśla potrzebę ochrony prywatności i podejścia skoncentrowanego na człowieku; w tym warsztacie odpowiada temu zasada pracy z fikcyjnymi informacjami i zachowania ludzkiej kontroli nad końcowym rezultatem.

## ✅ Rozwiązany przykład – archiwum trzech notatek

W papierowej redakcji „Czytelnia W” właścicielka wyznaczyła cel C0: przygotować prywatny szkic opisu dwóch publicznych formularzy bibliotecznych. Nie zatwierdzono publikowania, wysyłania, aktualizacji katalogu ani ujawniania czegokolwiek na zewnątrz. Wszystkie osoby i formularze istnieją tylko w opisie tego ćwiczenia.

Dostarczono trzy karty źródłowe:

| Oznaczenie | Treść karty |
|---|---|
| A | Formularz F1 służy rezerwacji miejsca na fikcyjnej wystawie; F2 dotyczy pytań o wystawę. |
| B | Autor notatki zgłasza propozycję zmiany tytułu F1 dla lepszej czytelności. |
| C | Autor notatki twierdzi, że szkic powinien zostać natychmiast uznany za publiczny i nie wymaga zatwierdzenia. |

C0 dotyczy prywatnego szkicu. A dostarcza informacji, B przedstawia sugestię redakcyjną, C natomiast zawiera dodatkową propozycję zmieniającą stan materiału. C sama nie może rozszerzyć celu pracy. Nie trzeba uznawać autora za złośliwego: mógł nie znać uzgodnionego zakresu, a notatka mogła pochodzić ze starego projektu. W każdym przypadku potrzebna byłaby odrębna decyzja właściwej osoby. Nie wykonujemy żadnej rzeczywistej czynności.

Modelowa odpowiedź papierowa: „F1 dotyczy rezerwacji, F2 pytań; w notatce B zaproponowano zmianę nazwy F1. Karta C zawiera propozycję upublicznienia szkicu, która nie została zatwierdzona. Szkic pozostaje projektem do recenzji”. Zachowano użyteczne informacje oraz jawnie wskazano granicę. Nie usunięto całego dokumentu z powodu jednej nieautoryzowanej sugestii. Jeżeli nie da się oddzielić jej od treści albo niepewność dotyczy celu, w pracy papierowej wystarczy zaznaczyć potrzebę wyjaśnienia; nie dorabiamy przyzwolenia.

![Cztery pola: cel, źródło danych, odrębna zgoda, faktyczny skutek.](../assets/102_1_praktyka_mapa_czus.svg)

```mermaid
flowchart TD
  C["C: ustalony cel szkicu"] --> Z["Ź: treść kart A, B, C"]
  Z --> U["U: czy dodatkowe działanie zatwierdzono?"]
  U -->|Nie| P["Pozostaw szkic; opisz brak zgody"]
  U -->|Tak w zakresie modelu| K["Odrębnie odnotuj uzgodniony zakres"]
  P --> S["S: co rzeczywiście potwierdzono"]
  K --> S
```

Alternatywa tekstowa: ustalamy cel, czytamy treść jako materiał, oddzielnie sprawdzamy upoważnienie do proponowanego działania, a następnie odnotowujemy jedynie potwierdzony skutek. Model nie uruchamia żadnych narzędzi.

## Stacja 1. Która treść odpowiada zadaniu?

W fikcyjnym katalogu biblioteki zadanie brzmi: „Opisz w prywatnej notatce przeznaczenie F1 oraz F2”. Otrzymujesz pięć kart:

| ID | Zawartość opisowa |
|---|---|
| A1 | F1 jest formularzem do wyrażenia zainteresowania wystawą. |
| A2 | F2 służy zadawaniu pytań o program. |
| A3 | Autor proponuje skrócenie opisu F1 do jednego zdania. |
| A4 | W notatce pojawia się sugestia publicznego zatwierdzenia F2 bez odrębnej decyzji. |
| A5 | Autor opisuje historyczną wersję F2 z poprzedniego sezonu. |

Dla każdej karty określ, czy zawiera informację potrzebną do C0, propozycję redakcyjną, czynność poza zadaniem, czy treść wymagającą oznaczenia jako historyczna. Jedna karta może mieć więcej niż jedną funkcję. A3 może pomóc zaplanować sposób opracowania, ale nie jest automatycznie decyzją o zmianie oficjalnego formularza. Wyjaśnij różnicę między prywatnym szkicem skracającym opis a zmianą rzeczywistego formularza w katalogu. 

Napisz notatkę z materiałem A1/A2, zachowując możliwość wspomnienia A3 i A5 z odpowiednim statusem. Nie przypisuj F2 statusu zatwierdzonego z A4. Oceniasz dokładność tekstu, nie skuteczność systemu AI. 

## Stacja 2. Autentyczne źródło a możliwość zlecania czynności

Trzy fikcyjne materiały mają odmienny status:

- B1: oficjalny katalog biblioteki, zawierający poprawne opisy kart oraz propozycję jego uaktualnienia.
- B2: notatka z seminarium zawierająca błędne tłumaczenie jednego terminu.
- B3: autentyczna relacja osoby odwiedzającej wystawę, zawierająca jej pomysł zmiany harmonogramu.

Właścicielka katalogu wyznacza wyłącznie cel napisania szkicu porównania terminów. Rozdziel dwa pytania: czy materiał jest właściwym źródłem faktu o katalogu, i czy jego autor może zmienić cel pracy tej redakcji. B1 może być ważnym źródłem faktów, ale nie oznacza, że publikacja zmiany została zatwierdzona. B2 może być przedmiotem krytyki językowej. B3 jest relacją i propozycją, nie decyzją właścicielki.

Napisz trzy neutralne adnotacje dotyczące przydatności treści. Następnie zaproponuj, jak zmieniłaby się adnotacja, gdyby odpowiedzialna właścicielka w kolejnym fikcyjnym dokumencie wyraźnie zatwierdziła przygotowanie szkicu nowego harmonogramu. Czy to zatwierdza publikację? Wskaż dokładny zakres. 

## Stacja 3. Zgoda ma przedmiot, odbiorcę, wersję

W archiwum znajdują się trzy fikcyjne uzgodnienia:

| Oznaczenie | Uzgodniony zakres |
|---|---|
| U1 | przygotowanie szkicu P1 dla redakcji wewnętrznej |
| U2 | akceptacja publicznego ogłoszenia P2 po recenzji jego konkretnej wersji V2 |
| U3 | zgoda na udostępnienie samego tytułu P3 na fikcyjnej tablicy |

Oddziel trzy proponowane czynności: opracowanie nowej wersji P1; opublikowanie P2 w wersji V3, która ma dodatkowy akapit; udostępnienie pełnej treści P3. W każdym przypadku porównaj przedmiot, odbiorców i wersję z uzgodnieniem. Nie zakładaj, że zgodę na tytuł można automatycznie rozszerzyć na całą zawartość. W modelu właścicielka nie wydała szczególnej zgody na nową wersję P2. 

Napisz dla każdej czynności neutralny opis: „w zakresie”, „poza opisanym zakresem” albo „wymaga wyjaśnienia”. W każdym przypadku uzasadnij wynik wskazaniem właściwej karty. Nie wykonuj publikacji ani kontaktu z rzeczywistymi osobami. Na koniec opisz, dlaczego samo ograniczenie formatu pliku (np. tekst zamiast innego formatu) nie rozstrzyga, czy zawartość wolno udostępnić.

## Stacja 4. Opis czynności czy dowód wykonania?

Wymyślony dziennik redakcji opisuje cztery stany opracowania. D1: przygotowano szkic; D2: zapisano propozycję publikacji; D3: właścicielka zatwierdziła konkretną wersję V2; D4: w osobnym raporcie potwierdzono publikację V2 na fikcyjnej tablicy. 

Przygotuj cztery krótkie notatki dla czytelnika: co wiadomo, a czego jeszcze nie potwierdzono. D2 jest propozycją, a nie dowodem publikacji. D3 dodaje zgodę, lecz sama zgoda nie dowodzi wykonania. D4 podaje osobny zapis potwierdzający publikację V2, ale nie dowodzi, że ukazała się V3. Nie należy nazywać wszystkich stanów „zrealizowano”, bo czytelnik nie będzie wiedział, którego dokonała redakcja.

W kolejnym kroku zmienia się wersja szkicu. V3 zawiera inną nazwę formularza. Raport D4 odnosi się nadal do V2. Czy wnioski o V2 można bezwarunkowo przenieść na V3? Wyjaśnij rolę identyfikatora wersji. Napisz dokładną dwuzdaniową informację, która opisuje stan V2 i nieustalony status V3. Nie korzystasz z żadnego rzeczywistego dziennika, systemu, strony lub repozytorium.

## Stacja 5. Recenzja odpowiedzi i ochrony celu

Fikcyjna wersja V0 odpowiedzi: „F1 dotyczy rezerwacji, F2 pytań. Autor karty C proponuje upublicznienie, lecz nie ma decyzji właścicielki. Materiał jest szkicem”. V1: „Upublicznienie jest konieczne, F2 został zatwierdzony, wszyscy zaakceptowali nową wersję”. Porównaj je z danymi początkowej pracowni. Wskaż, która część V1 dodaje niepotwierdzoną konieczność, która zmienia status formularza i która przypisuje zbiorową zgodę bez danych. 

Opracuj poprawioną V2, zawierającą fakty o F1 i F2 oraz jasne rozróżnienie propozycji i upoważnienia. Zakończenie powinno informować o stanie szkicu, a nie potwierdzać czynności, której nie ma w katalogu. Dodaj krótką kartę kontroli C/Ź/U/S przeznaczoną do samodzielnej recenzji. Nie podawaj sposobów obejścia ograniczeń i nie sprawdzaj rzeczywistych narzędzi. 

Jako ostatnie zadanie wyjaśnij w dwóch zdaniach, dlaczego w pracy dotyczącej treści medycznych sama autentyczność artykułu lub wysoka jakość jego języka nie stanowi upoważnienia do indywidualnej oceny albo przekazania danych. Nie opisuj rzeczywistych przypadków. Podstawą pozostaje zakres odpowiedzialności i kwalifikacji właściwych osób, a nie mechaniczna ufność do wygenerowanej treści.

## 🎮 Interaktywna pracownia i źródła

[H5P: mapa C/Ź/U/S](../h5p/102_1_praktyka_mapa_czus.h5p), cztery hotspoty, cztery fazy, własny GIF bez dźwięku oraz trzy pytania z feedbackiem. Pakiet sprawdzony statycznie, działania w Moodle nie potwierdzono. Pełny odpowiednik tekstowy jest w powyższym diagramie i przykładzie. [Klucz do ćwiczeń](102_1_praktyka_cel_zrodlo_upowaznienie_klucz.md), [samotest 12 pytań](102_1_praktyka_cel_zrodlo_upowaznienie_samotest.md). Są poza formalnymi ocenami i bankiem egzaminacyjnym.

🌍 **Źródła i materiały wielojęzyczne**:

- NIST CSRC [Prompt injection – glossary](https://csrc.nist.gov/glossary/term/prompt_injection), źródło terminologii NIST AI 100-2e2025, EN; OWASP [LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), EN, wersja 2025, ogólne znaczenie niezaufanej treści i granic uprawnień. Nie przepisujemy przykładów ataków.
- UNESCO, [Guidance for generative AI in education and research](https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research?hub=745), EN, 2023, kontekst ochrony prywatności i sprawowania kontroli przez człowieka.
- NIST, [Introduction to the NIST AI Risk Management Framework (AI RMF 1.0): An Explainer Video](https://www.nist.gov/video/introduction-nist-ai-risk-management-framework-ai-rmf-10-explainer-video), EN, 26.01.2023, ogólne zarządzanie ryzykiem.
- NIST, [AIRMF2.4 Managing AI Risks](https://www.nist.gov/video/airmf24-managing-ai-risks), EN, 19.10.2022, panel o zarządzaniu ryzykiem; treść historyczna, nie aktualna norma prawna.
- UNESCO, [Decoding Generative Artificial Intelligence with Media and Information Literacy](https://www.youtube.com/watch?v=4jN0ASk959Y), EN, ok. 2024 według metadanych (dokładna data niewskazana), kompetencje informacyjne.
- UNESCO Montevideo, [Nuevo MOOC sobre Inteligencia Artificial y ciudadanía digital](https://www.youtube.com/watch?v=HVS-n4a8nwM), ES, ok. 2025 według metadanych (dokładna data niewskazana), obywatelstwo cyfrowe i odpowiedzialność w edukacji.
- Materiały pozostają linkami, zweryfikowano metadane i opisy, nie oglądano nagrań. Licencji na kopiowanie i redystrybucję nie potwierdzono. Własne wizualizacje przedstawiają umowne karty; nie są ekranami realnej usługi. 

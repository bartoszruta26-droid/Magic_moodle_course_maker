# 1.1. Od objawu do decyzji o skierowaniu

Uzupełnienie [stacji OSCE](../../1_1_cele_zakres_metodologia.md) • 10 minut • przypadek fikcyjny. Ćwiczenie dotyczy dorosłych bez objawów alarmowych. Omawia zalecenie brytyjskie, a organizację skierowania należy dostosować do lokalnych procedur.

1. **Przed pokazaniem grafiki** poproś o zapisanie słów pacjentki o guzikach. Jakie badanie pozwoli oddzielić ograniczenie funkcji od cech zapalenia?
2. **Odsłaniaj kolejne pola** [infografiki SVG](decyzja.svg). MCP oznacza stawy śródręczno-paliczkowe. Poproś o wskazanie, gdzie kończy się obserwacja i zaczyna hipoteza.
3. **Próba indywidualna** — [H5P](decyzja.h5p), jedna odpowiedź z czterech, 1 punkt. Po informacji zwrotnej można ponowić próbę. Pakiet zawiera treść i wymaga zainstalowanej biblioteki H5P.MultiChoice 1.16 z zależnościami. Sprawdzono ZIP, oba JSON-y, zgodność nazwy biblioteki, klucz i obecność komentarzy. Brak testu importu i odtwarzania. W środowisku testowym sprawdź wynik 0/1 po błędzie, komentarz, ponowienie i 1/1 po prawidłowej odpowiedzi.
4. **Omówienie** — zmień przypadek na jeden duży staw z podejrzeniem utrzymującego się zapalenia błony maziowej o niejasnej przyczynie, bez pozostałych kryteriów pilności. Nadal wskazana jest konsultacja specjalistyczna. Brak kryteriów pilności z NG100 nie wyklucza innych wskazań do pilnej pomocy.

![Cztery etapy oceny bólu dłoni](decyzja.svg)

**Wzór wpisu.** Pacjentka zgłasza sześć tygodni bólu dłoni i trudność w zapinaniu guzików. W badaniu miękki obrzęk MCP II–III obustronnie. Podejrzenie utrzymującego się zapalenia błony maziowej kilku małych stawów, etiologia nieustalona. Pilne skierowanie do reumatologa mimo prawidłowego CRP i ujemnego czynnika reumatoidalnego (RF). Sam obraz nie przesądza o reumatoidalnym zapaleniu stawów (RZS).

[Edytowalne etapy w draw.io](decyzja.drawio.xml) · [Drzewo decyzji Mermaid](decyzja.mmd)

```mermaid
flowchart TD
 A["Dorosła osoba bez objawów alarmowych"] --> B{"Podejrzenie utrzymującego się zapalenia błony maziowej o nieznanej przyczynie?"}
 B -->|Nie| C["Oceń inne przyczyny i ustal kontrolę"]
 B -->|Tak| D{"Małe stawy dłoni lub stóp, więcej niż jeden staw albo co najmniej 3 miesiące do zgłoszenia się po pomoc?"}
 D -->|Tak| E["Pilne skierowanie nawet przy prawidłowym CRP i ujemnym RF"]
 D -->|Nie| F["Skierowanie do specjalisty"]
 E --> G["Badania dodatkowe nie powinny opóźniać skierowania"]
 F --> G
```

## Materiały do pracy własnej

| Źródło i język | Zadanie |
|---|---|
| [NICE NG100, 1.1.1–1.1.2](https://www.nice.org.uk/guidance/ng100/chapter/recommendations) · EN | Podstawa schematu. Wskaż dwa niezależne powody pilności w przypadku pacjentki. |
| [Pacjent.gov.pl, RZS, PDF](https://pacjent.gov.pl/print/pdf/node/472) · PL | Odszukaj CRP i ACPA. Wyjaśnij różnicę między wskaźnikiem zapalenia a przeciwciałami. |
| [Stanford Medicine 25, Knee Exam](https://med.stanford.edu/stanfordmedicine25/the25/knee.html) · EN, uczelnia | Prześledź porównanie stron podczas oglądania kolan. Wymień obserwację, którą można opisać bez rozpoznawania przyczyny. |
| [American College of Rheumatology, Rheumatoid Arthritis](https://rheumatology.org/patients/rheumatoid-arthritis) · EN, towarzystwo naukowe | Przełóż opis objawów na dwa neutralne pytania do pacjentki. |

**Prawa do wykorzystania.** Publiczne materiały u wydawców udostępniono tu wyłącznie jako odnośniki. Nie potwierdzono wspólnej otwartej licencji na reprodukcję, tłumaczenie ani dystrybucję ich treści. Nie dołączono nagrań, ilustracji ani kodu bibliotek. Grafika, przypadek i pytanie są autorskie. W metadanych H5P pozostawiono U (licencja nieokreślona).

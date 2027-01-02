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

---

# Multimedia i materiały źródłowe — GALS/REMS

Rozdział: 1.1. Cele, zakres i metodologia badania reumatologicznego. Zasoby poniżej służą nauce techniki badania. Odsyłacze prowadzą do stron wydawców; nie pobieramy ani nie redystrybuujemy nagrań.

## Materiały zweryfikowane

| Materiał | Język / typ wydawcy | Zastosowanie dydaktyczne | Status licencji |
|---|---|---|---|
| [EULAR School of Rheumatology — Principles of the Musculoskeletal History and Examination](https://www.youtube.com/watch?v=0NPYiXF1CdQ) | EN; oficjalny kanał EULAR, film opublikowany 2014-09-02 | Podstawy wywiadu i badania układu mięśniowo-szkieletowego; obejrzeć z listą etapów badania | YouTube standardowa licencja; odsyłacz do oryginału, bez kopiowania |
| [Arthritis UK — GALS](https://www.arthritis-uk.org/health-and-care-professionals/musculoskeletal-clinical-assessment/clinical-assessment-of-patients-with-musculoskeletal-conditions/the-musculoskeletal-examination-gals/) | EN; organizacja pozarządowa | Przesiew chodu, kończyn górnych i dolnych oraz kręgosłupa | Otwartej licencji na ponowne wykorzystanie filmu nie potwierdzono |
| [Arthritis UK — REMS](https://www.arthritis-uk.org/health-and-care-professionals/musculoskeletal-clinical-assessment/clinical-assessment-of-patients-with-musculoskeletal-conditions/the-musculoskeletal-examination-rems/) | EN; organizacja pozarządowa | Badanie regionalne według sekwencji look–feel–move–function | Odsyłacz do wydawcy; nie kopiować bez zgody |
| [Arthritis Society Canada — Musculoskeletal Examination Videos](https://arthritis.ca/healthcare-professionals/tools-resources/) | EN; organizacja pozarządowa | Demonstracje badania dłoni, łokcia, barku, biodra, kolana, stopy i kręgosłupa | Warunki wykorzystania należy sprawdzić u wydawcy; używać odsyłaczy |
| [ACR Rheum2Learn 2.0 — Musculoskeletal Examination](https://learn.rheumatology.org/course/info.php?id=439) | EN; towarzystwo naukowe | Interaktywne przypadki dotyczące badania dłoni, barku i pleców; bezpłatna rejestracja | Materiał dostępny w platformie ACR; brak zgody na redystrybucję |
| [ACR — General Educator Resources](https://rheumatology.org/general-educator-resources) | EN; towarzystwo naukowe | Dalsze moduły edukacyjne dla studentów i rezydentów | Odsyłacz do platformy |
| [Pacjent.gov.pl — reumatoidalne zapalenie stawów](https://pacjent.gov.pl/print/pdf/node/472) | PL; publiczny portal informacyjny | Ćwiczenie tłumaczenia terminologii na język zrozumiały dla pacjenta | Nie zakładać licencji otwartej; linkować do źródła |
| [EULAR — edukacja i standardy](https://www.eular.org/) | EN; europejskie towarzystwo naukowe | Kontekst kompetencji i dalszego kształcenia | Odsyłacz do wydawcy |

## Zadania do pracy z filmem

1. Obejrzyj materiał EULAR i zapisz kolejność etapów wywiadu oraz badania. Nie przepisuj transkrypcji.
2. Obejrzyj demonstrację GALS. Zaznacz, które czynności są przesiewowe, a które wymagają późniejszego badania regionalnego.
3. Porównaj REMS dłoni i kolana: wskaż, jak zmienia się pozycja pacjenta i sposób podparcia.
4. W filmach Arthritis Society Canada wybierz dwa obszary i przygotuj krótką listę obserwacji możliwych do zapisania bez formułowania rozpoznania.

## Licencje i atrybucja

W tym pliku podajemy wyłącznie odsyłacze. Nie pobrano, nie osadzono i nie skopiowano cudzych filmów, fotografii, ilustracji ani transkrypcji. Dostępność publiczna nie oznacza licencji na ponowne wykorzystanie. Przed pobraniem, tłumaczeniem, montażem lub umieszczeniem w pakiecie kursowym należy sprawdzić warunki konkretnego materiału i uzyskać zgodę, jeżeli jest wymagana.

Własne elementy dydaktyczne tego zestawu: scenariusze OSCE, pytanie H5P, schemat Mermaid, SVG i XML draw.io. Nie zawierają danych pacjentów.

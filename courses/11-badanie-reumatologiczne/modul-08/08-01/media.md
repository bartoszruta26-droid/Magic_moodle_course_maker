# 8.1. Morfologia, OB, CRP – pracownia interpretacji wyników

[Spis kursu](../../course.md) · [Pytanie H5P](laboratorium.h5p) · [Plansza SVG](badanie.svg) · [Edytowalny diagram draw.io](badanie.drawio.xml) · [Źródło Mermaid](decyzja.mmd)

## Ćwiczenie w parach

Jedna osoba dostaje wyniki, druga opis badania. Przez minutę pracujcie osobno. Następnie uzgodnijcie, czego brakuje do rozpoznania i co trzeba zrobić już teraz. Dane są fikcyjne, zakresy dotyczą wyłącznie tego przykładu.

| Parametr | Wynik | Zakres laboratorium |
|---|---:|---:|
| Hemoglobina | 108 g/l | 120–160 |
| MCV | 77 fl | 80–96 |
| Leukocyty | 6,4 × 10⁹/l | 4–10 |
| Płytki | 365 × 10⁹/l | 150–400 |
| OB | 14 mm/h | 2–20 |
| CRP | 3 mg/l | poniżej 5 |

**Karta badania.** Osoba dorosła od pięciu tygodni ma poranną sztywność dłoni. W badaniu lekarz stwierdza miękki obrzęk błony maziowej obu drugich i trzecich stawów śródręczno-paliczkowych. Przyczyna pozostaje nieznana. Brak ostrego pogorszenia.

1. Przelicz Hb na g/dl. Które wyniki wymagają osobnego wyjaśnienia?
2. Czy na podstawie morfologii można przypisać niedokrwistość chorobie reumatycznej?
3. Rozwiąż pytanie H5P. Podaj dwa niezależne powody pilnego skierowania.
4. Zmień scenariusz. Dziś pojawił się nagły silny ból, gorący obrzęk kolana i gorączka. Czy wczorajsze CRP pozwala czekać na wizytę?

## Klucz dla prowadzącego

Hb wynosi 10,8 g/dl. Niska Hb i obniżone MCV wskazują na niedokrwistość mikrocytową. Sprawdź wcześniejsze wyniki, zapytaj o utratę krwi i stosowanie NLPZ. Omów z lekarzem ocenę gospodarki żelazowej, w tym ferrytyny i wysycenia transferryny. Samo MCV nie ustala przyczyny. Prawidłowe liczby leukocytów i płytek nie rozstrzygają etiologii obrzęku.

OB opisuje szybkość opadania erytrocytów, CRP jest białkiem ostrej fazy. Oba wyniki mieszczą się w podanych zakresach. Zgodnie z NICE NG100, pkt 1.1.1, o pilności decydują tu zajęcie drobnych stawów rąk oraz zajęcie więcej niż jednego stawu. Każda przesłanka wystarcza w kontekście utrzymującego się niewyjaśnionego zapalenia błony maziowej. Diagnostykę niedokrwistości prowadź równolegle. Nie czekaj na wzrost CRP ani na wynik przeciwciał. W zmienionym scenariuszu trzeba natychmiast wykluczyć zakażenie stawu w trybie ostrym.

```mermaid
flowchart TD
 A["Dorosły z obrzękiem stawów"] --> B{"Podejrzenie zakażenia stawu?"}
 B -->|Tak| C["Natychmiastowa ocena w trybie ostrym"]
 B -->|Nie| D{"Utrwalone zapalenie błony maziowej o nieznanej przyczynie?"}
 D -->|Niepewne| E["Wyjaśnij przyczynę i ustal kontrolę"]
 D -->|Tak| F{"Drobne stawy rąk lub stóp, więcej niż jeden staw lub zwłoka co najmniej 3 miesiące do zgłoszenia?"}
 F -->|Tak| G["Pilne skierowanie nawet przy prawidłowych OB i CRP"]
 F -->|Nie| H["Skierowanie do specjalisty bez czekania na badania"]
```

## Źródła i prawa do materiałów

Sprawdzono 31.12.2026. Poniższe materiały są udostępnione jako odsyłacze do wydawców. Nie potwierdzono wspólnej otwartej licencji na ich kopiowanie. W zestawie nie zamieszczono kopii ani tłumaczeń ich ilustracji i tabel.

- [Narodowe Centrum Krwi – badania laboratoryjne](https://www.gov.pl/web/nck/kompleksowe-badanie-laboratoryjne). Omów różnicę między badaniami dawcy i diagnostyką objawów.
- [NICE NG100 – zalecenia dotyczące kierowania do specjalisty](https://www.nice.org.uk/guidance/ng100/resources/rheumatoid-arthritis-in-adults-management-pdf-66141531233989#page=6).
- [Johns Hopkins Arthritis Center – objawy i wyniki badań w RZS](https://www.hopkinsarthritis.org/arthritis-info/rheumatoid-arthritis/ra-symptoms/).
- [American College of Rheumatology – RZS](https://rheumatology.org/patients/rheumatoid-arthritis). Przygotuj krótkie wyjaśnienie dla osoby badanej.

- [NHS – zakażenie stawu](https://www.nhs.uk/conditions/septic-arthritis/).
- [MSD Manual – diagnostyka niedoboru żelaza](https://www.msdmanuals.com/professional/hematology/anemias-caused-by-deficient-erythropoiesis/iron-deficiency-anemia).

## Kontrola przed zajęciami

[Instrukcja True/False](https://h5p.org/tutorial-true-false). Pakiet zawiera autorskie pytanie bez bibliotek, z nieokreśloną licencją treści (U). Wymaga H5P.TrueFalse 1.8 i zależności. Po imporcie testowym sprawdź wynik 1/1 dla „Fałsz”, 0/1 dla „Prawda”, informację zwrotną i ponowienie próby. Walidacja archiwum nie potwierdza działania na platformie.

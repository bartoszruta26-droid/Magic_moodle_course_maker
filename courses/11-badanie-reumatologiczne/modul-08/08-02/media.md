# 8.2. RF i anty-CCP – co zmienia wynik?

[Spis kursu](../../course.md) · [Poprzednie ćwiczenie](../08-01/media.md) · [Pytanie H5P](serologia.h5p) · [Plansza SVG](badanie.svg) · [Edytowalna plansza XML](badanie.drawio.xml) · [Mermaid](decyzja.mmd)

## Pracownia w parach, 10 minut

Jedna osoba interpretuje wyniki, druga decyduje o skierowaniu na podstawie badania. Zamieńcie role przy drugiej karcie. Wszystkie dane są fikcyjne. Przed odsłonięciem klucza rozwiążcie pytanie H5P.

**Karta A.** Od pięciu tygodni utrzymuje się potwierdzone klinicznie zapalenie trzech stawów śródręczno-paliczkowych bez lepszego wyjaśnienia. CRP w normie. Czy skierowanie może poczekać? Który wynik określa kategorię serologiczną?

| Badanie | Wynik | Górna granica normy (GGN) |
|---|---:|---:|
| Czynnik reumatoidalny (RF) | 12 IU/ml | 14 IU/ml |
| Przeciwciała przeciw cyklicznym cytrulinowanym peptydom (anty-CCP) | 60 U/ml | 20 U/ml |

**Karta B.** Osoba dorosła ma RF 32 IU/ml przy GGN 14 IU/ml i ujemne anty-CCP. Zgłasza ból dłoni po pracy, w badaniu nie stwierdzono obrzęku stawów. Wyjaśnij, dlaczego samo RF nie wystarcza do rozpoznania RZS. Zaproponuj, przy jakiej zmianie objawów należy wrócić wcześniej.

## Klucz prowadzącego

W kryteriach ACR/EULAR 2010 najpierw sprawdź obecność klinicznego zapalenia błony maziowej co najmniej jednego stawu i wyklucz lepsze wyjaśnienie. Wartości porównuj z GGN właściwą dla konkretnej metody. Anty-CCP jest oznaczeniem przeciwciał z grupy ACPA.

| Wynik względem GGN | Kategoria | Punkty w domenie serologii |
|---|---|---:|
| RF i ACPA nie przekraczają swoich GGN | Ujemna | 0 |
| Najwyższa krotność przekracza 1 i wynosi maksymalnie 3 | Nisko dodatnia | 2 |
| Co najmniej jedna krotność przekracza 3 | Wysoko dodatnia | 3 |

**A.** RF jest ujemny. Anty-CCP wynosi 60 ÷ 20 = 3 GGN, czyli 2 punkty. Przy 61 U/ml i tej samej GGN byłyby 3 punkty. Nie dodawaj punktów za oba przeciwciała. Klasyfikacja uwzględnia też stawy, czas objawów i wskaźniki ostrej fazy. Skierowanie jest pilne ze względu na utrwalone zapalenie kilku drobnych stawów rąk. Nawet przy dwóch ujemnych oznaczeniach i prawidłowym CRP nie czekaj na powtórne badanie ani upływ sześciu tygodni.

**B.** RF może występować również w innych chorobach. Bez potwierdzonego zapalenia stawu nie rozpoczynaj tu punktacji. Zbierz wywiad o sztywności porannej, epizodach obrzęku i ograniczeniu funkcji. Ustal kontrolę i wcześniejszą ocenę w razie pojawienia się obrzęku. Ujemne anty-CCP nie wyklucza RZS.

**Ocena.** Po jednym punkcie za dobór GGN, właściwe potraktowanie równości z progiem, brak sumowania, pilne skierowanie w A i odstąpienie od klasyfikacji w B.

```mermaid
flowchart TD
 A["Podejrzenie RZS u dorosłego"] --> B{"Utrzymujące się niewyjaśnione zapalenie błony maziowej?"}
 B -->|Tak| C["Skieruj bez czekania na serologię"]
 B -->|Nie| D["Oceń inne przyczyny i ustal kontrolę"]
 C --> E{"Drobne stawy rąk lub stóp, więcej niż jeden staw lub zwłoka co najmniej 3 miesiące do zgłoszenia?"}
 E -->|Tak| F["Pilne skierowanie także przy ujemnym RF i anty-CCP"]
 E -->|Nie| G["Konsultacja specjalistyczna"]
 D -->|Nowy obrzęk| B
```

## Źródła i prawa do materiałów

Sprawdzono 31.12.2026. Odnośniki prowadzą do wydawców. Nie potwierdzono otwartej licencji na reprodukcję wszystkich materiałów. Ćwiczenie i plansze opracowano samodzielnie, bez kopiowania grafik i tabel wydawców.

- [Gov.pl – polski materiał o rozpoznawaniu RZS, s. 16](https://www.gov.pl/attachment/1d97bf67-9269-41b0-ae9a-721e4b91b6b6#page=16) – terminologia RF i anty-CCP.
- [ACR/EULAR – kryteria klasyfikacyjne z 2010 r.](https://ard.bmj.com/content/69/9/1580) – progi i warunki stosowania.
- [NICE NG100 – algorytm kierowania](https://www.nice.org.uk/guidance/ng100/resources/rheumatoid-arthritis-referral-diagnosis-and-investigations-algorithm-pdf-4903174909#page=1) – pilność niezależnie od serologii.
- [Johns Hopkins Arthritis Center – dodatni RF w innych chorobach](https://www.hopkinsarthritis.org/ask-the-expert/psoriatic-spondylitis-with-positive-rf/) – przykład do karty B.
- [American College of Rheumatology – materiał dla pacjentów](https://rheumatology.org/patients/rheumatoid-arthritis) – przygotuj dwuzdaniowe wyjaśnienie roli badania stawów.

## Kontrola H5P

Pakiet zawiera jedno pytanie po polsku. Wymaga zainstalowanej biblioteki [H5P.TrueFalse 1.8 i jej zależności](https://github.com/h5p/h5p-true-false/blob/master/library.json). Licencja MIT odnosi się do kodu biblioteki. Pakiet nie zawiera kodu, licencja treści pozostaje nieokreślona (U). Po imporcie testowym sprawdź 1/1 za „Fałsz”, 0/1 za „Prawda”, informację zwrotną i ponowienie próby. Kontrola struktury nie obejmuje działania na platformie.

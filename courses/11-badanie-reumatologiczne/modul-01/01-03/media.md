# 1.3. Immunologia kliniczna i autoimmunizacja — jak czytać wynik ANA?

[Spis kursu](../../course.md) · [Powrót do badania klinicznego](../../1_1_cele_zakres_metodologia.md)

**Cel na 15 minut.** Uczestnik odczytuje miano przeciwciał przeciwjądrowych (ANA), odróżnia wykrycie autoprzeciwciał od rozpoznania choroby i wyjaśnia pacjentce, jakich informacji jeszcze potrzebuje lekarz.

## 1. Od przeciwciała do wyniku

Przeciwciało rozpoznaje określoną strukturę antygenu. Gdy wiąże składnik własnego organizmu, mówimy o autoprzeciwciele. Wykrywalna autoreaktywność może występować u osób bez objawów choroby. ANA obejmują różne swoistości. Wynik dodatni sam nie wskazuje, które narządy są zajęte ani czy doszło do uszkodzenia tkanek.

W immunofluorescencji pośredniej (IIF) na komórkach HEp-2 ocenia się wzór świecenia i reakcję w rozcieńczeniach surowicy. Dla pojedynczego wzoru mianem końcowym jest największe rozcieńczenie, w którym reakcja spełnia jeszcze kryterium dodatniego odczytu. Metodę, wzór i wartości odniesienia odczytaj z raportu danego laboratorium. Wyniku innej metody wyrażonego w jednostkach nie przeliczaj samodzielnie na miano IIF.

![Rozcieńczenia 1:40, 1:80 i 1:160 dodatnie, 1:320 ujemne](ana.svg)

**Ćwiczenie w parach.** Zasłoń podpis u dołu grafiki. Jedna osoba wskazuje ostatni dodatni odczyt, druga tłumaczy, dlaczego 1:320 nie jest odpowiedzią. Następnie przyjmijcie, że przy 1:320 reakcja też jest dodatnia i brakuje kolejnych oznaczeń. Co można powiedzieć?

**Klucz.** Na ilustracji miano wynosi 1:160. W zmienionym wariancie wiadomo jedynie, że wynosi co najmniej 1:320. Nie ustalono końca reakcji. Sekwencja jest fikcyjna i nie ustanawia uniwersalnego progu dodatniości. Mianownik nie jest odsetkiem ryzyka ani skalą ciężkości choroby.

## 2. Rozmowa z pacjentką

Fikcyjna pacjentka, 36 lat, przynosi dodatni wynik ANA 1:160. Nie zgłasza bólu stawów. Pyta, czy ma toczeń. Nie znamy wskazania do badania.

| Etap | Pytanie lub zadanie | Uzasadnienie |
|---|---|---|
| Powód oznaczenia | „Co skłoniło lekarza do zlecenia badania?” | Inaczej ocenia się wynik przypadkowy, inaczej uzyskany podczas wyjaśniania konkretnych objawów. |
| Weryfikacja | Odczytaj datę, metodę, miano, wzór i komentarz laboratorium. | Sam zapis liczbowy pomija część informacji. Brak wzoru w opisie przypadku oznacza brak danych. |
| Kontekst | Zapytaj o obrzęki stawów, zmiany skórne po słońcu, owrzodzenia jamy ustnej, leki i niedawne infekcje. | Poszczególne objawy mają wiele przyczyn. Lekarz zestawia je z badaniem i pozostałymi wynikami. |
| Plan | Poproś pacjentkę o powtórzenie, co ustalono i kto oceni wynik. | Sprawdzasz, czy pacjentka nie wychodzi z przekonaniem o pewnym rozpoznaniu. |

**Przykładowa odpowiedź.** „W badaniu wykryto przeciwciała, które mogą występować także u zdrowych osób. Ten wynik sam nie potwierdza tocznia. Chciałabym ustalić, dlaczego wykonano badanie i jakie miała Pani dolegliwości. Lekarz oceni te informacje razem z wynikiem i zdecyduje o kolejnych krokach”.

[Edytowalny plan rozmowy w draw.io](ana.drawio.xml) · [Źródło diagramu Mermaid](ana.mmd)

```mermaid
flowchart TD
 A["Dodatni wynik ANA"] --> B["Ustal wskazanie i sprawdź raport laboratorium"]
 B --> C{"Czy dostępne są wywiad i badanie?"}
 C -->|Nie| D["Uzupełnij dane kliniczne"]
 D --> E["Oceń objawy i możliwe inne przyczyny"]
 C -->|Tak| E
 E --> F{"Czy obraz sugeruje układową chorobę autoimmunizacyjną?"}
 F -->|Tak| G["Lekarz dobiera celowane badania i pilność konsultacji"]
 F -->|Nie| H["Wyjaśnij ograniczenia wyniku i uzgodnij obserwację"]
```

Schemat dotyczy rozmowy planowej. Pilność postępowania zależy od stanu pacjenta. Student dokumentuje obserwacje i przekazuje je opiekunowi. Nie ustala rozpoznania ani leczenia na podstawie miana.

## 3. Samokontrola

[Ćwiczenie ANA w formacie H5P](ana.h5p) zawiera jedno pytanie z czterema odpowiedziami i osobnymi komentarzami. Po wyborze odpowiedzi uczestnik uzasadnia, dlaczego brak bólu stawów nie rozstrzyga sprawy. Za poprawne wykonanie zadania ustnego uznaj wskazanie ograniczenia wyniku, jednego brakującego elementu wywiadu i kolejnego kroku.

**Status techniczny.** Pakiet treści wymaga H5P.MultiChoice 1.16 wraz z zależnościami po stronie odtwarzacza. Sprawdzono integralność archiwum, oba pliki JSON, zgodność nazwy biblioteki, jeden klucz i cztery komentarze. Grafika jest oddzielną pomocą. Nie wykonano testu importu i odtwarzania. Przed użyciem ocenianym sprawdź wynik 0/1 po błędzie, komentarz, ponowienie i 1/1 po poprawnej odpowiedzi. Pole licencji H5P ma wartość U (nieokreślona).

## Źródła i prawa do materiałów

| Materiał | Pochodzenie, język i zadanie |
|---|---|
| [ANA — badanie na obecność przeciwciał przeciwjądrowych](https://www.mp.pl/pacjent/objawy/354380%2Cana-badanie-na-obecnosc-przeciwcial-przeciwjadrowych) | Medycyna Praktyczna, PL. Ułóż wyjaśnienie pojęcia autoprzeciwciała dla pacjenta. |
| [Lupus Blood Tests](https://www.hopkinslupus.org/lupus-tests/lupus-blood-tests/) | Johns Hopkins Lupus Center, USA, EN. Porównaj znaczenie ANA i przeciwciał anty-dsDNA. |
| [Antinuclear Antibodies](https://rheumatology.org/patients/antinuclear-antibodies-ana) | American College of Rheumatology, USA, EN. Znajdź dwa powody, dla których dodatnie ANA wymagają kontekstu. |
| [Assessment of antinuclear antibodies](https://pmc.ncbi.nlm.nih.gov/articles/PMC8047791/) | Chorwackie towarzystwo biochemii medycznej i medycyny laboratoryjnej, 2021, EN. Sprawdź zasadę oznaczania miana końcowego IIF. |
| [Antibody.svg](https://commons.wikimedia.org/wiki/File:Antibody.svg) | Fvasconcellos, Wikimedia Commons, EN. Wskaż miejsca wiązania antygenu. To ogólny model przeciwciała, a nie obraz ANA w mikroskopie. |

Karta Antibody.svg potwierdza przekazanie grafiki do domeny publicznej. Pozostałe źródła są udostępnione wyłącznie przez odnośniki do wydawców lub repozytorium. Nie przyjęto uprawnień do przedruku ich treści. Schematy, pytanie i przypadek przygotowano na potrzeby kursu bez kopiowania cudzych ilustracji.

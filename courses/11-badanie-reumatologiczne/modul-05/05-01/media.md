# 5.1. Odcinek szyjny — kiedy odstąpić od prób ruchowych?

[Spis kursu](../../course.md) · [Czerwone flagi](../../2_6_objawy_ogolnoustrojowe_i_czerwone_flagi.md) · [REMS](../../3_5_rems.md) · [Dokumentacja](../../3_6_dokumentacja.md)

## Zadanie przed obejrzeniem planszy

Rozwiąż [zadanie H5P](szyja.h5p). Następnie zapisz, które informacje o funkcji dłoni i chodzie zmieniłyby Twoją decyzję, nawet gdyby osoba badana nie zgłaszała bólu szyi.

## Symulacja w parach — 10 minut

Przypadek jest fikcyjny. Pracujcie słownie, bez wykonywania prób na partnerze. Celem jest rozpoznanie sytuacji wymagającej pilnego przekazania lekarzowi.

**0–2 minuty.** Osoba odgrywająca rolę pacjenta mówi „Od dawna mam reumatoidalne zapalenie stawów. Ostatnio znów gorzej radzę sobie z guzikami”. Badający pyta, co zmieniło się względem wcześniejszej sprawności, kiedy wystąpiła zmiana i czy dotyczy obu rąk. Ustala, czy główną przeszkodą jest ból palców, utrata siły, zaburzenie czucia czy trudność precyzyjnego kierowania ruchem.

**2–4 minuty.** Rozmówca ujawnia, że od kilku dni wypuszcza z rąk przedmioty mimo niezmienionego bólu palców. Zapytany o poruszanie się podaje, że ostatnio podpiera się o ściany. Nie zgłasza bólu szyi. Badający sprawdza tempo pogorszenia, obecność osłabienia kończyn, parestezji, upadków i nowych zaburzeń kontroli oddawania moczu lub stolca. Nie prosi o demonstrację chodu bez podparcia.

**4–6 minut.** Uczestnik wyjaśnia decyzję. W RZS uszkodzenia struktur stabilizujących odcinek szyjny mogą zagrozić rdzeniowi. Nowe problemy z precyzją ruchów obu rąk i chodem wymagają rozważenia mielopatii. Samo zapalenie stawów dłoni nie tłumaczy dobrze równoczesnej zmiany chodu. Nie trzeba czekać na komplet objawów. Brak bólu szyi nie wystarcza do wykluczenia problemu.

**6–8 minut.** Wstrzymaj badanie ruchomości szyi, manipulacje i próby prowokacyjne. Zabezpiecz przed upadkiem. Niezwłocznie powiadom opiekuna klinicznego i zapewnij pilną ocenę lekarską. NICE NG100, zalecenie 1.10.5, wskazuje na potrzebę pilnego rezonansu magnetycznego i konsultacji chirurgicznej przy objawach sugerujących mielopatię szyjną u dorosłego z RZS. Nie odkładaj przekazania do planowej wizyty rehabilitacyjnej. Przy nagłym niedowładzie lub gwałtownym pogorszeniu uruchom pomoc ratunkową, poza placówką 112 lub 999.

**8–10 minut.** Przekaż sprawę w trzech zdaniach. „U osoby z RZS od kilku dni pojawiły się niezręczność obu dłoni i chwiejność chodu. Nie zgłasza bólu szyi, ale obawiam się zaburzenia funkcji rdzenia. Odstąpiłem od prób ruchowych i proszę o pilną ocenę lekarską”. Potwierdź, kto przejął zgłoszenie. Dokumentuj osobno objawy z wywiadu i obserwacje, bez wpisywania wyników niewykonanych testów.

## Omówienie

![Objawy alarmowe i dalsze kroki w RZS](badanie.svg)

[Edytowalna plansza draw.io](badanie.drawio.xml) · [Mermaid](decyzja.mmd)

```mermaid
flowchart TD
 A["RZS przed badaniem szyi"] --> B{"Nagły niedowład lub gwałtowne pogorszenie?"}
 B -->|Tak| C["Przerwij badanie i wezwij pomoc ratunkową"]
 B -->|Nie| D{"Objawy sugerują mielopatię?"}
 D -->|Tak| E["Bez prowokacji ruchowej. Pilna ocena lekarska"]
 E --> F["Pilny MRI i konsultacja chirurgiczna"]
 D -->|Niepewne| G["Wstrzymaj próby i skonsultuj z opiekunem"]
 D -->|Nie| H["Sprawdź inne przeciwwskazania i zgodę"]
 H --> I{"Czy badanie jest bezpieczne?"}
 I -->|Nie| G
 I -->|Tak| J["Ocena pod nadzorem w tolerowanym zakresie"]
```

**Wariant porównawczy.** Guziki sprawiają trudność od lat, wyłącznie w dniach bolesnego obrzęku palców. Chód i czucie pozostają bez zmian. Taki opis kieruje uwagę na dłonie, ale przed badaniem szyi nadal sprawdź inne objawy neurologiczne, niedawny uraz, znaną niestabilność i zalecenia prowadzącego. Brak jednej czerwonej flagi nie jest zgodą na manipulację.

**Ocena.** Przyznaj po jednym punkcie za ustalenie stanu wyjściowego, pytanie o chód, ocenę dynamiki, odstąpienie od prowokacji i skuteczne przekazanie. Wymuszenie ruchu szyi lub odroczenie pomocy w pierwszym scenariuszu wymaga zatrzymania i powtórzenia ćwiczenia niezależnie od punktacji.

## Źródła i prawa do materiałów

Karty źródłowe sprawdzono 29 grudnia 2026 r. Linki prowadzą do oryginałów. Nie kopiowano materiałów zewnętrznych. Dla źródeł poza animacją nie potwierdzono otwartej licencji na reprodukcję.

| Źródło | Zadanie |
|---|---|
| [Pacjent.gov.pl, PL — kwestionariusz RZS](https://www.pacjent.gov.pl/sites/default/files/2019-09/kwestionariusz_rzs.pdf) | Porównaj pytanie o zaciśnięcie pięści z pytaniem o nową utratę precyzji. Kwestionariusz nie służy wykluczaniu mielopatii. |
| [American College of Rheumatology, EN — RZS](https://rheumatology.org/patients/rheumatoid-arthritis) | Wyjaśnij, dlaczego dotychczasowe trudności z dłońmi mogą utrudnić zauważenie nowego problemu. |
| [Johns Hopkins Medicine, EN — Cervical Myelopathy](https://www.hopkinsmedicine.org/health/conditions-and-diseases/cervical-myelopathy/) | Wypisz po jednym objawie dotyczącym dłoni i równowagi. |
| [NICE NG100, EN — 1.10.5](https://www.nice.org.uk/guidance/ng100/resources/rheumatoid-arthritis-inadultsmanagement-pdf-66141531233989#page=29) | Wskaż dwie pilne czynności zespołu lekarskiego. |
| [Anatomography — animacja kręgów szyjnych](https://commons.wikimedia.org/wiki/File:Cervical_vertebrae_animation.gif) | Zlokalizuj górny odcinek szyjny. Obrót modelu nie ilustruje bezpiecznego zakresu ruchu. BodyParts3D, © The Database Center for Life Science, [CC BY-SA 2.1 Japan](https://creativecommons.org/licenses/by-sa/2.1/jp/deed.en). Przy adaptacji podaj autorstwo, licencję i zmiany oraz zachowaj zgodną licencję. |

## Kontrola H5P dla prowadzącego

Pakiet treści wymaga zainstalowanej biblioteki [H5P.TrueFalse 1.8](https://github.com/h5p/h5p-true-false) z zależnościami. Sprawdzono strukturę ZIP, JSON i pola zadania. Test importu i odtwarzania pozostaje do wykonania. Po imporcie „Fałsz” powinno dać 1/1, „Prawda” 0/1 i informację o potrzebie przerwania prób. Sprawdź ponowienie i odczyt komunikatów.

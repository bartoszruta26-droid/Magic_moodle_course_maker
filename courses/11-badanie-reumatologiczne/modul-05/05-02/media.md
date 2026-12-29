# 5.2. Odcinek piersiowy — czy brak upadku wyklucza złamanie kręgu?

[Spis treści](../../course.md) · [Czerwone flagi](../../2_6_objawy_ogolnoustrojowe_i_czerwone_flagi.md) · [REMS](../../3_5_rems.md) · [Dokumentacja](../../3_6_dokumentacja.md)

## Zadanie przed zajęciami

Rozwiąż [pytanie H5P](piersiowy.h5p). Zapisz, które dane z wywiadu wpłynęły na decyzję o próbie ruchowej. Następnie obejrzyj animację wymienioną poniżej i wskaż odcinek między podstawą szyi a przejściem piersiowo-lędźwiowym.

## Symulacja w parach — 9 minut

Wszystkie dane są fikcyjne. Jedna osoba prowadzi wywiad, druga udziela odpowiedzi etapami. Nie wykonujcie prób obciążeniowych ani manipulacji na partnerze.

**0–2 minuty.** „Zabolało mnie pomiędzy łopatkami, gdy podnosiłam torbę. Chyba naciągnęłam mięsień”. Ustal czas początku, lokalizację, zmianę nasilenia i stan w spoczynku. Zapytaj o ból w klatce piersiowej, duszność, zasłabnięcie, nowe zaburzenia czucia, siły nóg, chodu i kontroli oddawania moczu lub stolca. Nie proś o demonstrację chodu w celu potwierdzenia osłabienia.

**2–4 minuty.** Rozmówczyni ujawnia, że ma 68 lat. Ból wystąpił nagle wczoraj, jest miejscowy, nasila się przy obracaniu w łóżku i utrudnia siadanie. Bez upadku, duszności, bólu w klatce piersiowej i zgłaszanych zaburzeń neurologicznych. Dopytaj o osteoporozę, wcześniejsze złamania, leczenie glikokortykosteroidami, gorączkę, zakażenia i chorobę nowotworową.

**4–6 minut.** Rozmówczyni podaje rozpoznaną osteoporozę, wcześniejsze złamanie dalszego końca kości promieniowej po upadku z własnej wysokości oraz osiem miesięcy stosowania prednizonu z powodu choroby zapalnej. Zdecyduj, czy wykonać zgięcie tułowia przeciw oporowi.

**6–8 minut.** Przekaż opiekunowi najważniejsze informacje. „Od wczoraj nagły ból w odcinku piersiowym po niewielkim obciążeniu. Osteoporoza, przebyte złamanie niskoenergetyczne i przewlekłe leczenie prednizonem zwiększają podejrzenie złamania kręgu. W wywiadzie bez nowych zaburzeń neurologicznych. Odstępuję od prób prowokacyjnych i proszę o pilną ocenę lekarską jeszcze dziś”. Ustal, kto przejął zgłoszenie i jak zapewnić bezpieczny transport.

**8–9 minut.** Zmień jeden fakt. Rozmówczyni zgłasza nagłe osłabienie obu nóg i niemożność oddania moczu. Uruchom pomoc ratunkową, poza placówką 112 lub 999. Nie pionizuj i nie wymuszaj zmiany pozycji. Przekaż godzinę początku nowych objawów. Nie czekaj na planowe badanie obrazowe.

## Klucz i informacja zwrotna

Przewlekłe stosowanie glikokortykosteroidów może zmniejszać wytrzymałość kości. Osłabiony trzon kręgu może ulec złamaniu kompresyjnemu przy niewielkim obciążeniu. Ból zależny od ruchu bywa także mięśniowy. Sama zależność od ruchu nie rozstrzyga przyczyny. Brak zgłaszanych objawów neurologicznych nie wyklucza złamania i nie jest równoważny z prawidłowym badaniem neurologicznym.

Nie odtwarzaj mechanizmu przez podnoszenie torby, forsowne zgięcie, sprężynowanie ani manipulację. O wyborze obrazowania decyduje lekarz. Pomiar gęstości mineralnej kości służy innemu celowi niż diagnostyka świeżego urazu. Nie doradzaj samodzielnego odstawienia prednizonu.

**Ocena dydaktyczna.** Po jednym punkcie za ustalenie mechanizmu i czasu, pytania o zagrożenia, wywiad o złamaniach i lekach, przerwanie prób oraz właściwą eskalację po zmianie scenariusza. Jeśli uczestnik kontynuuje próby mimo nagłego niedowładu, zatrzymaj scenę. Poproś o powtórzenie pierwszych dwóch działań i wskazanie informacji dla dyspozytora.

![Decyzja o przerwaniu badania odcinka piersiowego](badanie.svg)

[Plansza do edycji w draw.io](badanie.drawio.xml) · [Źródło Mermaid](decyzja.mmd)

```mermaid
flowchart TD
 A["Nowy ból odcinka piersiowego"] --> B{"Nagły niedowład, zaburzenia zwieraczy lub ciężka duszność?"}
 B -->|Tak| C["Przerwij badanie i wezwij pomoc ratunkową"]
 B -->|Nie| D{"Podejrzenie złamania po niewielkim obciążeniu?"}
 D -->|Tak| E["Bez prób prowokacyjnych. Pilna ocena lekarska"]
 D -->|Nie| F{"Inne sygnały alarmowe lub niepewność?"}
 F -->|Tak| E
 F -->|Nie| G["Zgoda i ocena pod nadzorem w tolerowanym zakresie"]
 G --> H{"Nowe niepokojące objawy?"}
 H -->|Tak| B
 H -->|Nie| I["Zapisz wynik i ograniczenia"]
```

## Źródła i prawa do materiałów

Karty źródłowe sprawdzono 29 grudnia 2026 r. Podano odsyłacze do oryginałów. Poza animacją nie potwierdzono otwartej licencji na reprodukcję. Nie kopiowano materiałów zewnętrznych do pakietu.

| Publikacja | Zadanie |
|---|---|
| [Pacjent.gov.pl — osteoporoza, PL](https://pacjent.gov.pl/print/pdf/node/446#page=2) | Wyjaśnij, dlaczego przebieg bez wcześniejszych dolegliwości nie oznacza prawidłowej wytrzymałości kości. |
| [American College of Rheumatology — Glucocorticoid-Induced Osteoporosis, EN](https://rheumatology.org/patients/glucocorticoid-induced-osteoporosis) | Ułóż pytanie o nazwę leku, dawkę i czas przyjmowania. |
| [Johns Hopkins Medicine — Compression Fractures, EN](https://www.hopkinsmedicine.org/health/conditions-and-diseases/compression-fractures) | Wskaż, której części kręgu dotyczy zapadanie w złamaniu kompresyjnym. |
| [American College of Radiology — Thoracic Back Pain, wariant 4, EN](https://acsearch.acr.org/list/TopicNarrativePdf?topicId=339#page=10) | Porównaj czynniki ryzyka z opisem symulacji. |
| [NHS — objawy neurologiczne wymagające natychmiastowej pomocy, EN](https://www.nhs.uk/conditions/sciatica/) | Odszukaj sygnały dotyczące obu nóg i pęcherza. Źródło omawia rwę kulszową, nie służy tu do lokalizacji uszkodzenia. |
| [Anatomography — obrót modelu kręgów piersiowych, bez narracji](https://commons.wikimedia.org/wiki/File:Thoracic_vertebrae_animation.gif) | Odróżnij trzon od wyrostka kolczystego. Obrót modelu nie ilustruje ruchomości badanego. BodyParts3D, © The Database Center for Life Science, [CC BY-SA 2.1 Japan](https://creativecommons.org/licenses/by-sa/2.1/jp/deed.en). Przy adaptacji podaj autorstwo, licencję i zmiany oraz zachowaj zgodną licencję. |

## Kontrola techniczna dla prowadzącego

Pakiet zawiera treść i wymaga zainstalowanej biblioteki [H5P.TrueFalse 1.8](https://github.com/h5p/h5p-true-false) z zależnościami. Sprawdzono ZIP, oba pliki JSON i nazwy pól względem specyfikacji biblioteki. Import i odtwarzanie wymagają testu na platformie docelowej. Oczekiwane wyniki to 1/1 za „Fałsz” oraz 0/1 za „Prawda”. Sprawdź również komunikaty i ponowienie próby.

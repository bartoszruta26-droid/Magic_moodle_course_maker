# 8.9. Monitorowanie skuteczności leczenia

**Status:** szkic wprowadzający. Materiał do ćwiczenia odczytu dokumentacji po zmianie leczenia. Nie zastępuje konsultacji, nie wyznacza indywidualnych celów i nie zawiera instrukcji modyfikowania dawek.

## 1. Co ma się zmienić i skąd będziemy to wiedzieć?

Po lekcji uczestnik potrafi nazwać cel, odróżnić korzyść od bezpieczeństwa, dopasować pomiar do czasu obserwacji i zapisać pytanie, gdy pomiary i funkcjonowanie nie są zgodne. Punkt odniesienia to faktyczny stan przed zmianą, a nie poprzednia obietnica poprawy. Przed porównaniem sprawdź, czy kolejne wyniki dotyczą tego samego wskaźnika i odpowiadają na to samo pytanie.

| Pole w karcie | Co zapisujemy? | Błąd do wychwycenia |
|---|---|---|
| Cel | Zmiana planowana przez zespół i osobę, z przypisanym wskaźnikiem lub opisem funkcjonowania | „Poprawa ogólna” bez ustalenia, co miałoby ją potwierdzić |
| Warunki i czas | Data decyzji, faktycznego rozpoczęcia oraz zakres, którego dotyczy pomiar | Przypisanie wartości sprzed zmiany do efektu nowego leczenia |
| Bezpieczeństwo | Odrębne obserwacje niepożądane i plan przekazania ich zespołowi | Pominięcie zgłoszonych problemów dlatego, że wynik docelowy się poprawił |
| Braki | Źródło i zakres niepewności, np. nieznana data rozpoczęcia | Wpisanie „brak problemów” przy braku obserwacji |

```mermaid
flowchart TD
    A["Ustal cel i stan przed zmianą"] --> B["Sprawdź datę i warunki obserwacji"]
    B --> C["Oceń korzyść i bezpieczeństwo osobno"]
    C --> D{"Czy dostępne dane wystarczają do porównania?"}
    D -->|Tak| E["Zapisz wniosek w granicach dowodów"]
    D -->|Nie| F["Nazwij niewiadomą i przekaż pytanie zespołowi"]
```

**Wersja tekstowa:** odczytaj cel i stan wyjściowy, ustal czas oraz warunki uzyskania danych. Rozdziel korzyść od bezpieczeństwa. Jeżeli dane nie wystarczają, odnotuj niewiadomą i skieruj pytanie do zespołu prowadzącego.

## 2. Dwa sposoby czytania wyniku

- **Pierwotna niedoczynność tarczycy u dorosłych:** NICE NG145 omawia TSH w monitorowaniu po rozpoczęciu lewotyroksyny i wskazuje możliwość oceny FT4 wraz z TSH, gdy objawy utrzymują się [1]. W ćwiczeniu nie utożsamiaj prawidłowej liczby z ustąpieniem wszystkich dolegliwości. Nie przenoś tej zasady automatycznie na zaburzenia pochodzenia przysadkowego, ciążę lub dzieci.
- **Monitorowanie glikemii:** ADA odróżnia A1c od informacji uzyskiwanej z ciągłego monitorowania glukozy (CGM), w tym czasu poniżej zakresu [2]. Nawet przy korzystnym A1c zgłoszony problem bezpieczeństwa wymaga odrębnego odnotowania i przekazania zespołowi. Nie stawiaj rozpoznania z ćwiczeniowych wpisów ani nie zmieniaj planu leczenia.

Są to źródła odpowiednio z Anglii i USA; nie ustanawiają zakresu kompetencji w Polsce. Dalsza ocena, zlecenia i decyzje należą do właściwego zespołu.

## 3. Warsztat: odczytaj kontrolę, nie zmieniaj planu

W [karcie celu i obserwacji](materialy/8_9_karta_celu_i_obserwacji.csv) wypisz osobno: *co wiemy*, *czego brakuje* i *co trzeba przekazać*. W MO2 nie wykreślaj objawów dlatego, że jeden wynik mieści się w przedziale odniesienia. W MO4 nie oceniaj skuteczności tylko na podstawie terminu wizyty. Jeżeli dane wykraczają poza odpowiedzialność uczestnika, celem jest odpowiednie przekazanie, a nie samodzielna korekta terapii.

[Bank GIFT dla prowadzącego](question-bank/8_9.gift).

## 4. Po operacji tarczycy: bezpieczeństwo przytarczyc to oddzielne pytanie

Zapis „zabieg wykonany zgodnie z planem” nie odpowiada na pytanie o bezpieczeństwo po zabiegu. W ćwiczeniu prowadzimy dwa oddzielne wątki: **wynik leczenia choroby, która była powodem operacji**, i **ocenę funkcji przytarczyc oraz gospodarki wapniowej**. Bez rozdzielenia tych wątków prawidłowy opis zabiegu może przesłonić brak obserwacji w okresie pooperacyjnym.

Wytyczne międzynarodowego warsztatu [3] omawiają wczesny pomiar PTH po całkowitej tyreoidektomii w odniesieniu do ryzyka późniejszej, trwałej niedoczynności przytarczyc. Odczyt takiego wyniku wymaga czasu oznaczenia względem operacji i zakresu pytania. To nie jest samodzielna decyzja o dotychczasowym przebiegu, przyczynie dolegliwości ani gotowości do wypisu. Z kolei wytyczne ESE z 2025 r. [4] rozróżniają wczesne zaburzenie pooperacyjne i utrzymywanie się niedoczynności przytarczyc ponad 12 miesięcy. Próg czasu dotyczy klasyfikacji przewlekłości u dorosłych, a nie odraczania oceny nowych problemów.

| Przykład fikcyjny | Czego nie rozstrzyga wpis? | Co odnotować lub przekazać? |
| --- | --- | --- |
| PO1. W wypisie opisano wynik zabiegu, bez informacji o oznaczeniach i objawach. | Brak wpisu nie potwierdza prawidłowego przebiegu gospodarki wapniowej. | Oddziel wynik operacji od brakującego opisu bezpieczeństwa. |
| PO2. W teczce jest PTH, ale nie ma daty ani godziny pobrania. | Nie można ustalić, czy to wynik przedoperacyjny, wczesny czy późniejszy. | Zapisz brak czasu i zweryfikuj źródło dokumentu bez dopowiadania daty. |
| PO3. W starej notatce jest wynik wapnia, a dziś pojawiły się nowe dolegliwości. | Wczorajszy wynik nie opisuje stanu dzisiejszego ani przyczyny objawu. | Przekaż nowe objawy zespołowi zgodnie z procedurą placówki; nie czekaj na planową kontrolę tylko dlatego, że istnieje starszy wynik. |
| PO4. Wczesny wpis opisuje niedoczynność przytarczyc po zabiegu i zostaje automatycznie skopiowany do pola „przewlekła”. | Sam wczesny wpis nie dowodzi utrzymywania się zaburzenia przez wymagany czas. | Oddziel obserwację wczesną, okres potwierdzonego utrzymywania się zmian i rozpoznanie zespołu. |

W [karcie kontroli po zabiegu](materialy/8_9_karta_kontroli_po_zabiegu.csv) wpisz dla każdego przypadku: pytanie kliniczne, czas i źródło, granicę wniosku oraz informację do przekazania. Wariant bez pliku: wypowiedz te cztery pola dla PO2 i PO3. Jest to ćwiczenie z dokumentacji osoby dorosłej, nie algorytm diagnostyczny, instrukcja wypisu ani zalecenie samodzielnego doboru badań i leczenia.

## 5. A1c i GMI: porównaj źródło oraz okres, nie same procenty

A1c pochodzi z oznaczenia hemoglobiny glikowanej. GMI (wskaźnik zarządzania glikemią) oblicza się z danych sensora glukozy i nie jest wynikiem pomiaru A1c. Można je zestawiać jako uzupełniające informacje, ale nie przepisywać jednej liczby w miejsce drugiej ani używać GMI jako laboratoryjnego A1c do rozpoznania. ADA [2, tab. 6.2] opisuje czas i kompletność danych CGM przy odczycie wskaźników. Dla analizy wzorców podaje 14 dni i co najmniej 70% danych czynnych; nie jest to gwarancja reprezentatywności, gdy np. przerwy dotyczą głównie nocy.

Przy rozbieżności najpierw ustal datę pobrania krwi, przedział pokryty raportem CGM, odsetek dostępnych danych oraz ewentualne skupienie przerw w konkretnej porze. Jeżeli w dokumentacji są okoliczności mogące wpłynąć na A1c lub wiarygodność pomiaru sensorem, wpisz je jako informację do przekazania zespołowi, nie samodzielne rozpoznanie. Wytyczne ADA stanowią amerykański punkt odniesienia do nauki odczytu, nie procedurę zlecania badań w Polsce.

| Scena fikcyjna | Czego nie rozstrzyga zestawienie? | Następny krok w dokumentacji |
| --- | --- | --- |
| AG1. Raport CGM powstał w całości po pobraniu krwi na A1c. | Różnica nie jest porównaniem pomiarów obejmujących ten sam czas. | Wpisz datę A1c i oba końce przedziału CGM. |
| AG2. Raport podaje 75% danych, ale przerwy wypadają głównie nocą. | Sam odsetek nie potwierdza pełnego obrazu nocy. | Zapisz zarówno udział danych, jak i rozkład braków. |
| AG3. W karcie widnieje wartość procentowa bez opisu; dokument zawiera raport CGM i osobny wynik z laboratorium. | Sam zapis procentowy nie identyfikuje pochodzenia liczby. | Sprawdź etykietę i dokument źródłowy, nie przepisuj wartości jako A1c. |
| AG4. Opisane okresy częściowo się pokrywają, ale GMI i A1c nadal się różnią. | Rozbieżność nie rozstrzyga sama, który pomiar jest błędny ani jaka jest jej przyczyna. | Zachowaj obydwa wyniki z kontekstem i przekaż pytanie zespołowi. |

W [karcie A1c i GMI (CSV)](materialy/8_9_karta_a1c_i_gmi.csv) lub w notatce zapisz osobno: źródło liczby, okres, pokrycie danych oraz granicę wniosku. Zestaw AG1 i AG2: w pierwszym przypadku problemem jest porównanie okresów, w drugim zestaw może obejmować właściwy okres, ale nie zbierać danych równomiernie. Żaden przypadek nie wymaga zmiany leczenia ani wyznaczenia zakresu glikemii.

## 6. Korzyść, funkcjonowanie i bezpieczeństwo w jednym raporcie

Wynik korzystniejszy dla jednego celu nie unieważnia obserwacji o bezpieczeństwie ani trudności odczuwanych przez osobę badaną. W ocenie glikemii ADA [2, zalecenie 6.1] traktuje A1c i wskaźniki CGM, w tym czas poniżej zakresu (TBR), jako informacje opisujące różne cechy przebiegu. A1c opisuje przeciętną ekspozycję w dłuższym przedziale, a TBR informuje o udziale dostępnych danych poniżej granicy przyjętej w raporcie; nie jest liczbą epizodów ani opisem ich nasilenia. Czas pogorszenia funkcjonowania zapisujemy w oddzielnym polu, z nazwaniem źródła, zamiast zakładać jego związek przyczynowy z leczeniem.

| Scena fikcyjna | Co oddzielić w opisie? | Czego nie rozstrzygać? |
| --- | --- | --- |
| BS1. A1c jest niższe, a porównywalny raport CGM pokazuje większy TBR przy tej samej definicji. | Zapisz oba kierunki i okresy. Wskaźnik średniej i czas poniżej zakresu odpowiadają na różne pytania. | Czy bilans kliniczny jest korzystny i dlaczego zmienił się TBR. |
| BS2. W nowszym raporcie rośnie TBR, ale zastosowano inną dolną granicę. | Do obu wartości dopisz granicę i jednostki; oznacz brak bezpośredniej porównywalności. | Czy sama sytuacja osoby się pogorszyła. |
| BS3. Wskaźniki bez wyraźnej zmiany; osoba zgłasza trudność w wykonywaniu pracy, bez dopasowanego czasowo zapisu pomiaru. | Zanotuj wypowiedź i czas jako osobne źródło; wskaż brak powiązanych pomiarów. | Czy trudność jest skutkiem konkretnego zaburzenia lub zmiany leczenia. |
| BS4. W opisie nie znaleziono uzgodnionego terminu ani osoby odpowiedzialnej za ocenę rozbieżności. | Oznacz brak ustalenia i skieruj pytanie do odpowiedzialnego zespołu. | Nie wpisuj wymyślonego terminu i nie podejmuj samodzielnie decyzji o leczeniu. |

[Karta korzyści i bezpieczeństwa (CSV)](materialy/8_9_karta_korzysci_i_bezpieczenstwa.csv) rozdziela obserwację, ograniczenie, pytanie do zespołu i rzeczywiście uzgodniony następny kontakt. NICE [5, §1.2.15–1.2.17] zaleca dokumentować wspólne ustalenia, dalszy krok i moment przeglądu. To brytyjski punkt odniesienia do nauki komunikacji, nie lokalna procedura ani instrukcja wyznaczania terminu na podstawie tych scen. Wersja bez załącznika: opisz BS1 lub BS2 w jednym zdaniu na każde z czterech pól.

## 7. Oznaczenia tarczycy: czy zmienił się wynik, czy warunki pomiaru?

W dokumentacji monitorowania rozdziel wynik liczbowy, czas pobrania próbki, metodę oznaczenia i okoliczności mogące wpłynąć na wiarygodność. Podobnie wyglądające raporty nie dowodzą użycia tej samej metody. NICE NG145 [1, §1.2.11] omawia biotynę w kontekście podejrzenia zaburzeń tarczycy: duże spożycie z suplementów może zniekształcać oznaczenia w obu kierunkach zależnie od testu. Dokument AACC [6] wyjaśnia, że podatność zależy od zastosowanej metody. W ćwiczeniu zastosuj zasadę sprawdzenia warunków pomiaru, nie rozpoznawaj na podstawie tych kart interferencji ani jej kierunku.

| Scena fikcyjna | Co zapisać | Czego nie rozstrzygać |
| --- | --- | --- |
| BT1. W dwóch kartach widnieje „TSH”, ale oznaczenia wykonano w różnych laboratoriach, a metody nie podano. | Zachowaj daty, jednostki, zakresy odniesienia i nazwę laboratorium dla obu wyników. Oznacz brak potwierdzenia metody. | Czy liczby można zestawić bez dodatkowych danych o pomiarze. |
| BT2. Osoba zgłasza suplement z biotyną, ale nie pamięta, kiedy go przyjęła. | Zapisz zgłoszenie wraz z nieznanym czasem i przekaż informację zespołowi. | Czy na pewno doszło do interferencji i w jaką stronę zmieniłaby wynik. |
| BT3. W dokumentacji skopiowano datę publikacji raportu w pole „pobranie”. | Zachowaj obie daty i źródło ich rozróżnienia; oznacz, jeśli czas pobrania pozostaje nieznany. | Czy wynik na pewno pochodzi już z okresu po zmianie leczenia. |
| BT4. Laboratorium potwierdziło inną metodę, która nie wykorzystuje tego samego mechanizmu podatności. | Odnotuj treść komentarza wraz z oznaczeniem badania; odróżnij informację laboratoryjną od interpretacji klinicznej. | Czy rozbieżność sama przesądza o skuteczności leczenia. |

W [karcie porównywalności oznaczeń (CSV)](materialy/8_9_karta_porownywalnosci_oznaczen.csv) albo na kartce zapisz osobno: pomiar, czas, informację o metodzie, udokumentowaną okoliczność i pytanie do laboratorium lub prowadzącego. Nie zalecaj zmiany leku, suplementu ani terminu badania na podstawie tego materiału. Zasady przygotowania i decyzje ustala właściwy zespół zgodnie z używaną metodą.

## 8. HbA1c po zmianie warunków biologicznych: nie orzekaj z samego trendu

W §5 rozróżniono okna czasowe wyników HbA1c i GMI. Tu sprawdzamy osobną rzecz: czy okoliczność zmieniająca obrót krwinek czerwonych ogranicza wnioskowanie z HbA1c o wcześniejszej glikemii. ADA [2, część „Glycemic Assessment”] wskazuje m.in. niedokrwistość hemolityczną, niedawną transfuzję oraz leki stymulujące erytropoezę jako okoliczności mogące wpłynąć na dokładność HbA1c. W zadaniu nie wyznaczamy kierunku ani wielkości zmiany z samej informacji o zdarzeniu. Standard ADA jest opracowaniem amerykańskim; dobór miary i decyzje terapeutyczne należą do właściwego zespołu.

| Scena fikcyjna | Co zapisać osobno | Jakiego wniosku unikać |
| --- | --- | --- |
| HA1. HbA1c spadła, a przed pobraniem odnotowano transfuzję. | Datę pobrania, zdarzenie i osobny zapis dostępnych pomiarów glukozy. | Nie przypisuj całej różnicy poprawie leczenia. |
| HA2. HbA1c i raport CGM są rozbieżne; w dokumentacji odnotowano hemolizę. | Informację o hemolizie, zakres raportu z czujnika i jego braki. | Nie odrzucaj automatycznie CGM ani nie uznawaj go za kompletny. |
| HA3. W dokumentacji jest opis leczenia stymulującego erytropoezę, ale brak daty rozpoczęcia. | Status „data nieustalona” i pytanie o relację do pobrania. | Nie dopisuj z pamięci daty ani kierunku zmiany. |
| HA4. Są dwie wartości HbA1c, lecz brak informacji z okresu między pobraniami. | Daty, wyniki i brak kontekstu. | Nie dopisuj, że wystąpiła niedokrwistość; to nie wynika z różnicy. |

W [karcie kontekstu HbA1c (CSV)](materialy/8_9_karta_kontekstu_a1c.csv) rozdziel wynik, udokumentowaną okoliczność, niezależne dane oraz wniosek, którego jeszcze nie można postawić. Bez pliku zapisz te cztery pola na kartce. W HA1 można rzetelnie odnotować zmianę HbA1c i transfuzję, lecz nie wolno utożsamić tego ze zweryfikowaną poprawą glikemii. Materiał nie służy wyznaczaniu terminów pobrań, rozpoznawaniu niedokrwistości ani zmianie leczenia.


## 9. Aktualizacja: GMI w standardach ADA 2027

Wydanie ADA 2027, opublikowane w grudniu 2026 r., wprowadza w zaleceniu 6.3 formalne wskazanie dotyczące sytuacji, w której laboratoryjne A1c jest niedostępne lub niewiarygodne: GMI z ciągłego monitorowania glukozy może wtedy służyć jako przybliżony wskaźnik oceny w połączeniu z TIR i średnią glukozy [7,8]. Aktualizacja nie oznacza, że GMI staje się wynikiem pomiaru laboratoryjnego. Nie jest samodzielnym kryterium rozpoznania cukrzycy ani podstawą automatycznego przepisywania liczby do pola A1c. Wprowadza ważne rozróżnienie między rolą wskaźnika w monitorowaniu a identycznością metod pomiarowych.

W objaśnieniu GMI w rozdziale 6 [7] autorzy omawiają ograniczenia równania stosowanego do jego obliczania i zmienność dopasowania względem indywidualnych wartości A1c. Uczestnik nie próbuje korygować GMI wzorem opartym na przeciętnej różnicy. Sprawdza natomiast, z jakiego okresu pochodzą dane, jaki jest ich udział i jak określono TIR oraz pozostałe miary. W przypadku brakujących danych zachowuje ich status, nie zastępując ich przewidywaną wartością.

| Karta | Dane modelowe | Właściwy zapis |
|---|---|---|
| GM1 | A1c niedostępne; GMI dostępny, ale brak średniej glukozy i TIR. | Oznaczyć brak dwóch wskaźników w kopii raportu; nie nazywać GMI wynikiem laboratoryjnym. |
| GM2 | Udokumentowana okoliczność ograniczająca wiarygodność A1c; raport CGM zawiera GMI, TIR, średnią glukozy i okres danych. | Przekazać komplet informacji do oceny zespołu; nie zmieniać dawek. |
| GM3 | A1c wiarygodne i dostępne, GMI różni się liczbowo. | Zachować obie miary; różnica wymaga kontekstu, nie rozstrzyga sama o przyczynie. |
| GM4 | TIR podano bez granic zakresu, a średnia ma nieustaloną jednostkę. | Ustalić definicje i jednostki przed porównaniem; nie przeliczać domyślnie. |

### Rachunek kompletności, nie interpretacja kliniczna

W syntetycznym zbiorze 14 dni przypisano oczekiwane 336 godzin obserwacji, z których 252 mają dane. Udział zarejestrowanego czasu wynosi 252/336 = 75%. Jeżeli w tym modelu 180 godzin mieściło się w określonym zakresie, ich udział w czasie z danymi wynosi 180/252 ≈ 71,4%, a nie 180/336. Różnica mianowników służy wyjaśnieniu, dlaczego kompletność ma znaczenie i dlaczego czas bez danych nie jest automatycznie czasem poza zakresem. Model nie jest algorytmem raportowania konkretnego urządzenia; rzeczywisty sposób wyliczenia należy odczytać z dokumentacji i raportu. Nie wyznaczamy z tych liczb celu leczenia.

W kontekście rozpoznania nowy standard ADA 2027, rozdział 2 [9], oddzielnie omawia sytuacje z zaburzoną zależnością A1c od glikemii i konieczność wykorzystania właściwych kryteriów diagnostycznych. Rozdział 8.9 dotyczy monitorowania efektów, a nie kwalifikacji do rozpoznania. Rozróżnienie jest obowiązkowe zarówno w notatce, jak i w rozmowie edukacyjnej.

### H5P – mapa źródeł i okresów

[Pakiet do pilotażu](h5p/08_09_mapa_monitorowania.h5p) (640165 B) zawiera klikalną infografikę, cztery ręcznie wybierane etapy, autorski GIF (4 klatki, 3,2 s, bez zapętlenia) oraz trzy decyzje z indywidualnymi objaśnieniami. Alternatywa tekstowa: oddziel laboratoryjne A1c, wskaźnik GMI, TIR oraz średnią glukozy, sprawdź okres i kompletność. Pakiet content-only wymaga bibliotek z manifestu; sprawdzono strukturę archiwum, nie renderer, dostępność interakcji ani import Moodle. Ćwiczenie nie zaleca leczenia.

## 10. Kontrola po leczeniu izotopowym: źródło, etap i termin

W zaleceniu [NICE NG145, §1.7.1](https://www.nice.org.uk/guidance/ng145/resources/thyroid-disease-assessment-and-managementpdf-66141781496773#page=23) [1] opisano monitorowanie TSH, FT4 i FT3 w początkowym okresie po leczeniu jodem promieniotwórczym. Zadanie nie polega na samodzielnym wybieraniu badań ani ustalaniu terminów. Słuchacz ma odróżnić datę leczenia od daty pobrania próbki oraz ustalić, czy raport dotyczy wczesnego czy późniejszego okresu kontroli. Nie kopiuje terminów dla odmiennego rodzaju leczenia, grupy pacjentów lub wskazania.

| Karta | Dane modelowe | Właściwy zapis |
|---|---|---|
| RI1 | Data leczenia jest znana, ale brak daty pobrania próbki. | Nie można określić etapu kontroli na podstawie daty opublikowania wyniku. |
| RI2 | W raporcie znajduje się tylko TSH, a zespołowi nie przekazano pozostałych istotnych informacji. | Odnotować dokładny zakres dokumentu i brak danych, nie dopisywać wartości innych parametrów. |
| RI3 | W dokumentacji opisano nowe ciężkie dolegliwości przed planowaną wizytą. | Nie odraczać właściwej pomocy dla planowanego terminu kontroli. |

Prowadzący prosi o krótką notatkę, która zawiera datę leczenia, czas pobrania, zestaw udostępnionych wyników, nowe objawy oraz rzeczywiście ustaloną odpowiedzialność za kontakt. Nie wykonuje się badania ani nie podaje zaleceń dotyczących leków. Zalecenie NICE stanowi brytyjskie źródło edukacyjne, a nie harmonogram badań konkretnej osoby w Polsce.

## Bibliografia

1. National Institute for Health and Care Excellence. Thyroid disease: assessment and management. NG145 [Internet]. [Zalecenia, §1.4](https://www.nice.org.uk/guidance/ng145/chapter/Recommendations#follow-up-and-monitoring-of-primary-hypothyroidism), sprawdzono 5 gru 2026.
2. American Diabetes Association Professional Practice Committee for Diabetes. Glycemic Goals, Hypoglycemia, and Hyperglycemic Crises: Standards of Care in Diabetes—2026. Diabetes Care. 2026;49(Suppl 1):S132–S149. [doi:10.2337/dc26-s006](https://doi.org/10.2337/dc26-s006), część dotycząca oceny glikemii, ograniczeń HbA1c, odczytu CGM i tab. 6.2; sprawdzono 6 gru 2026.

3. Khan AA, Bilezikian JP, Brandi ML, et al. Evaluation and Management of Hypoparathyroidism Summary Statement and Guidelines from the Second International Workshop. J Bone Miner Res. 2022;37(12):2568–2585. [Pełny tekst](https://academic.oup.com/jbmr/article/37/12/2568/7500085), sprawdzono 5 gru 2026.
4. European Society of Endocrinology. Revised European Society of Endocrinology Clinical Practice Guideline: Treatment of Chronic Hypoparathyroidism in Adults. Eur J Endocrinol. 2025;193(5):G83–G112. [doi:10.1093/ejendo/lvaf222](https://doi.org/10.1093/ejendo/lvaf222), sprawdzono 5 gru 2026.

5. National Institute for Health and Care Excellence. Shared decision making. NG197 [Internet]. [Zalecenia §1.2.15–1.2.17](https://www.nice.org.uk/guidance/ng197/chapter/recommendations#putting-shared-decision-making-into-practice), sprawdzono 5 gru 2026.

6. Li D, Ferguson A, Cervinski MA, Lynch KL, Kyle PB. AACC Guidance Document on Biotin Interference in Laboratory Tests. J Appl Lab Med. 2020;5(3):575–587. [doi:10.1093/jalm/jfz010](https://doi.org/10.1093/jalm/jfz010); sprawdzono 5 gru 2026. Zob. również [NICE NG145, §1.2.11](https://www.nice.org.uk/guidance/ng145/chapter/recommendations).

7. American Diabetes Association. [Glycemic Goals, Hypoglycemia, and Hyperglycemic Crises: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S144/173032/6-Glycemic-Goals-Hypoglycemia-and-Hyperglycemic), rozdział 6, EN; odczyt 26.12.2026.
8. ADA. [Summary of Revisions: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S6/173035), zalecenia 6.1 i 6.3, EN; odczyt 26.12.2026.
9. ADA. [Diagnosis and Classification of Diabetes: Standards of Care in Diabetes—2027](https://diabetesjournals.org/care/article/50/Supplement_1/S27/173031/2-Diagnosis-and-Classification-of-Diabetes), zalecenia 2.3–2.4, EN; odczyt 26.12.2026.

**Dalszy zakres:** przegląd kliniczny monitorowania po leczeniu izotopowym i aktualizacji ADA 2027, funkcjonowanie i bezpieczeństwo, test H5P i import Moodle.

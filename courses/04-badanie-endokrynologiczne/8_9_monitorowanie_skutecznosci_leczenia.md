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

## Bibliografia

1. National Institute for Health and Care Excellence. Thyroid disease: assessment and management. NG145 [Internet]. [Zalecenia, §1.4](https://www.nice.org.uk/guidance/ng145/chapter/Recommendations#follow-up-and-monitoring-of-primary-hypothyroidism), sprawdzono 5 gru 2026.
2. American Diabetes Association Professional Practice Committee for Diabetes. Glycemic Goals, Hypoglycemia, and Hyperglycemic Crises: Standards of Care in Diabetes—2026. Diabetes Care. 2026;49(Suppl 1):S132–S149. [doi:10.2337/dc26-s006](https://doi.org/10.2337/dc26-s006).

3. Khan AA, Bilezikian JP, Brandi ML, et al. Evaluation and Management of Hypoparathyroidism Summary Statement and Guidelines from the Second International Workshop. J Bone Miner Res. 2022;37(12):2568–2585. [Pełny tekst](https://academic.oup.com/jbmr/article/37/12/2568/7500085), sprawdzono 5 gru 2026.
4. European Society of Endocrinology. Revised European Society of Endocrinology Clinical Practice Guideline: Treatment of Chronic Hypoparathyroidism in Adults. Eur J Endocrinol. 2025;193(5):G83–G112. [doi:10.1093/ejendo/lvaf222](https://doi.org/10.1093/ejendo/lvaf222), sprawdzono 5 gru 2026.

**Dalszy zakres:** monitorowanie po leczeniu izotopowym, funkcjonowanie i bezpieczeństwo, odrębna recenzja kliniczna i import Moodle.

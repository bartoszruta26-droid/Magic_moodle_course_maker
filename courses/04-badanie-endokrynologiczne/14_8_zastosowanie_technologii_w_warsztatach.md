# 14.8. Zastosowanie technologii w warsztatach endokrynologicznych

> Materiał dydaktyczny do niezależnej recenzji klinicznej, technicznej i pedagogicznej. Dane, raporty i ekrany opisane poniżej są fikcyjne. Nie łączymy się z urządzeniami medycznymi, nie zakładamy czujników, nie konfigurujemy pomp insulinowych, nie podajemy leków i nie wykonujemy czynności na pacjentach. Wszystkie ćwiczenia odbywają się w odizolowanym środowisku dydaktycznym.

## 14.8.1. Cele i przygotowanie

Uczestnik potrafi wybrać bezpieczną technologię adekwatną do celu symulacji, odróżnić dane źródłowe od obliczeń i sugestii algorytmu, wykryć błędy pomiaru, jednostki, nieaktualny raport lub złą tożsamość rekordu. Umie zorganizować komunikację w zespole oraz wyjaśnić, dlaczego wynik narzędzia nie jest samodzielnym rozpoznaniem ani poleceniem leczenia.

Czas: 120 minut. Wyposażenie: karty fikcyjnego pacjenta, papierowy schemat narządów dokrewnych, sztuczne raporty laboratoryjne i obrazowe, arkusz obliczeniowy offline oraz kartę kontrolną symulowanej konsultacji. Nie jest wymagane posiadanie sprzętu medycznego ani oprogramowania produkcyjnego. Prowadzący ujawnia fikcyjność danych, ustala sygnał przerwania ćwiczenia i umożliwia udział w alternatywnej formie.

AHRQ opisuje symulację i omówienie po ćwiczeniu jako narzędzia uczenia się i identyfikowania zagrożeń dla bezpieczeństwa [1]. Wynik symulacji nie jest dowodem kompetencji zawodowych, skuteczności klinicznej urządzenia ani poprawności wdrożenia systemu.

## 14.8.2. Dobór narzędzia do efektu uczenia się

| Technologia | Efekt dydaktyczny | Zabezpieczenie |
|---|---|---|
| Symulator pacjenta | Rozpoznanie brakujących informacji i komunikacja | Fikcyjne odpowiedzi, brak rzeczywistego leczenia |
| Fantom/model anatomiczny | Orientacja przestrzenna i nazewnictwo | Brak badań inwazyjnych; alternatywa tekstowa |
| Arkusz wyników laboratoryjnych | Kontrola jednostek, dat i statusów | Bez połączenia z laboratorium |
| Cyfrowe archiwum obrazów | Identyfikacja źródła i kompletności raportu | Wyłącznie syntetyczne obrazy lub tekstowy opis |
| Telemedycyna | Ustalenie warunków komunikacji i przekazanie informacji | Odgrywanie rozmowy, bez faktycznej konsultacji |
| CGM i raporty glikemii | Ocena kompletności danych i ograniczeń | Fikcyjna tabela, bez czujnika na osobie |
| Pompy i AID | Rozpoznanie funkcji, alarmów i potrzeby szkolenia | Brak ustawień, podłączania i podawania insuliny |
| Elektroniczna dokumentacja | Identyfikacja, wersjonowanie i ślad zmian | Syntetyczne konta, brak dostępu do danych pacjentów |
| Wspomaganie decyzji | Rozpoznanie założeń i braków rekomendacji | Brak automatycznej decyzji klinicznej |

Przed ćwiczeniem ustalić, jaką umiejętność mierzymy: np. odróżnienie wyniku od statusu weryfikacji. Nie oceniać umiejętności na podstawie liczby kliknięć albo znajomości konkretnej marki urządzenia.

## 14.8.3. Pracownia I. Wirtualna karta pacjenta i modele anatomiczne (25 min)

Fikcyjny raport SYN-01 zawiera informację o zmianie w okolicy przysadki, lecz nie ma daty badania. Uczestnik zaznacza na schemacie przysadkę, podwzgórze i inne gruczoły dokrewne, nie wylicza rozpoznania na podstawie położenia hipotetycznej zmiany.

Karta oceny archiwum: identyfikator przypadku, rodzaj badania, data, opis, wersja raportu, źródło i informacja o brakach. Jeśli raport i obraz dotyczą innych identyfikatorów, nie scalać ich; oznaczyć błąd i przekazać instruktorowi. Nie wprowadzać danych klinicznych do publicznego repozytorium, usług do generowania grafiki ani narzędzi online.

HL7 FHIR R4 odróżnia pojedyncze obserwacje od raportu diagnostycznego zawierającego szerszy kontekst; raport może odsyłać do obserwacji i badań obrazowych [2]. W ćwiczeniu rysujemy powiązania, nie certyfikujemy zgodności implementacji ze standardem. Brak danych nie może być wypełniony wymyśloną treścią.

## 14.8.4. Pracownia II. Kontrola sztucznych danych laboratoryjnych (30 min)

W tabeli znajdują się dwa różne oznaczenia i jedna korekta. Wszystkie wartości są umowne i nie służą interpretacji klinicznej.

| Rekord | Kod | Wartość | Jednostka | Status |
|---|---|---:|---|---|
| L1-v1 | TSH | 2,4 | mIU/L | wstępny |
| L1-v2 | TSH | 2,6 | mIU/L | poprawiony |
| L2 | TSH | 3,1 | µIU/mL | ostateczny |
| L3 | kortyzol | 230 | brak | ostateczny |
| L4 | TSH | brak | mIU/L | ostateczny |

Zadanie: zachować historię L1, wybrać potwierdzoną wersję aktualną, nie uśredniać wersji wyniku; w L3 zgłosić brak jednostki, w L4 brak wartości. Dwa zapisy TSH po potwierdzeniu tego samego rodzaju oznaczenia i matrycy można przeliczyć arytmetycznie: 3,1 µIU/mL = 3,1 mIU/L (nie oznacza to automatycznie metodologicznej porównywalności). 

Po wybraniu aktualnej wersji L1 mamy 4 odrębne rekordy, z których dwa mają jednocześnie liczbę i jednostkę. Kompletność tych pól wynosi 2/4 = 50%. Nie jest to odsetek prawidłowych wyników zdrowotnych. Uczestnik opisuje, dlaczego wydruk dwóch wartości nie daje sam w sobie podstawy do rozpoznania choroby tarczycy.

## 14.8.5. Pracownia III. CGM, pompy i telemedycyna (30 min)

ADA 2027 opisuje indywidualny dobór technologii cukrzycowej, edukację, bezpieczeństwo i dostęp do niezależnej metody pomiaru glikemii w sytuacjach, w których odczyt CGM jest niepewny [3]. System CGM mierzy stężenie glukozy w płynie śródmiąższowym; wynik może różnić się od pomiaru krwi, zwłaszcza w zmieniających się warunkach. Nie zalecamy dawki insuliny na podstawie ćwiczenia. Pompy i systemy AID wymagają osobnych kwalifikacji, szkolenia i planu awaryjnego określonego z zespołem medycznym. Uczestnicy nie dotykają urządzeń.

### Fragment sztucznego raportu

Hipotetyczny okres raportowania obejmuje 24 godziny. W symulacji dostępnych jest 1080 minut danych, 360 minut oznaczono jako brak.

- Pokrycie danych: 1080/1440 × 100% = 75%.
- Brak danych: 360/1440 × 100% = 25%.
- W obserwowanych 1080 minutach umownie zliczono 756 minut w zdefiniowanej przez ćwiczenie kategorii: 756/1080 = 70%. Nie można stwierdzić, że 70% całej doby należało do kategorii. Gdyby wszystkie brakujące minuty należały lub nie należały do niej, możliwy udział całodobowy wyniósłby odpowiednio 1116/1440 = 77,5% lub 756/1440 = 52,5%. To ilustracja niepewności, nie wyznaczenie celu terapeutycznego.

W symulowanej telekonsultacji jedna osoba przekazuje: rodzaj źródła, czas raportu, odsetek braków, problem z jednostką i konkretne pytanie do zespołu. Druga powtarza prośbę i potwierdza przyjęcie zadania. Jeśli karta wskazuje poważne objawy, utratę przytomności lub inne bezpośrednie zagrożenie życia, nie kontynuować rutynowej konsultacji dydaktycznej; w rzeczywistej sytuacji wezwać pomoc 112 i stosować ustalony plan postępowania.

## 14.8.6. Pracownia IV. Krytyczna ocena algorytmu (35 min)

FDA omawia m.in. znaczenie możliwości niezależnej oceny podstaw rekomendacji oprogramowania wspierającego decyzje kliniczne [4]. Jest to kontekst regulacyjny USA, nie automatyczne rozstrzygnięcie prawne w Polsce. W praktyce pomocnicze narzędzia mogą pomijać dane, mylić jednostki, stosować nieaktualne reguły lub generować pozornie przekonujące sugestie.

```mermaid
flowchart TD
 A[Sprawdź tożsamość i źródło] --> B[Skontroluj czas, jednostki i braki]
 B --> C[Odczytaj cel oraz ograniczenia narzędzia]
 C --> D{Czy wynik da się uzasadnić?}
 D -->|Nie| E[Zatrzymaj wykorzystanie i zgłoś rozbieżność]
 D -->|Tak| F[Przekaż do kompetentnej oceny]
 F --> G[Udokumentuj decyzję i odpowiedzialność]
```

Opis alternatywny: kontrola danych i podstaw rekomendacji poprzedza przekazanie do właściwej oceny. Brak uzasadnienia oznacza konieczność wyjaśnienia, nie automatycznego wykonania sugestii.

### Sześć przypadków z kluczem

| Przypadek | Odpowiedź modelowa |
|---|---|
| Algorytm uzupełnił brakującą jednostkę | Nie akceptować domysłu; sprawdzić raport źródłowy. |
| Karta CGM zawiera długą przerwę danych | Podać pokrycie i ograniczenie; nie ekstrapolować bez dowodu. |
| Oprogramowanie zaleca zmianę dawki na podstawie niepełnych danych | Nie wykonać zmiany; przekazać kompetentnemu zespołowi. |
| Symulator pokazuje alarm pompy | Rozpoznać, że wymaga właściwego szkolenia; nie ćwiczyć ustawień urządzenia. |
| Archiwum zawiera raport innej osoby | Wstrzymać użycie; skorygować przypisanie zgodnie z zasadami. |
| Aplikacja tworzy pewnie brzmiące nieistniejące źródło | Zweryfikować źródło, oznaczyć błąd, nie opierać decyzji na wygenerowanej odpowiedzi. |

## 14.8.7. Odbiór i debriefing

Arkusz 20 pkt: adekwatny dobór technologii (3), kontrola danych (4), poprawność obliczeń (4), rozpoznanie ograniczeń (3), komunikacja (3), bezpieczeństwo i prywatność (3). Błąd krytyczny: zastosowanie danych rzeczywistych, konfiguracja lub podłączenie pompy, zmiana dawki, użycie algorytmu jako autonomicznej diagnozy. Instruktor przerywa próbę i omawia właściwe granice w spokojny sposób.

Do podsumowania: co zasugerowało system, a co rzeczywiście wiemy? Jakie dane są niepełne? Kto podejmuje decyzję i kto przekazuje ją pacjentowi? Po poprawie powtórzyć podobne zadanie, nie identyczny klucz. Ocena warsztatu nie jest certyfikatem obsługi urządzeń.

## Bibliografia (Vancouver)

1. Agency for Healthcare Research and Quality. Simulation to improve patient safety: getting started. https://www.ahrq.gov/sites/default/files/wysiwyg/patient-safety/resources/simulation/simulation-issue-brief.pdf
2. HL7 International. FHIR R4, DiagnosticReport. v4.0.1. https://www.hl7.org/fhir/R4/diagnosticreport.html
3. American Diabetes Association. Diabetes Technology: Standards of Care in Diabetes—2027. Diabetes Care. 2027;50(Suppl 1). https://diabetesjournals.org/care/article/50/Supplement_1/S172/173027/7-Diabetes-Technology-Standards-of-Care-in
4. Food and Drug Administration. Step 6: Is the Software Function Intended to Provide Clinical Decision Support? https://www.fda.gov/medical-devices/digital-health-center-excellence/step-6-software-function-intended-provide-clinical-decision-support

Dostęp 25.12.2026. Recenzja kliniczna i techniczna, testy rzeczywistych urządzeń oraz próba importu Moodle nie były wykonane.

# 6.6. Różnicowanie bólu — pracownia porównywania opisów

> Materiał dodatkowy do pracy na fikcyjnych rekordach; nie jest narzędziem diagnostycznym, nie służy do oceniania uczestników ani przeprowadzania prób prowokacyjnych czy leczenia. W razie rzeczywistego nagłego zagrożenia życia lub zdrowia należy uzyskać pomoc (112/999), nie kończyć zadania dydaktycznego.

Punkt odniesienia: [oryginalny rozdział 6.6](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/blob/edd6d0a80f1b207ce9b2d621a3c278ea4dd9677d/courses/11-badanie-reumatologiczne/6_6_roznicowanie_bolu.md). Pracownia stanowi odrębne uzupełnienie teorii, bez ingerencji w jej treść.

## 1. Cztery pola, które nie zastępują diagnozy

Nie każdy zapis o nasileniu bólu opisuje jego rozmieszczenie, wpływ na funkcję lub mechanizm biologiczny. Jeżeli ktoś wskazuje miejsce dolegliwości na schemacie, informacja dotyczy jego doświadczenia, a nie automatycznie lokalizacji uszkodzenia. Z kolei podobna powierzchnia dwóch oznaczeń nie gwarantuje, że dotyczą tej samej okolicy. Na tym polega różnica między ilościowym podsumowaniem a porównaniem przestrzennym. Dwie osoby mogą też opisywać to samo ograniczenie innymi słowami. Rzetelna dokumentacja zachowuje ich własne relacje i odróżnia je od wniosków specjalisty.

![Cztery pola opisu bólu: obszar, czas, funkcja, niepewność](media/06_06_cztery_pola_opisu_bolu.svg)

| Pole | Treść zapisu | Ograniczenie |
|---|---|---|
| Obszar | Schemat, strona, zakres relacji | Nie określa samodzielnie źródła bólu. |
| Czas | Okres, data zmiany, data zapisu | Data konsultacji nie zawsze oznacza początek. |
| Funkcja | Zgłoszona trudność lub udokumentowane wykonanie czynności | Nie jest bezpośrednią miarą uszkodzenia. |
| Niepewność | Pochodzenie, nieporównywalność, brak danych | Niewiadome nie oznacza normy. |

```mermaid
flowchart TD
 A[Fikcyjny opis] --> B[Obszar i czas]
 B --> C[Funkcja i zrodlo]
 C --> D{Porownywalnosc?}
 D -->|Tak w danym zakresie| E[Opis roznicy]
 D -->|Nie albo brak danych| F[Zapis ograniczenia]
 E --> G[Ocena specjalisty]
 F --> G
```

Alternatywa tekstowa: wybierz źródło, obszar i czas, następnie funkcję oraz niepewność. Porównuj wyłącznie równoważne dane, a pozostałe wyjaśnij z uprawnionym zespołem.

## 2. Stacja A — powierzchnia i zgodność obszarów

Badanie porównujące rysunki bólu z listami okolic anatomicznych [1] objęło 20 ochotników z przewlekłym bólem mięśniowo-szkieletowym. Odnotowano korelację Spearmana 0,823 dla rozległości bólu, natomiast średni wskaźnik Jaccarda dla lokalizacji wynosił 0,54. To różne właściwości pomiarowe: związek miar rozległości i nakładanie się oznaczonych obszarów. Wyniki nie uzasadniają zamiennego stosowania obu instrumentów do identyfikowania lokalizacji.

**Ćwiczenie na siatkach umownych:** A = {1, 2, 3, 4}; B = {3, 4, 5, 6}. Oba opisy zawierają po cztery pola. Część wspólna to dwa pola, suma zbiorów sześć; Jaccard = 2/6 ≈ 0,33. Nie są to dane anatomiczne ani kliniczne. Wyjaśnij, dlaczego identyczna liczebność nie oznacza zgodnej lokalizacji. Partner odtwarza obliczenia bez znajomości etykiety źródła.

| Karta | Modelowy błąd | Rozwiązanie |
|---|---|---|
| RB1 | Korelację 0,823 nazwano 82,3% trafnych rozpoznań. | Rozdziel miarę związku i trafność. |
| RB2 | Wskaźnik Jaccarda uznano za odsetek poprawy klinicznej. | Przywróć znaczenie nakładania. |
| RB3 | 20 osób nazwano liczbą regionów. | Zachowaj jednostkę analizy. |
| RB4 | Opisy o tej samej liczebności uznano za identyczne. | Sprawdź część wspólną. |
| RB5 | Jeden brakujący opis zastąpiono domysłem. | Oznacz brak. |
| RB6 | Wynik ćwiczenia nazwano rozpoznaniem. | Pozostaw interpretację kliniczną właściwemu specjaliście. |

## 3. Stacja B — opis przestrzenny i ograniczenie funkcji

W duńskim badaniu [2] przeanalizowano cyfrowe rysunki dolegliwości 15 345 pacjentów z przewlekłym bólem dolnego odcinka pleców. Większa rozległość obszarów była powiązana m.in. z nasileniem bólu kończyny dolnej, czasem trwania i ograniczeniem sprawności. Zależności obserwacyjne nie pozwalają przypisać pojedynczemu pacjentowi przyczyny dolegliwości ani rozpoznać stanu jego psychiki na podstawie rysunku. Nie odtwarzamy rysunków pacjentów, nie stosujemy pomiaru na osobach.

| Karta | Modelowy błąd | Rozwiązanie |
|---|---|---|
| RB7 | Obserwacyjną zależność nazwano dowodem przyczynowym. | Zachowaj ograniczenie projektu. |
| RB8 | Rozległość obrazu uznano za bezpośrednią miarę sprawności. | Rozdziel domeny danych. |
| RB9 | Wynik z poradni bólu pleców przypisano każdej chorobie reumatologicznej. | Ustal populację. |
| RB10 | Duży zaznaczony obszar nazwano dowodem zaburzenia psychicznego. | Nie oceniaj osoby z obrazu. |
| RB11 | Zmianę daty zapisu uznano za zmianę stanu. | Zapisz oba zdarzenia. |
| RB12 | Brak kompletności ma opóźniać pomoc w nagłym zagrożeniu. | Nie opóźniaj właściwej pomocy. |

**Ćwiczenie:** porównaj dwa fikcyjne opisy: X podaje dłuższy okres dolegliwości, Y większe ograniczenie codziennej czynności. Bez dodatkowych danych nie ustalaj wspólnego rankingu ani rozpoznania. Przygotuj neutralne przekazanie z czterech pól: relacja, czas, funkcja, niewiadome.

## 4. H5P i samoocena

[Interaktywny H5P — cztery pola opisu bólu](h5p/06_06_cztery_pola_opisu_bolu.h5p) zawiera trzy pytania z objaśnieniami oraz autorską animowaną infografikę czterech etapów (3,2 sekundy, bez zapętlenia). Alternatywa tekstowa: tabela pól i karty RB1–RB12. Pakiet content-only wymaga bibliotek z manifestu; import i odtwarzanie pozostają otwarte.

Po dwa punkty za rozpoznanie jednostki, zakresu, daty, ograniczenia i bezpiecznego przekazania. Uczestnik poprawia błędny opis zamiast dopisywać diagnozę. Docelowy zakres pracowni: 2500–3500 słów; co najmniej połowa praktyki. Niezależna recenzja reumatologiczna i dydaktyczna przed publikacją.

## Źródła

1. The Convergent Validity of Pain Drawings and Anatomic Checklists in Individuals With Chronic Pain. [PMID 40145148](https://pubmed.ncbi.nlm.nih.gov/40145148/). EN, abstrakt odczytano 31.12.2026.
2. Exploring the association between patient-drawn pain diagrams and psychological and physical health variables: a large-scale study of patients with low back pain. [PMID 39113466](https://pubmed.ncbi.nlm.nih.gov/39113466/). Dania, EN; abstrakt odczytano 31.12.2026.

Parafrazy, siatki, karty, grafiki i animacja autorskie; bez reprodukcji skal i materiałów pacjentów.

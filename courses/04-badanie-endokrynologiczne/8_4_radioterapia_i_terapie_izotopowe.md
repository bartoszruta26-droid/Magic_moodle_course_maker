# 8.4. Radioterapia i terapie izotopowe

> **Szkic dydaktyczny do recenzji klinicznej.** Pierwsza część dotyczy różnic między badaniem obrazowym, radiojodem i radioterapią z pól zewnętrznych. Punktem odniesienia jest zróżnicowany rak tarczycy u dorosłych. Materiał nie służy do kwalifikowania pacjenta, planowania ekspozycji, ustalania aktywności czy zmiany przygotowania. Nie należy przenosić zaleceń onkologicznych na łagodne choroby tarczycy ani na inne nowotwory.

## 1. Cele ćwiczenia

Uczestnik odróżnia cel diagnostyczny od terapeutycznego, potrafi wskazać, gdzie brakuje udokumentowanej decyzji zespołu, i opisuje to bez zgadywania. Po ćwiczeniu nie powinien użyć sformułowania „skierowano na naświetlanie” do opisania wyłącznie badania obrazowego albo skierowania do konsultacji.

## 2. Trzy różne pytania kliniczne

| Hasło w dokumentacji | Jakie pytanie stawia zespół | Czego sam zapis nie rozstrzyga |
|---|---|---|
| Scyntygrafia lub inne badanie z radioznacznikiem | Czy obraz rozmieszczenia znacznika pomaga odpowiedzieć na konkretne pytanie diagnostyczne? | Nie potwierdza wykonania terapii ani samodzielnie nie określa jej korzyści. |
| Radiojod w leczeniu zróżnicowanego raka tarczycy | Jaki jest cel w tej sytuacji: usunięcie resztek tkanki tarczycowej, zmniejszenie ryzyka związanego z podejrzewaną chorobą resztkową czy leczenie znanej choroby? | Samo wykonanie operacji nie jest automatycznym wskazaniem. Konieczne są m.in. rozpoznanie, cel i ocena ryzyka. |
| Radioterapia wiązką zewnętrzną (EBRT) | Czy miejscowa kontrola choroby albo łagodzenie objawów stanowi cel omawiany przez zespół? | Nie jest synonimem radiojodu. Określenie „po operacji” nie mówi ani o planowanym obszarze, ani o formalnej decyzji. |

Wytyczne ATA z 2025 r. dla dorosłych rozdzielają cele pooperacyjnego radiojodu i wiążą jego zastosowanie z sytuacją onkologiczną [1]. NICE omawia radiojod i EBRT osobno, a w uzasadnieniu radioterapii podkreśla potrzebę wyważenia korzyści miejscowej i ryzyka [2–3]. To przykłady rozumowania z wytycznych amerykańskich i angielskich, nie polska procedura ani zamiennik decyzji właściwego ośrodka.

## 3. Zapis, który pozwala odtworzyć decyzję

Zacznij od podstawy: wpis w skierowaniu, opis badania, protokół konsylium lub potwierdzenie wykonania. Zanotuj rodzaj dokumentu, datę, cel i etap: **rozważane**, **zakwalifikowane** albo **wykonane**, tylko jeśli dokument na to pozwala. Jeśli określenie „ablacja” nie ma doprecyzowania, nie przenoś jego znaczenia z sąsiedniego wypisu. Zapytaj, czego ma dotyczyć rozmowa: braku decyzji nie zastępuje nawet prawidłowo nazwany mechanizm terapii.

```mermaid
flowchart TD
    A["Wpis w dokumentacji"] --> B{"Cel i etap są udokumentowane?"}
    B -->|Nie| C["Zapisz brak i nazwij właściwy dokument"]
    B -->|Tak| D{"Cel diagnostyczny czy terapeutyczny?"}
    D -->|Diagnostyczny| E["Nazwij badanie, bez wnioskowania o leczeniu"]
    D -->|Terapeutyczny| F["Zapisz metodę, cel i etap w decyzji zespołu"]
```

**Tekstowy odpowiednik schematu:** najpierw sprawdź, czy cel i etap mają źródło. Jeśli nie, oznacz brak. Jeśli tak, odróżnij badanie od leczenia; przy leczeniu podaj tylko zakres potwierdzony w dokumentacji. Strzałki pokazują kolejność pracy z zapisem, nie algorytm leczenia.

## 4. Praca na scenach fikcyjnych

Uzupełnij [kartę rozpoznania celu](materialy/8_4_karta_celu_terapii.csv). Nie wybieraj metody leczenia. W każdym wierszu wypełnij pola: co wiadomo, czego nie wiadomo, w jakim dokumencie to sprawdzić. Ćwiczenie można wykonać z tabelą poniżej, bez pobierania pliku.

| Scena | Dostępna informacja | Wzorcowy zakres odpowiedzi |
|---|---|---|
| R1 | W opisie jest rozkład znacznika. Nie ma decyzji terapeutycznej. | Można opisać badanie, nie wykonanie ani plan terapii. |
| R2 | Wypis po operacji zawiera zdanie „rozważyć radiojod”. | Jest zamiar oceny. Nie znamy decyzji ani celu; poszukać protokołu konsultacji. |
| R3 | Zespół omawia miejscową kontrolę choroby przez EBRT; nie ma odnotowanego startu. | Nazwać omawianą metodę i cel; nie zapisywać, że terapię rozpoczęto. |
| R4 | W notatce „radiojod” bez celu ani informacji o etapie. | Nie można ustalić, czy to badanie, rozważana terapia czy wykonane leczenie. Poprosić o dokument źródłowy. |

## 5. Źródła i materiały

1. Ringel MD, Sosa JA, Baloch Z, et al. [2025 American Thyroid Association Management Guidelines for Adult Patients with Differentiated Thyroid Cancer](https://pubmed.ncbi.nlm.nih.gov/40844370/). Thyroid. 2025;35(8):841–985. doi:10.1177/10507256251363120. Wytyczne ATA (USA), rozdziały o pooperacyjnym radiojodzie i odrębnych celach leczenia; odczyt 5 XII 2026.
2. National Institute for Health and Care Excellence. [Thyroid cancer: assessment and management. NG230. Recommendations](https://www.nice.org.uk/guidance/NG230/chapter/Recommendations). NICE; 2022. RAI i EBRT, dokument dla Anglii. Odczyt indeksowanych rekomendacji i uzasadnienia wydawcy 5 XII 2026; bez przytaczania protokołu.
3. National Institute for Health and Care Excellence. [NG230: Evidence review L, external beam radiotherapy versus no external beam radiotherapy](https://www.nice.org.uk/guidance/ng230/evidence/l-external-beam-radiotherapy-versus-no-external-beam-radiotherapy-pdf-407307065368). NICE; 2022. Przegląd dowodów i uzasadnienie, nie dodatkowa formalna rekomendacja; odczyt 5 XII 2026.

**Powiązane lekcje:** [5.6 Scyntygrafia i diagnostyka radioizotopowa](5_6_scyntygrafia_i_diagnostyka_radioizotopowa.md) i [8.3 Leczenie operacyjne](8_3_leczenie_operacyjne_w_endokrynologii.md). Nie dodano w tej wersji filmu ani materiału ilustrującego wykonanie procedury. Do uzupełnienia w następnej części: odczyt dokumentacji przygotowania i komunikacja z ośrodkiem, bez protokołu klinicznego.

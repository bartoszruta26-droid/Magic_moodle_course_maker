# Lekcja 5.4. Wskaźnik ekspozycji detektora a odchylenie od celu

**Cel:** Na podstawie fikcyjnych metadanych RTG obliczysz wskaźnik odchylenia i wskażesz, czego nie mówi on o dawce pacjenta.

Uzupełnienie [modułu 5.4](../course.md). Wyłącznie rachunki na kartach; bez obrazów ludzi, ustawiania aparatu i decyzji o powtórzeniu zdjęcia.

## Teoria

W cyfrowym RTG **Exposure Index (EI)** opisuje odpowiedź detektora w istotnym obszarze obrazu. **Target Exposure Index (EIₜ)** to wartość docelowa użyta w porównaniu. **Deviation Index (DI)** mówi, jak EI wypada względem tej wartości: **DI = 10 × log₁₀(EI/EIₜ)**. DI bliski zeru oznacza zgodność indeksu z zapisanym celem; nie potwierdza samodzielnie jakości diagnostycznej, prawidłowej dawki pacjenta ani konieczności wykonania kolejnego zdjęcia. Nie należy też traktować DI jako zmiany w procentach.

## Przykład rozwiązany

Karta A: EI = 400, cel = 200. Stosunek to 2, więc **DI ≈ +3,0**. Karta B: EI = 400, cel = 400. Stosunek to 1, więc **DI = 0**. Odpowiedź detektora opisana jest tą samą wartością EI, ale odniesienie w obu kartach jest inne.

## Zrób samodzielnie

| Karta | EI | Cel EIₜ |
| --- | ---: | ---: |
| X | 160 | 320 |
| Y | 160 | 160 |
| Z | 160 | nie podano |

1. Oblicz i porównaj DI dla X i Y. Skorzystaj z przybliżenia log₁₀(2) ≈ 0,301.
2. Co można obliczyć dla Z, jeśli karta nie podaje także wartości DI?
3. Czy z DI = 0 wynika, że dawka pacjenta była zerowa albo że obraz spełnił wszystkie kryteria jakości? Uzasadnij odpowiedź jednym zdaniem.

## Odpowiedź i uzasadnienie

1. **X: DI ≈ −3,0**, ponieważ 160/320 = ½, a logarytm z połowy to około −0,301. **Y: DI = 0**, bo 160/160 = 1.
2. **Nie można obliczyć DI.** Znamy jedynie EI; nie przyjmujemy, że nieznany cel jest równy EI.
3. **Nie.** DI porównuje odpowiedź detektora z zapisanym celem, a nie mierzy dawki pacjenta ani nie ocenia całego obrazu.

Źródła: [DICOM PS3.3, Exposure Index Macro](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_10.19.html) i [AAPM, objaśnienie wzoru DI](https://www.aapm.org/meetings/amos2/pdf/59-17262-70888-306.pdf#page=5).

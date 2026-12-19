# Lekcja 2.7. Kiedy preparat stosowano, a kiedy o tym powiedziano?

**Cel:** W fikcyjnym wywiadzie oddzielisz okres zgłaszanego stosowania od daty złożenia relacji i oznaczysz brak daty zamiast ją uzupełniać.

Uzupełnienie [modułu 2.7](../course.md) i [lekcji o zaleceniu a zgłaszanym stosowaniu](2_7_lekcja_zalecenie_a_zgloszone_stosowanie.md). Wszystkie zapisy są fikcyjne. Nie oceniamy dawkowania ani nie proponujemy leczenia.

## Teoria

„Stosowałam preparat od poniedziałku do środy” opisuje zdarzenie. „Powiedziałam o tym w piątek” opisuje moment przekazania informacji. W dokumentacji oba czasy mogą różnić się o dni albo miesiące. Nie należy zamieniać daty wywiadu na datę stosowania.

W HL7 FHIR R5 `MedicationStatement.effective[x]` opisuje czas stosowania, którego dotyczy relacja. `MedicationStatement.dateAsserted` określa datę złożenia relacji przez źródło. Sam zapis relacji nie potwierdza wszystkich dawek ani nie jest zleceniem.

## Przykład rozwiązany

9 marca uczestniczka fikcyjnego wywiadu mówi: „Preparat X stosowałam od 1 do 3 marca”. Zapis: **zgłaszane stosowanie 1–3 marca; relacja z 9 marca**. Nie wpisujemy 9 marca jako końca stosowania. Na podstawie tej wypowiedzi nie odtwarzamy listy dawek.

## Zrób samodzielnie

1. **Karta A:** 12 kwietnia osoba mówi: „Preparat Y stosowałam od 3 do 5 kwietnia”. Podaj okres stosowania i datę relacji.
2. **Karta B:** 12 kwietnia słyszysz: „Preparat Y brałem kiedyś, nie pamiętam kiedy”. Co można umieścić w rubryce daty relacji, a czego nie można wpisać w rubryce czasu stosowania?
3. **Karta C:** w systemie jest tylko data zapisania formularza: 13 kwietnia. Nie podano, kiedy odbyła się rozmowa. Czy data zapisu dowodzi, kiedy złożono relację?

## Odpowiedź i uzasadnienie

1. **3–5 kwietnia** to zgłaszany okres stosowania; **12 kwietnia** to data relacji.
2. **12 kwietnia** to data relacji. Czas stosowania pozostaje **nieustalony**; można zachować informację, że osoba umieszcza go w przeszłości, bez dopisywania okresu.
3. Nie. Zapisanie formularza i złożenie relacji mogą być dwoma osobnymi zdarzeniami. Należy zachować datę zapisu jako datę zapisu, nie traktować jej automatycznie jako daty relacji ani stosowania.

**Źródło:** [HL7 FHIR R5: MedicationStatement.effective[x] i dateAsserted](https://hl7.org/fhir/R5/medicationstatement-definitions.html#MedicationStatement.effective_x_).

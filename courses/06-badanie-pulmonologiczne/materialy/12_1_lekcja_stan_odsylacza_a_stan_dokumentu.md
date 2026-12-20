# Lekcja 12.1. Stan odsyłacza a stan dokumentu

**Cel:** W fikcyjnym rejestrze rozróżnisz, czy aktualny jest odsyłacz do dokumentu, czy zatwierdzono treść samego dokumentu.

Uzupełnienie [modułu 12.1](../course.md) i [lekcji o korekcie treści](12_1_lekcja_korekta_tresci_a_bledny_dokument.md). Nie pracujemy na dokumentacji pacjentów.

## Teoria

W HL7 FHIR R5 rekord `DocumentReference` jest odsyłaczem opisującym dokument. Pole **`status`** dotyczy tego odsyłacza: np. `current` oznacza bieżący odsyłacz, a `superseded` taki, który został zastąpiony. Pole **`docStatus`** opisuje stan treści dokumentu, np. `preliminary` albo `final`. Status odsyłacza sam nie dowodzi zatwierdzenia treści ani zapoznania się z nią.

## Przykład rozwiązany

Rejestr wskazuje dziś plik A, którego treść jest wstępna. Odsyłacz jest **`current`**, treść **`preliminary`**. Dwa określenia nie są sprzeczne: jedno dotyczy linku w rejestrze, drugie etapu pracy z dokumentem.

## Zrób samodzielnie

W każdym przykładzie podaj wartości, które można ustalić, i jedno krótkie uzasadnienie.

1. Odsyłacz B został zastąpiony. Dokument, do którego wskazywał, był kompletny i zatwierdzony.
2. Odsyłacz C jest bieżący i prowadzi do kompletnego, zatwierdzonego dokumentu.
3. Odsyłacz D jest bieżący, ale brakuje informacji o stanie treści. Czy wolno automatycznie przypisać treści znacznik `final` i uznać, że odbiorca ją przeczytał?

## Odpowiedź i uzasadnienie

1. **`status: superseded`, `docStatus: final`** w opisie tego przypadku. Zastąpienie odsyłacza nie zmienia wcześniejszego stanu treści.
2. **`status: current`, `docStatus: final`**. Obie informacje są wprost podane, ale dotyczą różnych obiektów.
3. **Nie.** Wiemy tylko, że `status: current`. Do oceny treści potrzebne jest odrębne potwierdzenie. Ani bieżący odsyłacz, ani oznaczenie treści jako końcowej nie jest potwierdzeniem przeczytania.

**Źródło:** [HL7 FHIR R5: DocumentReference.status i DocumentReference.docStatus](https://www.hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.status).

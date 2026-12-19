# 12.1. Wykonawca a podmiot delegujący w zapisie pochodzenia

**Cel:** w fikcyjnej dokumentacji badania odróżnisz wykonanie czynności technicznej, delegowanie jej i autorstwo opisu.

## Teoria

Zapis pochodzenia odpowiada między innymi na pytanie: „kto uczestniczył w tej konkretnej czynności?”. W zasobie **Provenance** standardu HL7 FHIR R5 pole `agent.who` wskazuje uczestnika zdarzenia, np. osobę albo urządzenie. Opcjonalne `agent.onBehalfOf` wskazuje, kto delegował temu uczestnikowi wykonanie tej czynności. To nie jest pole „miejsce pracy” ani pole „autor treści”. Żeby odpowiedzieć, kto napisał opis, trzeba mieć źródło opisujące autorstwo, nie tylko wpis z importu. Najpierw więc ustal, jakiego działania dotyczy wpis.

## Przykład rozwiązany

Fikcyjny opis **P-01** napisała osoba **A**. Później system **I-1** skopiował ten opis do szkolnego rejestru na podstawie udokumentowanego polecenia organizacji **Z-1**. W zapisie czynności „import P-01” wpisz **I-1** jako `who` i **Z-1** jako `onBehalfOf`. Ani system, ani Z-1 nie stają się przez to autorami opisu. Autorstwo A pochodzi z pierwszego zdania, nie z potwierdzenia importu.

## Ćwiczenie samodzielne

Ułóż trzy papierowe karty z polami: **czynność | wykonawca | kto delegował | co wiemy o autorstwie**. Uzupełnij je z podanych zapisów, niczego nie dopowiadając.

1. System **I-2** przeniósł niezmieniony opis **P-02** do archiwum na udokumentowane polecenie **Z-2**. W materiale szkolnym nie ma informacji o autorze opisu.
2. Pracownik **B** wgrał opis **P-03**. Dziennik techniczny podaje nazwę stanowiska i pracodawcę **Z-3**, lecz nie podaje, kto delegował wgranie ani kto napisał opis.
3. Z osobnego zapisu wynika, że **C** napisała opis **P-04**; jego import wykonało urządzenie **I-4**. Brak danych, kto delegował import. Uzupełnij kartę wyłącznie dla **importu**.

## Odpowiedź i uzasadnienie

| Karta | Czynność | `who` | `onBehalfOf` | Autor opisu |
| --- | --- | --- | --- | --- |
| 1 | Przeniesienie P-02 | I-2 | Z-2 | Nieustalony |
| 2 | Wgranie P-03 | B | Brak danych | Nieustalony |
| 3 | Import P-04 | I-4 | Brak danych | C, z odrębnego zapisu |

W pierwszej karcie jest wprost udokumentowane polecenie, w drugiej sam pracodawca nie dowodzi delegacji. W trzeciej autorstwo i import dotyczą dwóch odrębnych działań. W zgłoszeniu do zespołu napisz „brak danych o delegacji” zamiast „nikt jej nie delegował”; brak pola nie rozstrzyga, co się stało.

To ćwiczenie z czytania fikcyjnych zapisów, nie pełny przykład kodowania FHIR ani wskazówka dotycząca opieki.

- [Program kursu: moduł 12.1](../course.md)
- [HL7 FHIR R5: definicje pól zasobu Provenance](https://www.hl7.org/fhir/R5/provenance-definitions.html#Provenance.agent.who)

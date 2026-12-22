# 2.11. Czy „Tak” oznacza ten sam kod odpowiedzi?

**Cel:** Sprawdzisz, czy fikcyjna odpowiedź kodowana odpowiada dozwolonej opcji formularza, nie myląc kodu z tłumaczeniem lub etykietą.

## Teoria

W odpowiedzi typu `Coding` pole `system` wskazuje słownik, a `code` konkretną pozycję tego słownika. `display` to tekst do pokazania człowiekowi. Gdy porównujesz rzeczywiste kody z opcjami formularza FHIR R5, sam inny tekst `Coding.display` nie zmienia dopasowania kodu. Sam taki sam napis nie zastąpi zgodnego systemu i kodu. Jeżeli dostępny jest tylko napis, nie przedstawiaj go w podsumowaniu jako niezależnie potwierdzonego kodu; FHIR ostrzega, że obliczenia oparte wyłącznie na takim napisie są zwykle niebezpieczne.

W ćwiczeniu oba formularze mają jawnie wskazany ten sam słownik i wersję opcji, więc nie porównujemy wersji terminologii. Rozpoznanie opcji na podstawie kodu nie sprawdza jeszcze, czy użytkownikowi pokazano prawidłowe tłumaczenie. To można skontrolować osobno w interfejsie i definicji formularza.

## Rozwiązany przykład

W fikcyjnym formularzu szkoleniowym dozwolona odpowiedź dla pozycji `notatnik` ma system **S1** i kod **Y**, z polską etykietą „Tak”. Eksport pokazuje **S1/Y**, ale etykietę „Yes” z angielskiej wersji kursu. Dla tej pozycji i tych jawnie ustalonych systemu i wersji odpowiedź dopasowuje się po kodzie. Inna odpowiedź **S2/Y** z napisem „Tak” nie jest automatycznie tą samą opcją, bo pochodzi z innego słownika.

## Zadanie do samodzielnego wykonania

W ćwiczeniu jedna opcja z pozycji `dziennik` ma system **S1**, kod **R**, tekst „Zapisany”. Odczyt eksportu daje:

| Wiersz | System | Kod | Tekst prezentacyjny |
| --- | --- | --- | --- |
| A | S1 | R | Recorded |
| B | S1 | W | Zapisany |
| C | S2 | R | Zapisany |
| D | brak | brak | Zapisany |

Wskaż, które wiersze potwierdzają wybór kodowanej opcji **S1/R**, a które wymagają wyjaśnienia. Czy możesz z wiersza A wywnioskować, jaki dokładnie napis osoba widziała w momencie odpowiedzi?

### Odpowiedź i uzasadnienie

Tylko **A** potwierdza S1/R. **B** ma inny kod mimo zgodnego napisu, **C** inny słownik mimo zgodnego kodu-symbolu i napisu. **D** zachowuje jedynie brzmienie i nie potwierdza tożsamości kodu. W A angielska etykieta w eksporcie jest częścią eksportu; nie mówi sama, jaki tekst był wtedy widoczny. Do tego potrzebna jest informacja o użytym formularzu, jego wersji i sposobie prezentacji.

**Źródła:** HL7 FHIR R5, [`QuestionnaireResponse.item.answer.value[x]`](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html) oraz [`Coding` i ostrzeżenie cod-1](https://hl7.org/fhir/R5/datatypes-definitions.html#Coding). Słowniki i odpowiedzi są fikcyjne, bez danych zdrowotnych.

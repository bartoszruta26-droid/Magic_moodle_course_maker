# 12.1. Tomografia komputerowa — pracownia zakresu opisu

> Uzupełnienie praktyczne [rozdziału teoretycznego w wersji odniesienia](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/blob/8922d760cb102ec0a898b3bdb3927dc86c7b8d16/courses/08-badanie-kardiologiczne/modul-12/12-01/rozdzial.md). Nie zastępuje opracowania głównego. Materiał do recenzji radiologicznej i kardiologicznej; przykłady fikcyjne. Nie wykonujemy badań TK, nie kwalifikujemy do kontrastu i nie dobieramy leczenia.

## 1. Cztery pola bezpiecznego odczytu dokumentu

Konsensus CAD-RADS 2.0 [1] opisuje system raportowania angiografii wieńcowej TK, uwzględniający między innymi cechy zwężeń, obciążenie blaszką oraz dodatkowe oznaczenia. Kategoria ma służyć komunikacji wyników, w powiązaniu z pełnym wnioskiem raportu. Z kolei CAC-DRS [2] dotyczy raportowania zwapnień w TK bez kontrastu. Nie należy traktować obu systemów jako wymiennych. Wykorzystanie jednej liczby bez identyfikacji zastosowanej metody grozi nieporozumieniem. W kursie nie wyznaczamy kategorii, nie stosujemy progów i nie interpretujemy obrazów pacjentów.

| Pole | Co zaznaczyć w modelowej metryce | Czego nie dopisywać |
|---|---|---|
| Metoda | Nazwa badania podana przez autora opisu | Nieznany protokół |
| Zakres | Ocenione struktury i ograniczenia | Wynik fragmentu nieocenionego |
| Miara | Nazwa i jednostka przedstawionej właściwości | Automatyczny przelicznik pomiędzy różnymi miarami |
| Status | Potwierdzony zapis, brak danych lub nieustalony zakres | Samodzielna kwalifikacja medyczna |

```mermaid
flowchart TD
 A[Źródło opisu] --> B[Metoda i zakres]
 B --> C[Miara i jednostka]
 C --> D[Status informacji]
 D --> E[Metryka ograniczeń]
```

## 2. Stacja A. Porównywanie sformułowań

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| TK1 | Punktację zwapnień zapisano ze znakiem procenta jako zwężenie. | Zachowaj pierwotną nazwę i jednostkę. |
| TK2 | Fragment nieocenialny nazwano prawidłowym. | Zapisz brak wiarygodnego wyniku w tym zakresie. |
| TK3 | Ustrukturyzowany raport potraktowano jako kompletną kwalifikację do leczenia. | Nie zastępuje decyzji właściwego zespołu. |
| TK4 | Stary raport przedstawiono jako nową obserwację. | Oznacz datę badania i źródło dokumentu. |
| TK5 | Z samej nazwy badania wyprowadzono pewność o jego pełnym zakresie. | Sprawdź opis rzeczywiście ocenionych obszarów. |
| TK6 | W sytuacji nagłego zagrożenia oczekuje się na wyjaśnienie dokumentacji. | Natychmiast wezwać 112/999. |

## 3. Stacja B. Mianowniki i brakujące dane

W rejestrze 18 fikcyjnych opisów 14 zawiera nazwę metody, 12 pełną nazwę miary, dziewięć oba elementy. Oba: 50%; tylko metoda: pięć; tylko miara: trzy; żadne: jedna. Wskaźniki odnoszą się do obecności pól, nie do jakości obrazowania lub stanu tętnic. W parach opracuj metrykę brakujących informacji i wyjaśnienie w prostym języku. Nie pytamy uczestników o ich wyniki medyczne.

## 4. Stacja C. Interaktywna infografika i samoocena

[H5P: cztery pola opisu tomografii](tomografia.h5p) — cztery aktywne punkty, suwak etapów, autorski GIF 4 klatki/3,2 s bez zapętlenia, trzy pytania decyzyjne z objaśnieniami. Alternatywa tekstowa: metoda, zakres, miara, status oraz karty TK1–TK6. Po dwa punkty za poprawną identyfikację metody, zakresu, miary, statusu i prywatności. Pakiet content-only wymaga sprawdzenia bibliotek, importu, renderowania oraz dostępności w Moodle. 

## Źródła

1. SCCT, ACC, ACR, NASCI. CAD-RADS 2.0, konsensus 2022. [PMID 36436841](https://pubmed.ncbi.nlm.nih.gov/36436841/), EN, odczyt 30.12.2026.
2. SCCT. CAC-DRS: Coronary Artery Calcium Data and Reporting System. [PMID 29793848](https://pubmed.ncbi.nlm.nih.gov/29793848/), EN, odczyt 30.12.2026.

Cel 2500–3500 słów praktyki; niezależna recenzja kliniczna i Moodle otwarte. Odsyłacze bez reprodukcji tabel konsensusu.

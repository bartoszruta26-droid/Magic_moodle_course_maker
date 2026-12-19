# 3.11. Brak jednej składowej nie unieważnia drugiej

**Cel:** zapisać niekompletną fikcyjną obserwację bez wpisywania zera, bez uzupełniania danymi z innej próby i bez utraty dostępnego odczytu.

## Teoria

Niektóre obserwacje składają się z więcej niż jednej wartości. Profil ciśnienia tętniczego HL7 FHIR R5 pokazuje osobne składowe skurczową i rozkurczową. Wartość składowej i przyczyna jej braku to dwa różne pola. Jeśli jedna składowa jest dostępna, brak drugiej opisuje się przy tej drugiej, zamiast usuwać poprawnie zarejestrowaną wartość lub przypisywać brak całej parze bez rozróżnienia.

Dwa odczyty z różnych prób nie tworzą automatycznie jednej pary. Zapis „brak wartości” nie jest ani zerem, ani informacją, że z pewnością nie próbowano dokonać pomiaru. Jeśli przyczyny nie podano, nie dopisuj jej na podstawie domysłu.

## Rozwiązany przykład

W fikcyjnym formularzu o 09:00 próba A ma zapisane **121 mmHg skurczowego**. Składowa rozkurczowa jest niedostępna i zapisana jako błąd odczytu. O 09:15 w innej próbie jest pełna para **119/76 mmHg**. W próbie A pozostaw 121 mmHg przy składowej skurczowej i zapisz brak z podaną przyczyną przy rozkurczowej. Nie pisz „121/0” ani „121/76”, bo żadna z tych par nie pochodzi z próby A.

## Samodzielna praktyka

| Karta | Czas | Skurczowe | Rozkurczowe | Dodatkowa informacja |
|---|---|---|---|---|
| B | 10:00 | brak | 73 mmHg | urządzenie zgłosiło błąd odczytu skurczowego |
| C | 10:12 | 117 mmHg | brak | brak informacji o przyczynie |
| D | 10:21 | 118 mmHg | 75 mmHg | obie wartości pochodzą z jednej próby |

1. Napisz po jednym zdaniu dokumentacji dla B i C, pozostawiając znane wartości we właściwych miejscach.
2. Wskaż jedyną udokumentowaną pełną parę. Czy wolno zestawić 117 i 73 jako parę?
3. Podaj różnicę między zapisami „przyczyna nieznana”, „błąd odczytu” i „nie wykonano”, bez dopisywania takich informacji do kart.

## Odpowiedź i uzasadnienie

1. **B, 10:00:** brak składowej skurczowej z powodu zgłoszonego błędu odczytu; rozkurczowe 73 mmHg. **C, 10:12:** skurczowe 117 mmHg; brak składowej rozkurczowej, przyczyna nieudokumentowana.
2. Jedyna pełna para to **118/75 mmHg z D o 10:21**. Liczby 117 i 73 pochodzą z odrębnych prób, więc nie są parą.
3. Nieznana przyczyna oznacza brak podstaw do jej wskazania; błąd wymaga informacji o błędzie; „nie wykonano” wymaga udokumentowanej informacji, że próby nie było. Ostatniej informacji nie ma na żadnej z kart.

Ćwiczenie o dokumentowaniu, nie instrukcja pomiaru, ocena wartości ani porada kliniczna. Nie przedstawia kompletnej implementacji profilu.

**Źródło:** [HL7 FHIR R5, definicje składowych profilu ciśnienia tętniczego](https://hl7.org/fhir/R5/bp-definitions.html).

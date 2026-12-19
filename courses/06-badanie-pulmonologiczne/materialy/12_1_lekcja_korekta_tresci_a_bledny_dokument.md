# 12.1. Korekta treści a dokument wystawiony omyłkowo

**Cel:** rozróżnić poprawienie błędu w treści ważnego dokumentu od oznaczenia, że cała seria dokumentu powstała omyłkowo.

## Teoria

W HL7 FHIR R5 pole `Composition.status` opisuje stan treści dokumentu. W tej lekcji porównujemy trzy sytuacje:

- **`corrected`**: po zatwierdzeniu dokumentu wprowadzono poprawkę błędu w treści lub w powiązanym wyniku.
- **`appended`**: po zatwierdzeniu dopisano nową treść, lecz wcześniejszej nie zmieniono.
- **`entered-in-error`**: dokument pierwotnie powstał lub został wydany omyłkowo i całej jego serii nie należy uważać za ważną.

Pytanie nie brzmi „czy pojawiła się nowsza wersja?”, lecz „co stało się z treścią i czy seria w ogóle powinna istnieć?”. Te kody nie opisują odbioru dokumentu przez inną osobę ani stanu zdrowia.

## Przykład rozwiązany

W fikcyjnym dokumencie **A-07** dotyczącym właściwego zdarzenia zatwierdzono zapis „przekazano o 14:30”. Ustalono na podstawie ustalonego źródła, że prawidłowy czas to 14:03. Jeżeli nowa wersja poprawia tę treść, właściwe pojęcie w modelu R5 to **`corrected`**. Ten sam błąd pisarski nie powoduje unieważnienia całej serii. Gdyby cały dokument A-07 zamieszczono w niewłaściwej fikcyjnej karcie i ustalono, że ta seria powstała omyłkowo, samo poprawienie godziny nie rozwiązywałoby problemu.

## Praktyka samodzielna

Dopasuj kod do rozstrzygniętego stanu i zapisz po jednym zdaniu uzasadnienia:

1. W prawidłowej karcie zastąpiono błędnie przepisany numer protokołu poprawnym.
2. W prawidłowej karcie dopisano informację o późniejszym potwierdzeniu odbioru. Żadnego istniejącego zdania nie zmieniono.
3. Całą serię utworzono przez pomyłkę w innej fikcyjnej karcie. Ustalono, że ta seria nie stanowi dokumentacji danego zdarzenia.
4. Widać tylko znacznik „wersja 2”. Nie wiadomo, co zrobiono z treścią ani czemu powstała nowa wersja.

## Odpowiedź i uzasadnienie

1. **`corrected`**: wcześniej zatwierdzony dokument pozostaje tym samym ciągiem dokumentacji, zmienia się błędny numer.
2. **`appended`**: doszła nowa informacja, a istniejąca treść jest bez zmian.
3. **`entered-in-error`**: ocena dotyczy całej omyłkowo utworzonej serii, nie pojedynczej literówki.
4. **Za mało danych.** Numer wersji sam nie rozstrzyga, czy dokonano poprawki, dopisano treść, czy oznaczono błąd dotyczący całej serii. Potrzeba opisu zmiany powiązanego z konkretnym dokumentem.

Ćwiczenie opisuje semantykę jednego pola w standardzie R5 na danych fikcyjnych. Nie jest procedurą edycji dokumentacji w konkretnym systemie; nie sugeruje kasowania historii ani zmiany dokumentacji na żywo.

**Źródło:** [HL7 FHIR R5, słownik stanów Composition](https://hl7.org/fhir/R5/codesystem-composition-status.html).

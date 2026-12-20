# 2.11. Powtórzona grupa a wiele odpowiedzi na jedno pytanie w FHIR

**Cel:** rozpoznasz w fikcyjnej karcie danych, kiedy trzeba zachować osobne grupy odpowiedzi, a kiedy kilka odpowiedzi należy do jednego pytania.

## Teoria

W FHIR R5 formularz może dopuszczać powtórzenie grupy lub odpowiedzi na pytanie. Każde wystąpienie **powtarzanej grupy** tworzy oddzielny element `item`. Wewnątrz niego zapisujemy osobne pytania, także jako `item`. Grupa sama nie ma `answer`. Dla **jednego pytania z wieloma odpowiedziami** zapisujemy jeden element pytania, z wieloma pozycjami w `answer`. Ten sam `linkId` pytania w różnych wystąpieniach grupy nie oznacza, że odpowiedzi dotyczą tego samego zdarzenia.

## Rozwiązany przykład

W fikcyjnym formularzu grupa `wpis` powtarza się dla każdego dnia notowania, a pytanie `kanal` o sposób rejestracji pozwala wybrać kilka odpowiedzi. Pierwsze wystąpienie `wpis` obejmuje dzień „poniedziałek” i pytanie `kanal` z dwiema odpowiedziami: „papier” i „aplikacja”. Drugie wystąpienie `wpis` obejmuje dzień „wtorek” i pytanie `kanal` z jedną odpowiedzią: „papier”. W zapisie są **dwie grupy**, w każdej **po jednym** elemencie `kanal`. Złożenie wszystkich kanałów na jedną listę utraciłoby związek z dniem.

## Zrób samodzielnie

W ćwiczeniu `obserwacja` może się powtarzać, `pora` ma jedną odpowiedź w każdej obserwacji, a `zrodlo` może mieć kilka. Dane: rano — „relacja”, „dziennik”; wieczorem — „relacja”.

1. Ile potrzebujesz elementów grupy `obserwacja`, ile elementów `zrodlo` i ile pozycji `answer` w każdym z nich?
2. Ktoś wpisał wszystkie trzy źródła w jednym `zrodlo.answer`, a pory zostawił osobno. Jakiej pary informacji nie można już odtworzyć?
3. Czy można dodać listę `answer` bezpośrednio do grupy `obserwacja`, obok jej pytania `pora`?

### Odpowiedź i uzasadnienie

1. **Dwie grupy** i **dwa elementy `zrodlo`**, po jednym w każdej grupie. Poranny ma **dwie odpowiedzi**, wieczorny **jedną**.
2. Nie da się pewnie przypisać każdego źródła do jego pory. Na przykład z płaskiej listy nie wynika już, czy „dziennik” dotyczył rana, czy wieczoru.
3. **Nie.** Grupa zawiera zagnieżdżone pozycje, nie listę własnych odpowiedzi. Odpowiedzi należą do odpowiadających im pytań.

To ćwiczenie ze struktury zapisu, nie gotowy formularz kliniczny. Źródło: [HL7 FHIR R5, QuestionnaireResponse.item](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.item).

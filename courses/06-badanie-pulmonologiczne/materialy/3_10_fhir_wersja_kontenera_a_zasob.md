# 3.10. Dokumentacja badania: wersja karty i lokalny odnośnik

**Cel:** uczestnik potrafi wskazać, z której wersji fikcyjnej karty pochodzi opis urządzenia.

## Teoria
W HL7 FHIR R5 zasób zawarty (contained) jest częścią zasobu nadrzędnego. Odnośnik z # odnosi się do lokalnego identyfikatora, a zasób zawarty nie ma samodzielnego meta.versionId. Historyczny odnośnik może wskazywać wersję zasobu nadrzędnego wraz z fragmentem. Nie jest to samodzielna wersja urządzenia. Potwierdzenie późniejszej wersji nie potwierdza treści wcześniejszej.

## Przykład rozwiązany
W fikcyjnej karcie Observation/x wersja 1 ma zawarty #d1 z etykietą „A”; wersja 2 ma #d1 z etykietą „B”. Adres Observation/x/_history/1#d1 wskazuje etykietę A, a Observation/x/_history/2#d1 etykietę B, jeśli odpowiednie wersje rzeczywiście odczytano. Nie wolno dopisać /_history/1 po fragmencie.

## Praktyka
Na kartach ćwiczeniowych:
- Observation/p, wersja 3: #m opis „X”
- Observation/p, wersja 4: #m opis „Y”
- Observation/q, wersja 3: #m opis „Z”
- wersja 2 Observation/p nie została dostarczona.

Oceń: 1) Observation/p/_history/3#m; 2) Observation/p/_history/4#m; 3) Observation/q/_history/3#m; 4) Observation/p/_history/2#m; 5) Observation/p#m/_history/3. Które można odczytać z otrzymanych kart? Napisz krótkie zdanie dokumentacji porównania.

## Odpowiedź
1=X; 2=Y; 3=Z. W 4 adres jest poprawnie zbudowany, lecz treść niezweryfikowana; 5 jest niepoprawnym sposobem adresowania historii zasobu zawartego. Zmiana X→Y została zauważona między wersjami karty p, ale nie dowodzi zmiany fizycznego urządzenia. Zachowujemy identyfikator karty, wersję i fragment osobno.

Źródło: [HL7 FHIR R5 References, Contained Resources](https://hl7.org/fhir/R5/references.html#contained). Papierowe, fikcyjne karty, bez połączenia z systemem.

# 2.11. Kto odpowiadał, a kto zapisał kwestionariusz?

Moduł 2 · Dokumentacja wywiadu · 10 minut  
[Wróć do programu](../course.md)

**Cel:** rozdzielisz osobę, której dotyczy kwestionariusz, źródło odpowiedzi i osobę rejestrującą odpowiedzi w systemie.

## Teoria

W HL7 FHIR R5 `QuestionnaireResponse.subject` mówi, **czego lub kogo dotyczą odpowiedzi**. `source` wskazuje, **kto udzielił odpowiedzi**, a `author` wskazuje, **kto je odebrał i zapisał**. Role mogą być wspólne w formularzu wypełnianym samodzielnie, ale nie muszą. Sama obecność tabletu nie czyni go źródłem odpowiedzi: jeżeli tylko umożliwia ich rejestrację, nie przypisuj mu odpowiedzi, które podał człowiek. Nie wnioskuj też, kto odpowiedział, z samego braku pola `source`.

## Przykład rozwiązany

Fikcyjna osoba A jest opisywana w kwestionariuszu. Opiekunka B odpowiada, a osoba prowadząca wywiad C wpisuje jej odpowiedzi na tablecie. **Subject = A, source = B, author = C**. Tablet jest narzędziem wprowadzania danych, a nie rozmówcą.

## Zrób samodzielnie

1. Osoba D odpowiada o sobie i samodzielnie wpisuje odpowiedzi do formularza. Przypisz trzy role.
2. W zapisie o osobie E wskazano autora F. Nie odnotowano, kto odpowiadał. Czy można przypisać odpowiedzi E albo F tylko na tej podstawie?
3. W syntetycznej notatce „O osobie G odpowiadał opiekun H, a odpowiedzi wpisała osoba I” zapisano tablet jako `source`. Popraw przypisanie ról i wyjaśnij dlaczego.

**Odpowiedź:** 1. D pełni wszystkie trzy role: jest opisywana, odpowiada i wpisuje. 2. Nie. Wiemy, że E jest opisywana, a F zapisuje; źródło pozostaje nieznane. 3. **Subject = G, source = H, author = I**. Tablet tylko pomógł w rejestracji, nie ustalił odpowiedzi.

Ćwiczenie porządkuje dokumentację na fikcyjnych danych i nie dotyczy interpretacji klinicznej. Źródło: [HL7 FHIR R5, QuestionnaireResponse: definicje pól](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html).

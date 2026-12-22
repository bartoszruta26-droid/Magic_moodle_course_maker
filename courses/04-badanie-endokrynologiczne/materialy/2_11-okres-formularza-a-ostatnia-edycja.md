# 2.11 · Okres używania formularza a data zmiany odpowiedzi

**Cel:** odróżnisz okres aktywnego stosowania określonej wersji formularza od daty ostatniej edycji konkretnej odpowiedzi.

## Teoria

W HL7 FHIR R5 `Questionnaire.effectivePeriod` opisuje okres, w którym treść formularza była lub ma być aktywnie używana. To cecha definicji, nie pojedynczej odpowiedzi. Jeśli podano początek i koniec, granice typu `Period` są włączone przy odpowiedniej dokładności zapisu.

`QuestionnaireResponse.authored` jest czasem ostatniej zmiany odpowiedzi przez użytkownika, np. poprawienia wpisu lub zmiany statusu. Odpowiedź powinna wskazywać właściwą definicję formularza w `QuestionnaireResponse.questionnaire`. Daty ostatniej zmiany nie używaj jako zamiennika brakującej daty zebrania pierwszej odpowiedzi. Nie przypisuj też wersji wyłącznie na podstawie tej daty.

## Rozwiązany przykład

Wersję A szkoleniowego formularza stosowano od 1 do 20 kwietnia włącznie; od 21 kwietnia przewidziano wersję B. Wiadomo, że uczestnik odpowiedział 19 kwietnia na wersji A. Poprawił literówkę 22 kwietnia, co zapisano w `authored`. Dzień 22 kwietnia jest po okresie A, ale dotyczy edycji, nie pierwszej odpowiedzi. Nadal zapis opisuje wersję A, jeśli właśnie do niej odsyła.

## Zadanie

W fikcyjnym rejestrze wersja C ma `effectivePeriod` od 4 do 12 maja włącznie. Wersja D jest planowana od 13 maja. Zapis X wskazuje C i ma `authored` z 12 maja. Zapis Y wskazuje C i ma `authored` z 14 maja. Brakuje daty pierwszego zebrania obu odpowiedzi.

1. Czy 12 maja należy do okresu C?
2. Czy 14 maja dowodzi, że Y od początku zebrano poza okresem C albo w wersji D?
3. Jakiego dodatkowego zapisu poszukasz, aby to sprawdzić?

## Odpowiedź i uzasadnienie

1. Tak. Zapisano koniec 12 maja, a granica jest włączona.
2. Nie. Ostatnia edycja Y jest po okresie C, ale mogła być korektą wcześniejszej odpowiedzi. Wskazany formularz to C; późniejsza edycja nie przepisuje odsyłacza na D.
3. Poszukaj pierwotnego zapisu zebrania odpowiedzi albo wcześniejszej, wiarygodnej wersji z datą i wskazaniem formularza. Jeżeli brak tych danych, oznacz datę pierwszego zebrania jako nieustaloną. Nie wstawiaj w jej miejsce daty końca okresu ani późniejszej edycji.

Źródła: [HL7 FHIR R5, Questionnaire.effectivePeriod](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.effectivePeriod), [QuestionnaireResponse.authored](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.authored) oraz [typ Period](https://hl7.org/fhir/R5/datatypes.html#Period). Materiał dotyczy fikcyjnej dokumentacji i nie określa zasad klinicznych ani uprawnień systemu.

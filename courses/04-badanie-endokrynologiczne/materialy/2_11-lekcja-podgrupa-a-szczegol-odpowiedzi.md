# 2.11. Pytanie w grupie a szczegół konkretnej odpowiedzi

**Cel:** rozpisz fikcyjną odpowiedź na kwestionariusz tak, aby szczegół nie odłączył się od odpowiedzi, której dotyczy.

## Teoria

W HL7 FHIR R5 grupa w `QuestionnaireResponse` może zawierać pytania w `item.item`. Jeżeli jednak pytanie szczegółowe należy do konkretnej odpowiedzi, umieszcza się je pod tą odpowiedzią: `item.answer.item`. Reguła `qrs-1` wyklucza równoczesne użycie `item` i `answer` jako pól obok siebie w tym samym elemencie odpowiedzi. Przy pytaniu z kilkoma odpowiedziami każda może mieć własne szczegóły. To pozwala zachować ich powiązanie, nawet gdy zmieni się kolejność odpowiedzi.

## Rozwiązany przykład

W grupie „Sposób zapisu” są pytania „Gdzie prowadzisz notatki?” i „Czy zapisujesz datę?”. Na pierwsze pytanie padają dwie odpowiedzi: papier i aplikacja. Dopowiedzenie „od czerwca” dotyczy wyłącznie aplikacji. Oba pytania należą do grupy, ale dopowiedzenie musi być potomkiem odpowiedzi „aplikacja”, nie dodatkową pozycją całej grupy.

## Zadanie

Makieta formularza dopuszcza dwa warianty prowadzenia dziennika. Na pytanie „Nośnik” wpisano „zeszyt” z dopowiedzeniem „wieczorem” i „aplikacja” z dopowiedzeniem „rano”. W tej samej grupie jest osobne pytanie „Czy daty zapisano?” z odpowiedzią „tak”. Zapisz strukturę w postaci drzewa. Co stracimy, jeśli obie pory przesuniemy do zwykłych pozycji grupy?

## Odpowiedź i uzasadnienie

- Grupa „Dziennik” → pytanie „Nośnik” oraz pytanie „Czy daty zapisano?” jako dzieci grupy.
- „Nośnik” ma dwie pozycje w `answer`: „zeszyt” → `answer.item` z porą „wieczorem” oraz „aplikacja” → `answer.item` z porą „rano”.
- „Czy daty zapisano?” ma osobną odpowiedź „tak”. Wyniesienie obu pór do grupy utraciłoby jawny związek każdej pory z nośnikiem; kolejność na ekranie go nie zastępuje.

Źródło: [HL7 FHIR R5: QuestionnaireResponse.item.answer.item i qrs-1](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.item.answer.item). Drzewo jest dydaktycznym szkicem, nie gotowym zasobem klinicznym.

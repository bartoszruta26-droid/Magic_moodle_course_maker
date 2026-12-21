# 2.11. Brzmienie pytania a zapisana odpowiedź

**Cel:** w fikcyjnej karcie wywiadu odróżnisz tekst pytania widzianego przez rozmówcę od treści jego odpowiedzi i od brzmienia w aktualnym szablonie.

## Teoria

W HL7 FHIR R5 pole QuestionnaireResponse.item.text może zachować tekst pytania lub nagłówka grupy. Jest opcjonalne i pomaga odczytać kartę bez szablonu. Powinno odpowiadać tekstowi powiązanej pozycji wyświetlonemu przy wypełnianiu; aktualny szablon mógł od tego czasu się zmienić. Odpowiedź jest w osobnym polu item.answer.value[x]. LinkId pomaga wskazać odpowiadającą pozycję w formularzu, ale sam nie przechowuje treści pytania. Nie należy po cichu zastępować historycznego tekstu nowszą etykietą, zwłaszcza gdy zmienia ona znaczenie odpowiedzi.

## Rozwiązany przykład

W fikcyjnym formularzu odpowiedzi zapisano item.text „Czy otrzymano instrukcję przed spotkaniem?” i valueBoolean = true. W aktualnym szablonie przy tym samym linkId widnieje „Czy przeczytano instrukcję przed spotkaniem?”. Można powiedzieć, że w karcie zapisano „tak” przy pytaniu o otrzymanie. Nie można z tego wyprowadzić potwierdzenia przeczytania.

## Zadanie

Karta A ma zapisany tekst „Czy pokazano formularz?” i valueBoolean = false. Karta B ma ten sam linkId i valueBoolean = false, ale nie zawiera item.text; starego szablonu nie odnaleziono. Aktualny szablon pyta „Czy wypełniono formularz?”. Zapisz po jednym zdaniu, które właściwie opisuje A i B. Czy obie karty dokumentują, że formularza nie wypełniono?

## Odpowiedź i uzasadnienie

- **A:** „W karcie zapisano «nie» przy pytaniu, czy pokazano formularz”. Nie jest to odpowiedź na nowe pytanie o wypełnienie.
- **B:** „Zapisano wartość false, ale brzmienia pytania użytego w tej karcie nie potwierdzono”. Brak opcjonalnego tekstu nie oznacza braku odpowiedzi, ale bez historycznego źródła nie rozstrzygamy jej znaczenia.
- **Nie.** Identyczny linkId i identyczna wartość nie uzasadniają odczytu obu kart jako odpowiedzi na aktualny tekst. Do interpretacji B potrzebny jest odpowiedni historyczny szablon lub inne wiarygodne źródło brzmienia.

Źródło: [HL7 FHIR R5, QuestionnaireResponse.item.text i item.answer](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.item.text).

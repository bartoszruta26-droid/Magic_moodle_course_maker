# 12.1. Późniejszy zapis: które pole naprawdę się zmieniło?

**Cel:** Na podstawie dwóch dostępnych wersji sporządzisz krótką notatkę o zmianie, nie zgadując zawartości wersji niedostępnej.

## Teoria

Godzina aktualizacji rekordu nie wskazuje zmienionego pola. W FHIR odsyłacz z `/_history/` identyfikuje konkretną wersję. Jeżeli masz dwa odczyty tego samego zasobu, porównuj odpowiadające sobie pola. Zapisz osobno rzeczową wartość, jednostkę, komentarz i metadane. Jeżeli widzisz jedynie wyciąg, możesz powiedzieć „bez zmiany w tych polach”, ale nie „cała treść bez zmian”. Dwa odczyty pokazują różnicę między nimi, nie każdą czynność wykonaną pomiędzy nimi.

## Przykład rozwiązany

Fikcyjna wersja A wpisu `Observation/proba-9` zawiera wartość 18 jednostek umownych i komentarz „próba 1”. Wersja B tego samego wpisu zawiera 18 w tej samej jednostce i komentarz „próba 2”. Poprawna notatka brzmi: „Między A i B zmienił się komentarz. Wartość i jednostka w udostępnionych polach pozostały takie same”. Nie wynika z tego, czy rzeczywiście powtórzono pomiar; zmiana komentarza mogła być korektą opisu.

## Ćwiczenie samodzielne

Zespół ma poniższy fikcyjny wyciąg jednej obserwacji. Wszystkie odczyty dotyczą tego samego identyfikatora; kolejność A, B, C potwierdził wykaz źródła.

| Wersja | Ostatnia aktualizacja | Wartość i jednostka | Komentarz |
| --- | --- | --- | --- |
| A | 08:10 | 24 j.u. | „Próba szkolna” |
| B | 08:32 | Nie udostępniono | Nie udostępniono |
| C | 09:05 | 22 j.u. | „Próba szkolna” |

Zapisz, co różni A i C. Czy możesz wskazać godzinę zmiany wartości albo potwierdzić, że komentarz nigdy nie zmieniał się po drodze? Podaj odsyłacz potrzebny do sprawdzenia wersji B dla zasobu `Observation/proba-7`.

## Odpowiedź i uzasadnienie

„W udostępnionych wersjach A i C wartość różni się o −2 j.u.; widoczna jednostka i komentarz są takie same”. Nie wiemy, czy wartość 22 pojawiła się już w B, ani czy komentarz był chwilowo inny. Godziny 08:32 i 09:05 nie przypisują żadnej z tych zmian do konkretnego pola. Do odczytu B służy `Observation/proba-7/_history/B`, jeśli historia jest dostępna; bez niej wniosek pozostaje ograniczony do A i C. Różnica zapisów nie dowodzi zmiany stanu badanej osoby.

Źródło: [HL7 FHIR R5, odsyłacze do konkretnej wersji](https://hl7.org/fhir/R5/references.html). Wszystkie dane są fikcyjne i nie służą ocenie klinicznej.

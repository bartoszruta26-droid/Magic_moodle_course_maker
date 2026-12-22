# 3.10. Odsyłacz do wyniku bieżącego czy do wersji użytej w podsumowaniu?

**Cel:** wybierzesz odsyłacz odpowiedni do dwóch pytań: „co jest zapisane teraz?” i „z której wersji korzystano przy sporządzaniu podsumowania?”.

## Teoria

W FHIR zapis `Observation/identyfikator` wskazuje zasób, nie konkretną wersję. Odczyt tego adresu w serwisie FHIR zwraca wersję bieżącą, jeśli jest dostępna. Zapis `Observation/identyfikator/_history/wId` wskazuje jedną wersję. Taki odsyłacz przydaje się w dokumentacji pochodzenia danych. Identyfikatora wersji nie traktuj jako daty ani dowodu kolejności. Sam odsyłacz nie gwarantuje też, że odbiorca ma dostęp do historycznego zapisu.

## Rozwiązany przykład

W fikcyjnym podsumowaniu badania użyto zapisu oddychania z wersji `vA` zasobu `Observation/proba-1`. Rejestr wskazuje, że później opublikowano poprawioną wersję `vB`. Osoba odtwarzająca podstawę podsumowania szuka `Observation/proba-1/_history/vA`. Osoba szukająca bieżącego zapisu używa `Observation/proba-1`. Te dwa odsyłacze mogą dziś zwrócić różną treść. Nie oznacza to, że wykonano dwa badania.

## Ćwiczenie samodzielne

Zespół otrzymał fikcyjne podsumowanie z odsyłaczem `Observation/proba-2/_history/q7`. W widoku bieżącym ten sam zasób ma wersję `a2` i inną adnotację. W kopii eksportu nie ma treści wersji `q7`.

1. Której wersji dotyczy odsyłacz z podsumowania, a którą pokazuje widok bieżący?
2. Czy na podstawie samych nazw `q7` i `a2` da się ustalić datę zmiany?
3. Co zapiszesz, jeśli wersja historyczna jest niedostępna i nie możesz porównać adnotacji?

## Odpowiedź i uzasadnienie

1. Odsyłacz wskazuje `q7`; bieżący widok pokazuje `a2`. Dla odtworzenia podstawy podsumowania nie wolno podstawić `a2` jako zamiennika.
2. Nie. Datę trzeba ustalić z wiarygodnej historii zapisu, nie z liter lub cyfr w identyfikatorze wersji.
3. „Podsumowanie odsyła do wersji q7. Treści tej wersji nie udało się potwierdzić w dostępnym eksporcie; dostępna wersja bieżąca a2 nie jest dowodem treści wcześniejszego zapisu”. Brak dostępu nie dowodzi, że zapis nigdy nie istniał.

To ćwiczenie z bezpiecznego odczytu dokumentacji, nie interpretacji klinicznej ani pracy na prawdziwym serwerze.

**Źródła:** [HL7 FHIR R5: odsyłacze wersjonowane](https://hl7.org/fhir/R5/references.html#literal), [HL7 FHIR R5: odczyt bieżący i odczyt wersji](https://hl7.org/fhir/R5/http.html#vread).

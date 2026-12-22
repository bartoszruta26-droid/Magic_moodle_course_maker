# 12.6 · Czy plan zastępuje wcześniejszy, czy jest częścią większego?

**Cel:** rozróżnisz trzy relacje planu w zapisie FHIR R5: zastąpienie poprzedniego planu, przynależność do większego planu i realizację nadrzędnego zamierzenia. Wszystkie rekordy są fikcyjne i dotyczą obiegu dokumentów, nie postępowania klinicznego.

## Teoria

To, że dwa plany dotyczą tej samej osoby lub mają podobny tytuł, nie wyjaśnia ich związku. W FHIR R5 nowe `CarePlan` może wskazać przez `replaces` zakończony lub przerwany plan, którego funkcję przejmuje. Przez `partOf` wskazuje większy plan, którego jest składnikiem. Przez `basedOn` wskazuje nadrzędne zamierzenie lub zlecenie, które realizuje w całości lub części. Czytaj strzałkę od planu, który zawiera pole, do rekordu wskazanego przez pole. Sam odsyłacz nie jest dowodem wykonania czynności ani nie pozwala przepisać stanu jednego rekordu do drugiego.

## Przykład rozwiązany

Plan „Kontakt B” przejmuje funkcję zakończonego „Kontaktu A”. W rekordzie B zapisz `replaces → Kontakt A`. Jeżeli „Kontakt B” stanowi równocześnie etap większego „Planu O”, rekord B wskazuje również `partOf → Plan O`. Z pierwszej strzałki nie wynika, że B zakończono, a z drugiej nie wynika, że większy plan zastąpił A. Odpowiadają na różne pytania.

## Ćwiczenie samodzielne

„Plan W” obejmuje cały fikcyjny obieg dokumentów. „Plan F2” jest jego etapem i przejmuje funkcję zamkniętego „Planu F1”. Wykonuje też część odrębnego „Zlecenia Z”, które przewiduje uporządkowanie wszystkich materiałów. Narysuj trzy strzałki z rekordu F2. W podglądzie nie ma stanu F2 ani potwierdzenia wykonania żadnej czynności. Czy możesz oznaczyć F2 lub zlecenie jako wykonane?

## Odpowiedź i uzasadnienie

- `F2.partOf → W`: F2 jest etapem większego planu.
- `F2.replaces → F1`: F2 przejmuje funkcję zamkniętego planu, nie odwrotnie.
- `F2.basedOn → Z`: F2 odpowiada na część zlecenia. Nie jest ono zastępowanym planem.

Nie zaznaczaj żadnego rekordu jako wykonanego na podstawie tych strzałek. Do oceny stanu sprawdź stan właściwego rekordu oraz, gdy potrzebujesz dowodu działania, osobny zapis jego wykonania. Brak podglądu nie dowodzi, że działania nie było.

Źródło: [HL7 FHIR R5, CarePlan: basedOn, replaces i partOf](https://hl7.org/fhir/R5/careplan-definitions.html#CarePlan.basedOn).

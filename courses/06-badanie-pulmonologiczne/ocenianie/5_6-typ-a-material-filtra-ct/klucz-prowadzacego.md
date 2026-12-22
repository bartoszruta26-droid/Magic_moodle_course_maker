# Klucz prowadzącego. Typ a materiał filtra CT (8 pkt)

A: typ FLAT jest zapisany; dla ORIGINAL i typu innego niż NONE materiał jest wymagany, ale go brakuje. B: typ jest zapisany jako NONE; warunek wymagający materiału nie zachodzi. C: brakuje wymaganego typu; dopóki go nie odczytano, nie wiadomo, czy w tej ramce musiał wystąpić materiał. D: przy DERIVED w obu polach pochodzenia te informacje nie są obowiązkowe według omawianych warunków; ich brak nie pozwala wnioskować o filtrze.

Tylko B ma jawną deklarację NONE. Brak danych nie jest deklaracją, a typ FLAT w A wręcz wskazuje inaczej. Dla A sprawdzamy materiał w źródłowym opisie tej ramki. Dla C najpierw potwierdzamy typ; jeśli jest inny niż NONE, sprawdzamy również materiał. Żadnej wartości nie kopiujemy automatycznie z innej ramki.

- 1 pkt: A oceniono jako brak wymaganego materiału.
- 1 pkt: B rozpoznano jako brak obowiązku podania materiału.
- 1 pkt: C rozpoznano jako brak wymaganego typu i nie rozstrzygnięto warunku materiału.
- 1 pkt: D poprawnie oceniono przy podanych wartościach DERIVED.
- 1 pkt: wskazano B jako jedyną jawną deklarację NONE.
- 1 pkt: rozróżniono brak atrybutu, jawne NONE i istniejące FLAT.
- 1 pkt: dla A wskazano weryfikację materiału u źródła.
- 1 pkt: dla C wskazano odczyt typu, a przy typie innym niż NONE również materiału.

[Źródło: DICOM PS3.3, CT X-Ray Details Macro](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_C.8.15.3.9.html). Dane fikcyjne; bez importu do Moodle.

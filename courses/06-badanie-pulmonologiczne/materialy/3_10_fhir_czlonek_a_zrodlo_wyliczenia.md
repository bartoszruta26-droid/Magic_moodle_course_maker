# 3.10. Członek zestawu to niekoniecznie źródło wyliczenia

**Cel:** Na podstawie dwóch typów odsyłaczy rozdzielisz wykaz obserwacji w zestawie od wykazu źródeł wyniku pochodnego.

## Teoria

W HL7 FHIR R5 pole `Observation.hasMember` opisuje, które zasoby należą do grupy. Pole `Observation.derivedFrom` wskazuje zasoby, na których oparto daną obserwację. Samo zestawienie dwóch pozycji w grupie nie dowodzi, że użyto ich we wspólnym obliczeniu. Odsyłacz do źródła nie przenosi go automatycznie do grupy i nie podaje wzoru. Czytaj typ odsyłacza i jego kierunek: od grupy do członka albo od wyniku do materiału źródłowego.

## Rozwiązany przykład

W szkolnej dokumentacji badania przedmiotowego zestaw G wskazuje przez `hasMember` obserwacje P i W. Wynik W wskazuje przez `derivedFrom` obserwacje P i R. P jest zarówno członkiem G, jak i źródłem W w tym zapisie; R jest źródłem W, lecz nie jest na liście członków G. W zestawie są dwa jawne odniesienia do członków, nie trzy. Nie da się z tych odsyłaczy odtworzyć wzoru W.

## Ćwiczenie samodzielne

Zestaw K ma `hasMember → [a, b, wynik]`. Obserwacja **wynik** ma `derivedFrom → [a, c]`. Dostępny wyciąg pokazuje typy odsyłaczy i identyfikatory, bez wartości liczbowych i bez opisu metody.

1. Wypisz jawnych członków K i źródła wyniku w dwóch osobnych wierszach.
2. Czy b można uznać za wskazane źródło, a c za jawnego członka? Czy wiadomo, czy wynik jest sumą?
3. Po odczycie widzisz ponownie identyfikator a na obu listach. Czy są to dwie obserwacje, czy dwie relacje do tego samego zasobu? Przyjmij, że oba odsyłacze wskazują ten sam adres zasobu.

## Odpowiedź i uzasadnienie

- **Członkowie K:** a, b i wynik. **Wskazane źródła wyniku:** a oraz c.
- b nie występuje jako jawne źródło, a c nie występuje jako jawny członek. Nie wnioskujemy, że b na pewno nigdy nie użyto: opisujemy tylko udostępniony zapis. Suma nie wynika z `derivedFrom`; do potwierdzenia rachunku potrzebna jest metoda i właściwe dane źródłowe.
- a to jeden zasób w dwóch relacjach. Nie licz go jako dwóch obserwacji i nie zastępuj listy członków zbiorem obu list.

Źródła: [HL7 FHIR R5: hasMember](https://hl7.org/fhir/R5/observation-definitions.html#Observation.hasMember) oraz [derivedFrom](https://hl7.org/fhir/R5/observation-definitions.html#Observation.derivedFrom). Materiał ćwiczy dokumentowanie na fikcyjnych danych, a nie interpretację kliniczną.

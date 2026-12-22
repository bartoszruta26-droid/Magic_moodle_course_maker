# 3.10. Klucz: kanały i przesunięcia czasowe

1. Dla P: przy 0 ms A=5, B=19; przy 40 ms A=6, B=18; przy 110 ms A=7, B=20. Odstępy wynoszą 40 i 70 ms.
2. W obu przypadkach oczekujemy 3 × 2 = 6 wartości. P ma 6, Q ma 5. Zgłoś niespójny zapis i poproś o oryginalną serię lub potwierdzenie, której pozycji dotyczy brak. Nie ma gwarancji, że brakuje końcowej wartości B: bez informacji o miejscu ubytku dalsze przypisanie kanałów może być błędne.
3. Zero byłoby dopisaną wartością liczbową. Ponadto stały krok 40 ms umieściłby trzeci pomiar w 80 ms, nie w 110 ms. FHIR R5 wymaga w tym miejscu wyboru między `interval` i `offsets`, nie ich łączenia.

## Rubryka (8 pkt)

- 3 pkt: po 1 pkt za każdą poprawną parę P w określonym momencie.
- 1 pkt: za oba odstępy.
- 2 pkt: 1 pkt za oczekiwane 6 i rozpoznanie braku w Q, 1 pkt za niedopisywanie konkretnej pozycji bez podstawy oraz wskazanie weryfikacji.
- 2 pkt: 1 pkt za odrzucenie dopisywania zera, 1 pkt za odrzucenie łączenia pól i uzasadnienie różnicą 80 wobec 110 ms.

Źródło: [HL7 FHIR R5, SampledData.offsets i sdd-1](https://hl7.org/fhir/R5/datatypes-definitions.html#SampledData.offsets).

# Klucz prowadzącego: energia źródła a typ wyniku (8 pkt)

1. A to VMI. 73 keV jest równoważną energią tego obrazu, nie parametrem lampy ani energią przedziału detektora.
2. B to MAT_MODIFIED. Przy potwierdzonym źródle VMI 73 keV zanotowana wartość opisuje źródło. Taka sama liczba nie czyni wyniku B drugim VMI.
3. Dla C sprawdź kompletne metadane właściwe dla ramki, w tym właściwą sekwencję i (0018,937C). Wyciąg nie przesądza wyniku. Jeśli komplet nie zawiera wymaganej wartości dla VMI, ten konkretny warunek nie jest spełniony.
4. Najpierw ustal rodzaj obiektu lub ramki i odczytaj typ w odpowiedniej pozycji. Następnie sprawdź warunek pola energii i przy obrazie pochodnym rolę potwierdzonego VMI źródłowego. Zaliczone pole nie waliduje całej instancji, jakości obrazu ani użyteczności klinicznej.

## Kryteria
- 2 pkt: po 1 pkt za typ A i poprawną rolę energii.
- 2 pkt: po 1 pkt za typ B i interpretację energii jako energii źródła, bez utożsamiania typów.
- 2 pkt: 1 pkt za weryfikację pełnych danych zamiast zgadywania, 1 pkt za konsekwencję potwierdzonego braku.
- 2 pkt: 1 pkt za kontrolę typu przed interpretacją energii, 1 pkt za ograniczenie zakresu walidacji.

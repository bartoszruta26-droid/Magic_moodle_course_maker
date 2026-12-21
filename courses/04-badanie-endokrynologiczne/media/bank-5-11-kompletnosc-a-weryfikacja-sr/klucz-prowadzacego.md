# Endokrynologia 5.11. Klucz: kompletność i weryfikacja DICOM SR

- **Completion Flag (0040,A491)** opisuje szacowany stopień kompletności raportu. **Verification Flag (0040,A493)** dotyczy poświadczenia dokumentu przez osobę biorącą odpowiedzialność za treść. Jedno nie zastępuje drugiego.
- **B** ma sprzeczną parę. Standard pozwala użyć `VERIFIED` tylko wtedy, gdy kompletność ma wartość `COMPLETE`. Fikcyjny wpis weryfikującego nie naprawia tej sprzeczności.
- **C** ma dopuszczalną parę, ale przy `VERIFIED` potrzebna jest **Verifying Observer Sequence (0040,A073)** z co najmniej jedną pozycją. Nie zmieniaj flagi lub treści samodzielnie tylko po to, aby wpis wyglądał na zgodny.
- **A:** „Raport oznaczono jako kompletny, bez poświadczenia weryfikacji”. **D:** „Raport oznaczono jako częściowy i niezweryfikowany”. To opis podanych pól, nie wniosek o poprawności treści ani o finalności. DICOM ma osobne pole `Preliminary Flag`.

| Obszar | Kryterium | Punkty |
| --- | --- | ---: |
| Teoria | Po 1 za poprawne znaczenie obu flag | 0–2 |
| Sprzeczność | 1 za wskazanie B, 1 za regułę `VERIFIED` tylko z `COMPLETE` | 0–2 |
| Brak sekwencji | 1 za wskazanie C, 1 za wymagany element | 0–2 |
| Notatka | Po 1 za wierny opis A i D bez nieuzasadnionych wniosków | 0–2 |

Źródło: [DICOM PS3.3, C.17.2 — SR Document General Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.17.2.html).

# Klucz prowadzącego – 5.6 (8 pkt)

- 1 pkt: pięć zdarzeń odczytu (trzy A i dwa B).
- 1 pkt: cztery unikatowe odczytane adresy A:1, A:4, B:2, B:5; A:4 nie liczy się dwukrotnie.
- 1 pkt: A ma dokładnie 5 klatek, B ma co najmniej 5; odczyt największego numeru nie ustala pełnej liczności B.
- 1 pkt: dolna granica A+B to 5+5=10, ponieważ to rozłączne instancje.
- 1 pkt: niezweryfikowany odsyłacz C:7 jest deklaracją adresu, nie potwierdzonym odczytem; nie dodajemy 7 na tej podstawie.
- 1 pkt: brak odczytu C nie jest dowodem braku klatek ani nieistnienia instancji.
- 1 pkt: po potwierdzonym odczycie C:7 dolna granica A+B+C to 5+5+7=17.
- 1 pkt: odczytano pięć różnych adresów (dodatkowo C:7); całkowita liczność nadal nie jest znana, bo B i C mają tylko dolną granicę.

**Informacja zwrotna:** jeżeli uczestnik użył liczby odczytów jako liczby klatek, niech najpierw wypisze unikatowe pary, a potem osobno dla każdej instancji odnotuje znaną pełną liczność lub potwierdzoną dolną granicę. Dopuszczalne równoważne zapisy nierówności i wyjaśnienia. Źródło: [DICOM PS3.3, C.18.4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.4.html).

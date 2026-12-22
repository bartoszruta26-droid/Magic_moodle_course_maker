# 5.6. Przeliczenie pikseli wspólne dla obrazu albo zapisane przy klatkach

## Cel
Po tej lekcji sprawdzisz, czy fikcyjna reguła przeliczenia pikseli dotyczy wszystkich klatek, czy konkretnej klatki. Rozpoznasz też sprzeczny zapis, którego nie należy poprawiać przez zgadywanie.

## Teoria
W wieloklatkowym DICOM grupy **Shared Functional Groups** opisują właściwości wspólne wszystkim klatkom. Grupy **Per-Frame Functional Groups** opisują klatki według ich kolejności. Tej samej grupy funkcjonalnej nie umieszcza się jednocześnie w obu sekwencjach. Jeżeli dla danego obiektu przeliczenie pikseli jest zapisane przy poszczególnych klatkach, nie kopiujemy współczynników z pierwszej klatki do wszystkich. Jeśli tę samą grupę zapisano w obu miejscach, nie przyjmujemy bez podstawy, że zapis przy klatce „nadpisuje” zapis wspólny.

## Przykład rozwiązany
Fikcyjne klatki A i B zawierają tę samą zapisaną wartość piksela 100. W tym ćwiczeniu skala i przesunięcie leżą przy klatkach: dla A są to 1 i −20, dla B 2 i −20. Obliczamy wartość jako skala × wartość zapisana + przesunięcie. A daje 80, B daje 180. Ta sama wartość zapisana nie gwarantuje tej samej wartości po przeliczeniu.

## Zadanie
Fikcyjny wieloklatkowy obiekt ma w grupie wspólnej skalę 1 i przesunięcie −10. Ta sama grupa pojawia się też przy drugiej klatce, ze skalą 2 i przesunięciem −10. Dla wartości zapisanej 50 ktoś podaje 40, druga osoba 90. Co oznaczają te liczby i czy jedną z nich wolno uznać za wiarygodny wynik drugiej klatki na podstawie tego zapisu?

## Odpowiedź i uzasadnienie
40 to wynik użycia reguły wspólnej, a 90 — reguły zapisanej przy drugiej klatce. Żadnej z tych liczb nie potwierdza sam sprzeczny zapis. Odnotuj duplikat grupy i poproś o weryfikację metadanych źródłowych zamiast wybierać regułę po wyglądzie obrazu. Liczby w ćwiczeniu są fikcyjne i nie są interpretacją badania.

Źródła: [DICOM PS3.3, C.7.6.16: grupy wspólne i grupy klatek](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.html) oraz [C.8.15.3.10: CT Pixel Value Transformation](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.15.3.10.html).

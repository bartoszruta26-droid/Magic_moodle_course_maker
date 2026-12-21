# Zadanie oceniane: dwie informacje w polu Image Type (8 pkt)

**Cel:** na podstawie fikcyjnego dziennika odróżnij pochodzenie pikseli od kontekstu powstania obrazu.

W ogólnym module DICOM Image Type podaje między innymi, czy obraz opiera się na danych źródłowych czy na pikselach wcześniejszego obrazu oraz czy powstał jako bezpośredni wynik badania czy później. Oceniasz fragment metadanych, nie kompletność pliku określonej modalności.

- A powstał bezpośrednio podczas badania z danych źródłowych; już przy pozyskaniu z czujnika użyto kompresji stratnej.
- B wykonano kolejnego dnia, przekształcając piksele obrazu A.
- C powstał z pikseli innego obrazu; powiadomienie o utworzeniu zostało odebrane kolejnego dnia, ale nie zapisano, kiedy powstał sam obraz względem badania.

1. Wyjaśnij, na jakie osobne pytania odpowiadają dwa pierwsze człony Image Type.
2. Przypisz uzasadnione człony do A, B i C. Dla A wyjaśnij, czy sama kompresja daje podstawę do oznaczenia DERIVED.
3. Dla C napisz, co należy sprawdzić, zanim uzna się obraz za wtórny względem badania. Czy z podanych pól możemy rozstrzygnąć jego przydatność kliniczną?

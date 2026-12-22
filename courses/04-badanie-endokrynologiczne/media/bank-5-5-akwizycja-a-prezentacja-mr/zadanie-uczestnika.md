# Zadanie oceniane 5.5. Czy eksport mówi, jak zebrano dane MRI?

**Cel:** rozpoznasz różnicę między sposobem kodowania danych, widokiem w przeglądarce i brakiem informacji w eksporcie.

## Teoria i rozwiązany przykład

W klasycznym obiekcie DICOM MR Image element (0018,0023) opisuje typ akwizycji. Dla 2D występuje jeden kierunek kodowania fazowego, dla 3D dwa, obok kierunku odczytu. Wartość dotyczy pozyskania danych, nie sposobu wyświetlania. Element typu 2 powinien być obecny w kompletnym nagłówku, ale można pozostawić jego wartość pustą, jeśli jest nieznana.

Przykład: pełny nagłówek podaje 3D, ale podgląd pokazuje wyłącznie pojedynczy przekrój. Zapis „typ akwizycji 3D, prezentacja pojedynczego przekroju” nie jest sprzeczny.

## Zadanie

Kursant porównuje cztery fikcyjne rekordy klasycznego MR Image:

| Rekord | Źródło informacji | Element (0018,0023) | Widok |
| --- | --- | --- | --- |
| A | Pełny nagłówek | 2D | Obracany stos 32 obrazów |
| B | Pełny nagłówek | Element o zerowej długości wartości | Obracany stos 32 obrazów |
| C | Skrócone zestawienie eksportowe bez kolumny tego elementu | Nie pokazano | Obracany stos 32 obrazów |
| D | Pełny nagłówek | Element nie występuje | Jeden przekrój |

1. Co wpiszesz o A? Dlaczego 32 obrazy nie zmieniają odpowiedzi? (2 pkt)
2. Rozróżnij B, C i D. Który rekord wymaga zaznaczenia braku wymaganego elementu w samym nagłówku? (4 pkt)
3. Zaproponuj dwie kolumny w raporcie i podaj jeden krok weryfikacji typu w C. (2 pkt)

Nie potrzeba obrazów ani informacji klinicznych. Źródła: [DICOM PS3.3, C.8.3.1](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html) i [PS3.5 §7.4.3](https://dicom.nema.org/MEDICAL/Dicom/2025b/output/chtml/part05/sect_7.4.3.html).

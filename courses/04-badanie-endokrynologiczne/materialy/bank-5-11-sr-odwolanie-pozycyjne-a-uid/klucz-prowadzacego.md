# Klucz prowadzącego: odwołanie pozycyjne SR

1. **„Odczyt Y”**: korzeń, druga grupa („Fantom”), drugie dziecko. **2 pkt:** poprawna nazwa (1), rozpisanie poziomów (1).
2. W kopii `1.2.2` to **„Odczyt X”**, a „Odczyt Y” ma ścieżkę **`1.2.3`**. **2 pkt:** po 1 za każde poprawne rozpoznanie.
3. **Nie.** `1.3.1` wskazuje wewnętrzną pozycję „Zdjęcie próbne”. To nie UID ani numer klatki. Jeśli element odsyła do obiektu obrazowego, do rozpoznania obiektu trzeba odczytać identyfikator z jego odrębnego odwołania, a nie z tej ścieżki. **2 pkt:** znaczenie ścieżki (1), prawidłowe rozróżnienie (1).
4. Rozwiązać ścieżkę na każdym drzewie osobno, a potem porównać, **który element** osiągnięto w każdej wersji. Identyczny ciąg pozycji może prowadzić do innego elementu. **2 pkt:** rozwiązać w obu drzewach (1), sprawdzić zgodność celu, nie samego numeru (1).

**Razem: 8 pkt.** Do punktowania służą podane drzewa; nie oczekujemy wniosków o ważności całego raportu ani implementacji walidatora SR.

Źródła: [DICOM PS3.3, C.17.3.2.5 Referenced Content Item Identifier](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.17.3.2.5.html) i [C.17.3.4 Document Relationship Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.17.3.4.html). Klucz tylko dla prowadzącego przed oddaniem zadania.

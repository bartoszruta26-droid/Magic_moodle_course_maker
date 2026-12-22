# 5.6 · Napięcie generatora TK a energia równoważna obrazu VMI

**Cel:** rozpoznasz w fikcyjnej karcie, która liczba opisuje generator, a która opisuje wirtualny obraz monoenergetyczny. Ćwiczenie dotyczy czytania metadanych, nie wyboru parametrów badania.

## Teoria

W DICOM pole `KVP (0018,0060)` opisuje szczytowe napięcie generatora rentgenowskiego, w kV. Pole `Monoenergetic Energy Equivalent (0018,937C)` opisuje równoważną pojedynczą energię obrazu, w keV. W obrazie oznaczonym jako VMI standard wymaga podania tej energii w odpowiednim miejscu opisu. Liczba w kV oraz liczba w keV nie są zamienne: opisują inny etap i inną wielkość. Brakującej energii VMI nie uzupełnia się przez skopiowanie szczytowego napięcia.

## Przykład rozwiązany

Fikcyjna karta źródła ma KVP = 120. Z tego samego zestawu danych opisano dwa obrazy VMI: jeden z wartością 55 keV, drugi 75 keV. To nie znaczy, że generator był ustawiony na 55 lub 75 kV. Karta mówi o wspólnym źródle i dwóch opisach rekonstrukcji. Sama różnica energii nie ocenia jakości obrazu.

## Ćwiczenie samodzielne

- A: KVP 100, opis obrazu VMI, energia równoważna 70.
- B: KVP 120, opis obrazu VMI, energia równoważna 70.
- C: KVP 70, opis obrazu VMI, brak informacji o energii równoważnej w dostępnym fragmencie.

Podaj jednostkę obu pól. Wskaż rekordy ze wspólną zapisaną energią równoważną. Czy w C możesz dopisać 70 keV?

## Odpowiedź i uzasadnienie

KVP podaj w kV, energię VMI w keV. A i B mają zapisaną energię 70 keV mimo różnego KVP. W C widzisz jedynie 70 kV; nie wolno z tego przypisać 70 keV. Sprawdź pełne metadane; jeśli także tam brakuje wymaganego pola VMI, odnotuj brak zamiast tworzyć wartość. Ten zapis nie przesądza dawki, jakości ani rozpoznania.

Źródła: DICOM PS3.3, [CT Image Module i KVP](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.html) oraz [Multi-energy CT Characteristics Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.15.3.12.html).

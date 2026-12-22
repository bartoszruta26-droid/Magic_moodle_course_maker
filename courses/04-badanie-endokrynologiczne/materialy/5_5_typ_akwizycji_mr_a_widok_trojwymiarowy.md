# 5.5. Czy widok 3D oznacza akwizycję 3D?

**Cel:** rozróżnisz sposób pozyskania danych MRI od sposobu ich wyświetlania. W fikcyjnym eksporcie wskażesz, kiedy typu akwizycji nie można ustalić.

## Teoria

W klasycznym obiekcie DICOM MR Image pole **MR Acquisition Type (0018,0023)** opisuje sposób kodowania danych. Dla 2D występuje jeden kierunek kodowania fazowego obok kierunku odczytu częstotliwościowego; dla 3D są dwa kierunki kodowania fazowego obok kierunku odczytu. Nazwa przycisku „Widok 3D”, liczba eksportowanych obrazów i pokazanie pojedynczego przekroju opisują prezentację lub eksport, a nie ten schemat kodowania. To atrybut typu 2: element powinien być obecny, ale może nie mieć wartości, jeśli jej nie znano.

## Rozwiązany przykład

| Fikcyjna karta | Zapis (0018,0023) | Co wyświetla przeglądarka | Wniosek |
| --- | --- | --- | --- |
| A | 2D | Obracany widok z zestawu 24 obrazów | W metadanych akwizycja 2D; widok 3D nie zmienia źródłowego zapisu. |
| B | 3D | Jeden wybrany przekrój | W metadanych akwizycja 3D; jeden wyświetlony przekrój nie oznacza 2D. |
| C | Element jest obecny bez wartości | Obracany widok | Typ nieznany z tego elementu. Nie wpisujemy 3D na podstawie widoku. |

## Samodzielna praktyka

Kontrolujesz dwa kompletne, fikcyjne nagłówki klasycznego MR Image, nie arkusz z wybranymi kolumnami. W D element (0018,0023) jest obecny z długością wartości równą zero. W E element w ogóle nie występuje. W obu przypadkach ekran pokazuje 24 obrazy i przycisk „Widok 3D”. Jak odnotujesz każdy przypadek i czego użyjesz do dalszej weryfikacji?

## Odpowiedź i uzasadnienie

W D zapisujemy „typ nieznany; element typu 2 jest obecny bez wartości”. W E zapisujemy „brak wymaganego elementu typu 2 w tym nagłówku”. Nie wpisujemy ani 2D, ani 3D na podstawie liczby obrazów. Do wyjaśnienia używamy źródłowego nagłówka i dokumentacji pozyskania danych lub prosimy pracownię o potwierdzenie, jeśli ta informacja jest potrzebna do dalszej oceny. Sama etykieta nie ustala jakości badania ani rozpoznania.

Źródła: [DICOM PS3.3, C.8.3.1 MR Image Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html) oraz [DICOM PS3.5, § 7.4.3: elementy typu 2](https://dicom.nema.org/MEDICAL/Dicom/2025b/output/chtml/part05/sect_7.4.3.html). Tabela nie zawiera obrazów ani danych pacjentów.

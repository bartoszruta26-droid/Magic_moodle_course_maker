# 5.5. Ten sam tag DICOM, dwa konteksty: Number of Averages

**Cel:** Przed porównaniem liczby `Number of Averages` ustalisz, czy odczyt pochodzi z klasycznego modułu MR Image, czy z makra MR Averages w Enhanced MR.

## Teoria

Obie definicje używają tego samego tagu **(0018,0083)**, ale opisują go w kontekście różnych struktur:

| Miejsce odczytu | Co opisuje pole | Czy musi wystąpić? |
| --- | --- | --- |
| Klasyczny MR Image Module | Ile razy powtórzono daną sekwencję impulsów przed zmianą któregokolwiek jej parametru | Typ 3, opcjonalne |
| MR Averages Macro w Enhanced MR | Największa liczba akwizycji któregokolwiek punktu przestrzeni k, czyli danych służących do rekonstrukcji obrazu | Typ 1C: wymagane, gdy pierwsza wartość Frame Type tej klatki to ORIGINAL; w innym przypadku może wystąpić |

W drugim kontekście „największa liczba” nie znaczy „każdy punkt tyle razy”. W żadnym z tych kontekstów liczba sama nie określa liczby zapisanych klatek ani jakości obrazu.

## Rozwiązany przykład

W fikcyjnym zestawie klasyczny MR Image podaje 3. W Enhanced MR klatka ORIGINAL także ma wartość 3; szkoleniowy opis danych mówi, że trzy punkty zebrano odpowiednio 1, 2 i 3 razy. W pierwszym odczycie 3 opisuje powtórzenie sekwencji przed zmianą parametru. W drugim 3 jest maksimum dla punktów; szkoleniowy zestaw 1, 2, 3 jest zgodny z takim maksimum, ale sam tag nie pozwala go odtworzyć. Nie wpisuj obu wartości jako „trzy powtórzenia każdego punktu”.

## Zadanie do samodzielnego wykonania

W pełnych metadanych trzech fikcyjnych rekordów nie znaleziono `Number of Averages`:

| Rekord | Miejsce, w którym sprawdzano pole | Dodatkowe dane |
| --- | --- | --- |
| A | MR Image Module | Obraz klasyczny |
| B | Odpowiednie makro MR Averages dla klatki Enhanced MR | Pierwsza wartość Frame Type: ORIGINAL |
| C | Odpowiednie makro MR Averages dla klatki Enhanced MR | Pierwsza wartość Frame Type: DERIVED |

W którym rekordzie brak pola narusza wskazany warunek? Czy możesz wpisać „0 powtórzeń” w pozostałych? Co sprawdzisz najpierw, jeśli pracujesz z eksportem ograniczonym do kilku tagów, a nie z pełnymi metadanymi?

### Odpowiedź i uzasadnienie

B nie spełnia sprawdzanego warunku dla klatki ORIGINAL. Dla A i C sama nieobecność tego pola nie narusza wskazanej reguły i nie oznacza zera. W skróconym eksporcie sprawdź najpierw typ obiektu, kontekst klatki i pełne metadane; przepisanie „0” w miejsce nieodczytanej wartości zmieniłoby treść. Ocena dotyczy tylko tego pola, nie zgodności całego pliku ani poprawności badania.

**Źródła:** DICOM PS3.3, [C.8.3.1 MR Image Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html#sect_C.8.3.1) i [C.8.13.5.10 MR Averages Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.5.10.html). Wszystkie przykłady są fikcyjne, bez obrazów klinicznych.

# 5.4. Grubość warstwy a odległość między środkami warstw

**Cel:** rozróżnisz grubość warstwy, odległość między jej środkiem a środkiem kolejnej oraz warunki, w których nie da się ustalić odstępu.

## Teoria

DICOM rozróżnia *Slice Thickness* (nominalną grubość warstwy w milimetrach) oraz *Spacing Between Slices* (odstęp środek–środek). To nie są dwa określenia tej samej wartości. W naszym papierowym modelu każda warstwa ma równe, ostre brzegi i leży prostopadle do jednej osi. Dla dwóch warstw tej samej grubości: odstęp mniejszy od grubości oznacza nakładanie się modelowych pasów, równy grubości oznacza ich zetknięcie, a większy oznacza przerwę. Model nie mierzy faktycznej rozdzielczości obrazu i nie zastępuje technicznej kontroli serii.

## Rozwiązany przykład

Dwa papierowe paski mają po 4 mm grubości wzdłuż zaznaczonej osi. Środki zaznaczono na 10 i 13 mm. Odstęp wynosi 3 mm. Pierwszy pasek pokrywa od 8 do 12 mm, drugi od 11 do 15 mm. Nakładanie to 1 mm. Gdyby drugi środek wypadał na 15 mm, odstęp 5 mm zostawiłby przerwę 1 mm.

## Ćwiczenie samodzielne

Trzy równoległe paski mają po 4 mm grubości. Ich środki leżą kolejno na 0, 4 i 10 mm.

1. Narysuj je na osi i oblicz dwa odstępy. Gdzie paski się stykają, a gdzie powstaje modelowa przerwa?
2. Czy można podać jeden stały odstęp dla wszystkich trzech pasków? Czy średnia obu odstępów opisuje każdy z nich?
3. Druga karta podaje wyłącznie grubość 4 mm. Nie ma położeń środków ani odstępu. Czy wiadomo, czy paski się nakładają?

## Odpowiedź i uzasadnienie

1. Odstępy to 4 i 6 mm. Paski zajmują od −2 do 2, od 2 do 6 oraz od 8 do 12 mm. Pierwsza para styka się, a między drugą i trzecią warstwą jest 2 mm przerwy.
2. Nie. Średnia 5 mm nie jest żadnym z tych odstępów i ukrywa różnicę między parami.
3. Nie. Sama nominalna grubość nie określa rozstawu. W notatce zapisz: „grubość 4 mm, odstęp nieudokumentowany”.

To ćwiczenie z papierowymi paskami i fikcyjnymi liczbami. Nie służy do ustawiania urządzenia ani oceny osoby. Jeśli opisy serii są niepełne, zachowaj rozróżnienie między parametrem podanym a nieustalonym.

Źródło: [DICOM PS3.3, C.7.6.2: Image Plane Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.2.html).

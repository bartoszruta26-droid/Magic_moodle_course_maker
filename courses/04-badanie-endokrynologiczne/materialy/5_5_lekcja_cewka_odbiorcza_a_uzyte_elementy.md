# 5.5. Nazwa cewki odbiorczej a elementy użyte w akwizycji

**Cel:** odróżnij nazwę cewki odbiorczej, listę jej elementów i podzbiór oznaczony jako użyty.

## Teoria

W Enhanced MR nazwa `Receive Coil Name` (0018,1250) identyfikuje cewkę odbiorczą, a typ `MULTICOIL` oznacza zestaw wieloelementowy. `Multi-Coil Definition Sequence` (0018,9045) opisuje elementy zestawu, także te nieużyte. W każdym elemencie pole `Multi-Coil Element Used` (0018,9048) wskazuje, czy brał udział w akwizycji. Dla klatki `ORIGINAL` typu `MULTICOIL` sekwencja definicji jest wymagana. Dla `DERIVED` z takim typem może nie być obecna; brak nie oznacza automatycznie, że niczego nie użyto.

## Rozwiązany przykład

Fikcyjna cewka K4 ma cztery opisane elementy: A = YES, B = NO, C = YES, D = NO. W akwizycji użyto A oraz C. Nazwa K4 ani długość listy nie są liczbą użytych elementów. Metadane nie mówią też same, czy obraz jest lepszy albo czy dany obszar widać wystarczająco dobrze.

## Zadanie

Porównaj trzy fikcyjne klatki. P jest `ORIGINAL`, typ `MULTICOIL`, elementy E = NO, F = YES, G = YES. Q jest `ORIGINAL`, ten sam typ, ale nie zawiera sekwencji elementów. R jest `DERIVED`, także `MULTICOIL`, bez tej sekwencji. Dla każdej zapisz, co da się powiedzieć o użytych elementach i czy brak sekwencji jest niezgodnością z warunkiem tego makra.

## Odpowiedź i uzasadnienie

**P:** użyto F i G; E należy do opisanej cewki, ale nie do użytego podzbioru. **Q:** w takim rekordzie `ORIGINAL` sekwencja jest wymagana, więc brak to niezgodność metadanych. Nie znamy podzbioru. **R:** brak sekwencji jest dopuszczalny w tym warunku; również nie znamy podzbioru. „Nie wiadomo” to nie „zero”.

Źródło: [DICOM PS3.3, C.8.13.5.7, MR Receive Coil Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.5.7.html). Nie użyto obrazów ani danych klinicznych.

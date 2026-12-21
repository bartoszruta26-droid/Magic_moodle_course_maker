# 5.5. MR: ta sama wartość b nie oznacza tego samego kierunku

**Cel:** rozróżnić wielkość uwrażliwienia na dyfuzję, sposób zapisu kierunkowości i orientację gradientu w metadanych pojedynczej klatki Enhanced MR.

## Teoria

W makrze MR Diffusion DICOM pole Diffusion b-value (0018,9087) zawiera wartość b w s/mm². Samo b nie wskazuje kierunku. Diffusion Directionality (0018,9075) informuje o sposobie opisu kierunkowości klatki. Dla `DIRECTIONAL` trzeba podać Diffusion Gradient Direction Sequence, a w klatce oryginalnej jej Diffusion Gradient Orientation (0018,9089) podaje cosinusy kierunkowe względem pacjenta. `BMATRIX` wymaga natomiast odrębnej sekwencji macierzy b; nie odtwarzamy jej tylko z liczby b.

## Rozwiązany przykład

Dwie fikcyjne klatki oryginalne mają b = 800 s/mm² i `DIRECTIONAL`. Pierwsza ma orientację (1, 0, 0), druga (0, 1, 0). Wartości b są równe, ale orientacje opisują dwie różne osie. Identyczność wartości b nie jest dowodem, że klatki były uwrażliwiane w ten sam sposób.

## Zadanie samodzielne

W fikcyjnym zestawie metadanych P ma b = 600, kierunkowość `DIRECTIONAL` i orientację (0, 0, 1). Oryginalna klatka Q ma b = 600, `DIRECTIONAL`, ale nie ma zapisu orientacji. Klatka R ma b = 600 i `BMATRIX`. Czy można przypisać Q orientację z P? Którego pola potrzeba w R, by odczytać zapisany opis kierunkowego uwrażliwienia?

## Odpowiedź i uzasadnienie

Nie: równe b nie usprawiedliwia skopiowania orientacji P. W Q brakuje wymaganego zapisu kierunku dla podanego przypadku; należy to oznaczyć jako brak metadanych. W R potrzebna jest Diffusion b-matrix Sequence (0018,9601). Brak informacji nie oznacza kierunku zerowego, a pola techniczne nie są rozpoznaniem ani zaleceniem ustawień badania.

Źródło: [DICOM PS3.3 §C.8.13.5.9, MR Diffusion Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.5.9.html).

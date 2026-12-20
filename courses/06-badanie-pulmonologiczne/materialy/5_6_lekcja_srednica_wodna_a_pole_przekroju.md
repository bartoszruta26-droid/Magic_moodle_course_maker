# 5.6. Średnica równoważna wodzie a pole geometryczne

## Cel
Po lekcji obliczysz średnicę równoważną wodzie z pola przekroju i średniej liczby CT dla prostego fantomu. Odróżnisz ten parametr od wymiaru geometrycznego.

## Teoria
Dwa obiekty o tym samym polu na przekroju TK mogą inaczej osłabiać promieniowanie. W modelu AAPM pole równoważne wodzie wynosi **A𝑤 = A × (1 + średnia HU/1000)** dla obszaru o polu A. Średnica równoważna wodzie to **D𝑤 = 2√(A𝑤/π)**. Tę średnicę można rozumieć jako wymiar koła wodnego odpowiadającego osłabieniu w analizowanym przekroju. Nie jest to odległość zmierzona linijką w obrazie. W Enhanced CT pole `Water Equivalent Diameter` (0018,1271) podaje się w milimetrach.

## Rozwiązany przykład
Dwa fikcyjne fantomy mają przekroje o polu 100π cm², więc średnica koła o takim polu to 20 cm. Dla średniej 0 HU pole równoważne pozostaje 100π cm² i D𝑤 = 20 cm. Dla średniej −360 HU pole równoważne wynosi 64π cm², więc D𝑤 = 16 cm. Geometria fantomów się nie zmieniła; zmieniła się średnia wartość HU.

## Ćwiczenie samodzielne
Fantom C ma pole 144π cm² i średnią −750 HU. Fantom D ma pole 36π cm² i średnią 0 HU. Oblicz dla każdego D𝑤 w centymetrach i w milimetrach. Czy jednakowe D𝑤 oznacza, że oba fantomy mają taki sam rozmiar geometryczny? Czy w tym zadaniu wyliczasz dawkę?

## Odpowiedź i uzasadnienie
W C mnożnik to 0,25, więc A𝑤 = 36π cm². W D mnożnik to 1, więc A𝑤 również wynosi 36π cm². Oba mają **D𝑤 = 12 cm = 120 mm**, ale koła o ich rzeczywistych polach mają średnice odpowiednio 24 cm i 12 cm. Jednakowe D𝑤 nie oznacza jednakowej geometrii. Obliczyliśmy parametr równoważności przekroju, nie dawkę ani ryzyko.

Źródła: [AAPM, Report 220, równania 3–4](https://www.aapm.org/pubs/reports/RPT_220.pdf#page=8) oraz [DICOM PS3.3, pole Water Equivalent Diameter](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.15.3.8.html). Dane są syntetyczne, bez obrazów osób.

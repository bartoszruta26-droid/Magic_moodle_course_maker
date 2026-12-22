# 5.11. Seria obrazu a jego przestrzenny układ odniesienia

## Cel
Po tej lekcji odróżnisz identyfikator serii od identyfikatora układu przestrzennego i wskażesz, kiedy z samych identyfikatorów nie da się potwierdzić nałożenia dwóch obrazów.

## Teoria
DICOM **Series Instance UID** identyfikuje serię. **Frame of Reference UID** (0020,0052) identyfikuje przestrzenny układ odniesienia; różne serie mogą używać tego samego układu. Wspólny identyfikator układu pozwala interpretować położenia w tym samym układzie, ale nie mówi jeszcze, czy dwa obrazy pokazują tę samą warstwę. Do tego potrzebne są informacje o ich położeniu i orientacji. Jeśli układy są różne, nie porównujemy współrzędnych bez informacji o ich wzajemnym powiązaniu.

## Przykład rozwiązany
W ćwiczeniu seria A i seria B mają różne identyfikatory serii, ale ten sam identyfikator układu U1. Fikcyjne klatki są równolegle zorientowane, a współrzędna ich płaszczyzn w tym układzie wynosi odpowiednio 10 i 16 mm. Należą więc do tego samego układu, lecz reprezentują dwie płaszczyzny oddalone o 6 mm. Same różne identyfikatory serii nie wykluczają porównania położenia.

## Zadanie
W modelu A ma układ U1 i współrzędną płaszczyzny 10 mm. C ma układ U2 i także współrzędną 10 mm, bez opisu powiązania między U1 i U2. D ma układ U1, lecz brak danych o położeniu. Czy któreś z tych porównań z A potwierdza, że obraz leży w tej samej płaszczyźnie? Jakiej informacji brakuje dla każdego?

## Odpowiedź i uzasadnienie
Żadne. Dla A i C sama zgodność liczb nie wystarcza: trzeba znać powiązanie między dwoma układami i geometrię obrazów. Dla A i D układ jest wspólny, ale trzeba jeszcze znać położenie D i ustalić orientację płaszczyzn. U1 i U2 to fikcyjne etykiety, nie prawidłowe identyfikatory DICOM. Ćwiczenie dotyczy metadanych, nie oceny obrazu klinicznego.

Źródło: [DICOM PS3.3, C.7.4.1.1.1: Frame of Reference UID](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.4.html#sect_C.7.4.1.1.1).

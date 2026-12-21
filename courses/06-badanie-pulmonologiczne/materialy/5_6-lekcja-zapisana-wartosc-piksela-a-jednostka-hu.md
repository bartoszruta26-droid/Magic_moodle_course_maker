# 5.6. Ta sama liczba w pliku TK nie oznacza tych samych HU

**Cel:** przelicz zapisaną wartość piksela zgodnie z jej metadanymi i sprawdź jednostkę przed porównaniem.

## Teoria

W module CT Image standard DICOM określa przelicznik: wartość wyjściowa = nachylenie × wartość zapisana + przesunięcie. Są to pola `Rescale Slope` i `Rescale Intercept`. Jednostki zależą od danych: np. w klasycznym obrazie oryginalnym, niebędącym lokalizatorem, bez akwizycji wieloenergetycznej, standard określa je jako HU. Jeżeli metadane wskazują inną jednostkę, nie wolno dopisać „HU” do wyniku. Nie jest to regulacja jasności podglądu.

## Rozwiązany przykład

W dwóch fikcyjnych rekordach o jednostce HU zapisano piksel 700. W A przelicznik to 1 × 700 − 1000 = **−300 HU**. W B to 1 × 700 − 900 = **−200 HU**. Surowe liczby są takie same, wynik różni się o 100 HU. Porównanie pomijałoby istotną część zapisu, gdyby użyć tylko 700.

## Ćwiczenie samodzielne

- C: wartość zapisana 250, nachylenie 2, przesunięcie −700, wynik w HU.
- D: wartość zapisana 500, nachylenie 1, przesunięcie −700, wynik w HU.
- E: jak w D, ale metadane jawnie wskazują jednostkę inną niż HU.

Oblicz wartości C–E i powiedz, które możesz porównać jako HU. Czy wniosek o równości jednej wartości wystarczy do oceny dwóch pełnych obrazów?

## Odpowiedź i uzasadnienie

C i D to **−200 HU** mimo różnych liczb w pliku. E ma liczbę wyjściową −200, ale bez jednostki HU, więc nie jest trzecim wynikiem −200 HU. Równość jednego punktu nie dowodzi zgodności obrazów, jakości akwizycji ani rozpoznania. Ćwiczenie korzysta tylko z wymyślonych metadanych i nie wymaga pliku obrazu ani parametrów pracy urządzenia.

Źródło: [DICOM PS3.3, CT Image Module, tabela C.8-3](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.html#table_C.8-3).

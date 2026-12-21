# Zadanie oceniane: dwie skośne płaszczyzny TK (8 pkt)

**Cel:** wyznacz odstęp prostopadły z pozycji i orientacji obrazu, zamiast używać różnicy jednej współrzędnej lub nominalnego kąta gantry.

W papierowym modelu DICOM wszystkie klatki mają kierunki wiersza i kolumny r = (1; 0; 0), c = (0; 0,6; 0,8), w kolejności osi x, y, z. Punkty początku obrazu w milimetrach:
- A: x = 0, y = 0, z = 0.
- B: x = 0, y = 3, z = 4.
- C: x = 0, y = −4, z = 3.

Nagłówek każdej klatki zawiera to samo pole nominalnego kąta gantry. Nie używaj go do rachunku. Możesz użyć wektora normalnego n = r × c. Dla tej geometrii jest to jednostkowy wektor o współrzędnych x = 0, y = −0,8, z = 0,6. Odstęp to bezwzględna wartość iloczynu skalarnego przesunięcia i n.

1. Wyjaśnij różnicę między położeniem pierwszego piksela, orientacją płaszczyzny i nominalnym kątem gantry.
2. Oblicz odstępy A–B i A–C. Wskaż parę leżącą w jednej płaszczyźnie i wyjaśnij, dlaczego różnica z nie wystarcza.
3. D opisano tą samą wartością kąta gantry, ale bez kierunków wiersza i kolumny. Co możesz, a czego nie możesz potwierdzić z takiego opisu?

Wszystkie liczby są fikcyjne. Nie oceniamy obrazów ani stanu zdrowia.

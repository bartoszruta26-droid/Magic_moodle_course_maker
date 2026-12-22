# 5.6. Odległość do detektora nie jest odległością do środka zbierania danych

**Cel:** rozpoznasz dwa odrębne punkty odniesienia w metadanych Enhanced CT i nie zastąpisz brakującej odległości drugą liczbą zapisaną w milimetrach.

## Teoria

W makrze CT Geometry **Distance Source to Detector (0018,1110)** opisuje odległość od źródła do środka detektora. **Distance Source to Data Collection Center (0018,9335)** opisuje odległość od źródła do środka zbierania danych. Obie są w milimetrach, ale mają różne punkty końcowe. W tym makrze oba pola są wymagane, gdy odpowiedni typ obrazu lub ramki to `ORIGINAL`; mogą występować także w innych przypadkach. Brak jednego pola nie oznacza zera ani nie daje podstawy do skopiowania drugiego.

## Rozwiązany przykład

W fikcyjnej karcie zapisano 900 mm dla detektora i 550 mm dla środka zbierania. Raport ma dwie kolumny. Gdy ktoś przeniesie obie liczby do kolumny „odległość od źródła” bez nazwania punktu końcowego, nie da się ustalić, która z liczb opisuje detektor. Przy sprawdzaniu zgodności porównujemy odczyty tego samego pola i właściwej ramki, nie dowolne liczby w mm.

## Samodzielna praktyka

Karta A, typ `ORIGINAL`, ma 910 mm w (0018,1110), ale w **pełnym** odczycie makra brakuje (0018,9335). Karta B, typ pochodny, ma 560 mm w (0018,9335), ale nie podaje (0018,1110). Ustal, jakiej odległości brakuje w każdej karcie i czy wolno porównać 910 i 560 mm jako tę samą odległość.

## Odpowiedź i uzasadnienie

A ma odległość do detektora, ale brakuje wymaganej w tej sytuacji odległości do środka zbierania danych. B ma odległość do środka zbierania, a odległości do detektora tu nie zapisano. Nie podstawiamy zera, nie kopiujemy wartości i nie obliczamy różnicy jako zmiany między tymi kartami. Przed sprostowaniem sprawdzamy pełne metadane źródłowe i typ ramki.

Źródło: [DICOM PS3.3, C.8.15.3.6 CT Geometry Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_c.8.15.3.6.html). Karty są fikcyjne i nie służą do wyboru nastaw urządzenia ani oceny klinicznej.

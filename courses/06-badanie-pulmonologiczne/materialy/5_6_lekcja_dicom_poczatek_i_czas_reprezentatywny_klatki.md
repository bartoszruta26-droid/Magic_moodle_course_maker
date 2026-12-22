# 5.6. Początek zbierania danych a czas reprezentatywny klatki

## Cel
Po tej lekcji rozpoznasz dwie różne daty klatki DICOM i obliczysz odstęp między odpowiadającymi sobie znacznikami bez mieszania ich znaczeń.

## Teoria
W opisie klatki DICOM **Frame Acquisition DateTime** (0018,9074) wskazuje początek akwizycji danych, z których powstała ta klatka. **Frame Reference DateTime** (0018,9151) to chwila uznana za najbardziej reprezentatywną dla zbierania jej danych. Nie jest to automatycznie początek ani koniec. Różnica tych dwóch znaczników nie wyznacza pełnego czasu akwizycji. W ćwiczeniu używamy tej samej daty, strefy i zegara, aby porównanie sekund było jednoznaczne.

## Przykład rozwiązany
Fikcyjna klatka A ma początek 10:00:00,100, a czas reprezentatywny 10:00:00,180. Klatka B ma początek 10:00:00,300, a czas reprezentatywny 10:00:00,420. Początki dzieli 300 − 100 = 200 ms, a czasy reprezentatywne 420 − 180 = 240 ms. Odstępy odpowiadają na różne pytania. Nie zakładamy, że akwizycja A trwała 80 ms: znamy początek i czas reprezentatywny, a nie koniec.

## Zadanie
Fikcyjna klatka C ma początek 10:00:01,100 i czas reprezentatywny 10:00:01,170. Dla D zapisano czas reprezentatywny 10:00:01,410, ale w wyciągu ćwiczeniowym brak czasu początku. Oblicz to, co można porównać, i wyjaśnij, dlaczego odejmowanie 410 − 100 nie uzupełnia brakującego odstępu między początkami.

## Odpowiedź i uzasadnienie
Odstęp między czasami reprezentatywnymi to 410 − 170 = 240 ms. Nie znamy odstępu między początkami, bo brakuje początku D. Wynik 310 ms miesza czas reprezentatywny D z początkiem C, więc nie odpowiada na pytanie o początki. Zapis dotyczy metadanych fikcyjnych klatek, nie oceny obrazu ani wyniku badania.

Źródło: [DICOM PS3.3, C.7.6.16.2.2 Frame Content Macro](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_C.7.6.16.2.html#sect_C.7.6.16.2.2).

# 5.8. RGB: próbki po pikselach czy po kanałach?

**Cel:** z sześciu syntetycznych liczb odtworzysz dwa piksele RGB zgodnie z DICOM `Planar Configuration` i wyjaśnisz, dlaczego błędny układ zmienia wyświetlane kolory.

## Teoria

W tym ćwiczeniu rozpatrujemy nieskompresowany obraz RGB: trzy próbki 8-bitowe na piksel, czerwony (R), zielony (G) i niebieski (B). W takim przypadku `Planar Configuration` (0028,0006) podaje kolejność zapisu próbek. Wartość 0 grupuje trzy kanały pierwszego piksela, potem drugiego. Wartość 1 grupuje najpierw czerwone próbki wszystkich pikseli, następnie zielone i niebieskie. Układ nie zmienia znaczenia kolorów; wskazuje, jak uporządkować liczby. Nie stosuj tej prostej reguły do bitstreamu kompresji, który może przeorganizować składowe.

## Rozwiązany przykład

Dwa fikcyjne piksele to (255,0,0) i (0,0,255). Przy wartości 0 zapis wynosi `255,0,0, 0,0,255`. Przy wartości 1 to `255,0, 0,0, 0,255`: oddzielnie czerwienie, zielenie, niebieskie. Po właściwym odczycie oba zapisy dają tę samą parę: czerwony, potem niebieski. Sam identyczny zestaw liczb nie wskazuje ułożenia.

## Zadanie

Karta testowa zawiera liczby `10,20,30,40,50,60` dla dwóch pikseli. Odtwórz trójki dla wartości 0 i dla wartości 1. Czy z podglądu o innym odcieniu po zwykłej zmianie sposobu odczytu można wnioskować o zmianie treści źródła?

## Odpowiedź i uzasadnienie

- Wartość 0: (10,20,30) i (40,50,60).
- Wartość 1: (10,30,50) i (20,40,60).
- Nie. Te same bajty otrzymały inne przypisanie do pikseli i kanałów. Najpierw sprawdź konfigurację i format zapisu. Dane w zadaniu są liczbami z planszy testowej, a nie cechami obrazu klinicznego.

Źródło: [DICOM PS3.3, Planar Configuration](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_C.7.6.3.html#sect_C.7.6.3.1.3).

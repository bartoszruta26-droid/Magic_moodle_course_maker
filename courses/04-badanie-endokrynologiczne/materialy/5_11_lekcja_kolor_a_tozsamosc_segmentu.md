# 5.11 · Kolor na ekranie a tożsamość segmentu

**Cel:** po lekcji sprawdzisz, czy na dwóch widokach zmienił się segment, czy tylko jego kolor.

## Teoria

Segmentacja oznacza wybrane obszary na obrazie. W obrębie jednego obiektu DICOM segment rozpoznajemy po numerze i jego opisie, nie po kolorze na ekranie. Pole Recommended Display CIELab Value może podpowiadać aplikacji domyślny kolor, ale nie opisuje rodzaju tkanki ani granicy maski. W szczególnym przypadku LABELMAP z interpretacją PALETTE COLOR tego pola nie umieszcza się: kolory wynikają wtedy z palety obrazu, a wartości pikseli wskazują numery segmentów. Nawet przy dwóch paletach można porównać opis i położenie maski, zamiast uznawać kolory za pomiary.

## Rozwiązany przykład

Dwa widoki tego samego fikcyjnego obiektu segmentacji tarczycy pokazują segment nr 2, „Obszar A”. W pierwszym widoku jest niebieski, w drugim pomarańczowy. W obu widokach sprawdzono, że segment obejmuje te same cztery piksele w tej samej ramce, a jego numer i opis są identyczne. Wniosek: zmieniła się prezentacja, nie oznaczony obszar. Zmiana barwy nie świadczy o zmianie cech tkanki.

## Zadanie do samodzielnego wykonania

W tym samym obiekcie segmentacji masz dwa zrzuty widoku jednej ramki. Na pierwszym kolor zielony opisano w legendzie jako „nr 3: Obszar B”; na drugim ten sam zielony opisano jako „nr 5: Obszar C”. W obu widokach widać po sześć zielonych pól. Czy zielone pola w obu widokach odpowiadają temu samemu segmentowi? Czy sam licznik pól pozwala stwierdzić, że pokrywają te same piksele? Wskaż dane potrzebne do potwierdzenia położenia.

## Odpowiedź i uzasadnienie

Nie. W ramach jednego obiektu nr 3 i nr 5 oznaczają różne segmenty, nawet jeśli wyświetlono je w tym samym kolorze. Sześć pól to tylko liczba; różne zestawy pikseli mogą mieć tę samą liczność. Do porównania położenia trzeba odczytać maski obu segmentów w tej samej ramce i zestawić współrzędne oznaczonych pikseli.

To ćwiczenie dotyczy odczytu fikcyjnego zapisu technicznego, nie klasyfikacji zmiany ani rozpoznania klinicznego.

Źródło: [DICOM PS3.3, C.8.20.2: Segmentation Image Module](https://dicom.nema.org/medical/dicom/2026c/output/chtml/part03/sect_C.8.20.2.html).

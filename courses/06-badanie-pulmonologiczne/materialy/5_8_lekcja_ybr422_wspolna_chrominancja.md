# 5.8. Dwa piksele, wspólne próbki barwy w YBR_FULL_422

**Cel:** rozpiszesz nieskompresowany wiersz DICOM YBR_FULL_422 na pary pikseli i wyjaśnisz, dlaczego liczba nominalnych kanałów nie wyznacza tu liczby zapisanych próbek.

## Teoria

Y opisuje jasność sygnału, a Cb i Cr składowe barwy. W nieskompresowanym YBR_FULL_422 dwie sąsiednie pozycje w tym samym wierszu mają własne wartości Y i korzystają ze wspólnych próbek Cb i Cr. Kolejność czterech próbek w parze to Y1, Y2, Cb, Cr; próbki barwy pobrano w położeniu pierwszej wartości Y. DICOM nadal podaje `Samples per Pixel = 3`, bo trzy są nominalne kanały. W tej lekcji bierzemy próbki 8-bitowe, parzystą liczbę kolumn i nieskompresowany zapis, bez konwersji do RGB.

## Rozwiązany przykład

Sześć kanałowych wartości można opisać czterema bajtami: `50, 80, 120, 130`. Pierwszy piksel ma Y=50, drugi Y=80, a w uproszczonym przypisaniu ich wspólne wartości barwy to Cb=120 i Cr=130. Nie wolno odczytać tego początku jako pojedynczej trójki `50,80,120`, bo 80 jest jasnością drugiej pozycji.

## Zadanie

W fikcyjnym wierszu są cztery piksele i osiem liczb: `10,20,100,150,30,40,110,160`.
1. Wskaż parami, które wartości Y korzystają ze wspólnych wartości Cb i Cr.
2. Ile bajtów samych próbek zajmą dwa takie wiersze z ośmioma pozycjami łącznie?
3. Czy odmienne wartości Y w parze dowodzą, że zapisano dla obu pozycji osobne Cb i Cr?

## Odpowiedź i uzasadnienie

1. Y=10 i Y=20 korzystają z Cb=100, Cr=150. Y=30 i Y=40 korzystają z Cb=110, Cr=160.
2. Jeden wiersz to dwie pary po cztery bajty, czyli osiem bajtów. Dwa wiersze to 16 bajtów, bez nagłówka i innych pól.
3. Nie. Dwie wartości Y mogą się różnić, chociaż w pliku zapisano tylko jedną parę próbek barwy dla tej pary pozycji. Nie jest to wniosek o barwie tkanki ani instrukcja interpretacji obrazu.

Źródło: [DICOM PS3.3, Photometric Interpretation i YBR_FULL_422](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_C.7.6.3.html#sect_C.7.6.3.1.2). Liczby są z planszy testowej, nie z obrazów pacjentów.

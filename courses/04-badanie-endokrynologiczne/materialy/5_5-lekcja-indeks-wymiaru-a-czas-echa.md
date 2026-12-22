# 5.5. Indeks wymiaru w MR nie jest czasem echa

**Cel:** w fikcyjnej karcie wieloklatkowej wybierz pole z czasem echa i odróżnij je od indeksu używanego do porządkowania klatek.

## Teoria

W wieloklatkowym DICOM `Dimension Index Values` (0020,9157) przechowuje logiczne indeksy dla wymiarów wskazanych w `Dimension Index Sequence`. Numer, który pomaga pogrupować klatki w danym zestawie, nie jest automatycznie fizyczną wartością atrybutu wskazanego przez `Dimension Index Pointer`. W przykładzie jeden wymiar wskazuje `Effective Echo Time` (0018,9082), który podaje czas w milisekundach. Pozostałe wymiary, dane źródłowe i tożsamość klatki należy nadal sprawdzać oddzielnie.

## Rozwiązany przykład

W papierowej makiecie dla jednego z wymiarów indeks 1 występuje przy czasie 12 ms, a indeks 2 przy 36 ms. Przejście od indeksu 1 do 2 oznacza inną grupę klatek, a nie wzrost czasu o 1 ms. Różnicę 24 ms obliczamy z pola czasu echa. Pozycja tych klatek na ekranie nie jest potrzebna do obliczenia tej różnicy.

## Zadanie

W dwóch niezależnych modelowych zestawach indeksy dla wymiaru czasu echa zaczynają się od 1. Karta A ma indeks 1 i 18 ms, karta B w tym samym zestawie ma indeks 2 i 42 ms. Karta C pochodzi z innego zestawu; ma indeks 1, lecz przy eksporcie zestawienia nie podano wartości czasu echa.

1. Jaka jest różnica czasu między A i B? Czy wynosi tyle samo co różnica indeksów?
2. Czy można przypisać C czas 18 ms, skoro tak samo oznaczono A?
3. Co zapisać w porównaniu, aby nie pomylić braku pola z pomiarem?

## Odpowiedź i uzasadnienie

1. Czas echa różni się o **42 − 18 = 24 ms**. Różnica indeksów to 1, ale nie ma jednostki czasu.
2. Nie. Indeks pomaga uporządkować klatki w danej organizacji wymiarów; w innym zestawie może odpowiadać innej wartości.
3. „C: indeks wymiaru 1; czasu echa nie podano w dostępnym zestawieniu.” Nie zastępuj braku liczbą 1, 0 lub 18 ms.

Źródła: [DICOM PS3.3 C.7.6.17: Multi-frame Dimension](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.17.html), [C.8.13.5.4: MR Echo](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.5.4.html). Są to fikcyjne metadane, bez obrazów i zaleceń klinicznych.

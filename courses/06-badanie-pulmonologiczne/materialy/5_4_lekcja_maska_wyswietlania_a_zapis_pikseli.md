# 5.4 · Zasłonięty na ekranie nie znaczy usunięty z obrazu

**Cel:** na papierowej macierzy odróżnisz maskę wyświetlania od zmiany zapisanych pikseli i wskażesz, co da się ustalić ze zrzutu ekranu.

## Teoria

DICOM **Display Shutter** opisuje geometryczną maskę prezentacji. Przeglądarka, jeżeli stosuje maskę, neutralizuje wygląd pikseli poza jej granicą; sama maska nie opisuje usuwania danych obrazu. We współrzędnych tego modułu lewy górny piksel ma adres (wiersz 1, kolumna 1). W prostokącie lewa i prawa krawędź to numery **kolumn**, a górna i dolna to numery **wierszy**. [DICOM PS3.3, C.7.6.11](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.11.html).

## Przykład rozwiązany

Na papierze zapisz dwa wiersze: `1 2 3 4` i `5 6 7 8`. Umowna maska pokazuje oba wiersze, ale tylko kolumny 2–3. Po jej użyciu w środku widzisz `2 3` i `6 7`. W tym modelu wartość 1 pozostaje w zapisanym obrazie, mimo że widok ją zasłania. Gdyby powstała **nowa macierz** przez zapis tylko dwóch środkowych kolumn, jej rozmiar wyniósłby 2 × 2, a 1 nie występowałaby w tej nowej macierzy.

## Samodzielna praktyka

Fikcyjna macierz ma 3 wiersze i 4 kolumny. Do każdego pola wstaw jego numer: wiersz 1 to 11–14, wiersz 2 to 21–24, wiersz 3 to 31–34. Maska prezentacji pokazuje wiersze 2–3 i kolumny 1–2. Załóż, że granice są włączone.

1. Wypisz cztery wartości widoczne przez okno maski. Ile pól zachowuje macierz źródłowa?
2. Czy wartość 23 została przez maskę usunięta, czy tylko zasłonięta?
3. Druga osoba ma jedynie zrzut regionu z tymi czterema wartościami. Czy może stwierdzić, że pierwotny plik zawiera tylko cztery pola? Jakiego dowodu zabrakło?

## Odpowiedź i uzasadnienie

1. **21, 22, 31 i 32**. Macierz źródłowa nadal ma **12 pól** (3 × 4).
2. **Tylko zasłonięta.** Wartość 23 jest w kolumnie 3, poza oknem, ale istnieje w macierzy.
3. **Nie.** Taki widok może pochodzić zarówno z maski lub przyciętego zrzutu, jak i z nowo zapisanej macierzy. Potrzebny jest odczyt danych źródłowych lub wiarygodna dokumentacja tego, co zapisano. Nie traktuj zasłonięcia na ekranie jako potwierdzenia anonimizacji.

Zadanie nie wykorzystuje badań obrazowych i nie służy do interpretacji klinicznej ani anonimizowania plików.

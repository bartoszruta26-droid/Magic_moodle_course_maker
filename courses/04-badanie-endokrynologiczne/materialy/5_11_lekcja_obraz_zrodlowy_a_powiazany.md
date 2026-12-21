# 5.11. Obraz źródłowy, obraz powiązany i sposób przetworzenia

**Cel:** rozróżnić w fikcyjnym opisie DICOM, z jakiego obrazu powstała pochodna i który obraz dołączono tylko jako odniesienie.

## Teoria

W [DICOM PS3.3, General Reference Module C.12.4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.12.4.html) `Source Image Sequence` wskazuje obrazy użyte do utworzenia obrazu pochodnego. `Referenced Image Sequence` wskazuje inne istotnie powiązane obrazy, lecz sam ten związek nie oznacza użycia ich pikseli do przetworzenia. `Derivation Description` opisuje metodę słownie, a `Derivation Code Sequence` może opisać ją kodami. Lista źródeł nie zastępuje opisu operacji.

## Rozwiązany przykład

W szkoleniowym archiwum obraz P uzyskano przez zmianę kontrastu pikseli obrazu S. Obraz R dodano jako widok porównawczy i nie użyto go do obliczeń. Źródłem P jest S; R jest obrazem powiązanym; zmianę kontrastu opisuje pole powstania obrazu. Jeżeli przy odnośniku do S podano `Spatial Locations Preserved = YES`, to zachowano położenia pikseli w opisanym przetworzeniu, niekoniecznie ich wartości. Zmiana kontrastu może zmienić wartość bez przesunięcia piksela.

## Zadanie samodzielne

W czterech fikcyjnych rekordach A i B posłużyły do stworzenia obrazu D. Rekord C dodano jako poglądowy, nie był wejściem algorytmu. Opis D zawiera „połączenie dwóch obrazów”, bez szczegółowych parametrów.

1. Wskaż role A, B i C dla D i przypisz każdą rolę do odpowiedniej sekwencji.
2. Czy z identyfikatorów A i B można odtworzyć wszystkie parametry przetwarzania?
3. Druga karta zawiera sam opis „zmiana kontrastu”, ale nie pokazuje sekwencji źródeł. Czy jest to dowód, że nie było obrazu źródłowego? Co zapisałbyś w notatce audytowej?

## Odpowiedź i uzasadnienie

1. **A i B → Source Image Sequence**, bo rzeczywiście użyto ich do utworzenia D. **C → Referenced Image Sequence**, bo ma znaczenie porównawcze, ale nie jest wejściem przetworzenia.
2. **Nie.** Identyfikatory odpowiadają na pytanie „z czego”, a nie „jak, z jakimi parametrami”. Opis mówi, że obrazy połączono, nie odtwarza całej operacji.
3. **Nie.** „W dostępnym zapisie nie wskazano identyfikatora obrazu źródłowego; nie można go ustalić na podstawie tych metadanych”. Brak pola na tej karcie nie rozstrzyga historii obrazu.

To ćwiczenie o metadanych syntetycznych. Nie potwierdza jakości rekonstrukcji ani żadnego rozpoznania.

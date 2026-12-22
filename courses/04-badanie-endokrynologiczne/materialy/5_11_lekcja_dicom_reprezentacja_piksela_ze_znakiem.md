# 5.11. Te same bity piksela, inna liczba

## Cel
Po tej lekcji odczytasz przykładową zapisaną wartość piksela i wyjaśnisz, dlaczego bez pola Pixel Representation nie da się bezpiecznie rozstrzygnąć, co oznacza dany wzorzec bitów.

## Teoria
W całkowitoliczbowych danych pikselowych DICOM pole **Bits Stored** określa liczbę bitów zawierających wartość próbki. **Pixel Representation** (0028,0103) mówi, jak interpretować te bity: 0 oznacza liczbę bez znaku, a 1 liczbę ze znakiem w kodzie uzupełnień do dwóch. Dla 12 zapisanych bitów najwyższy z nich ma pozycję 11, licząc od zera. W trybie ze znakiem, gdy ten bit jest ustawiony, od wartości bez znaku odejmujemy 2¹², czyli 4096. Czterech dodatkowych bitów w 16-bitowym miejscu zapisu nie używamy jako części tej próbki.

Odczytana w ten sposób liczba to wartość zapisana, nie jasność na ekranie, jednostka fizyczna ani wniosek diagnostyczny. Do kolejnych przeliczeń i wyświetlania służą osobne informacje.

## Przykład rozwiązany
W ćwiczeniu zapisano 12 bitów **1111 1111 1110**. Bez znaku to 4094. Ze znakiem najwyższy zapisany bit jest równy 1, więc otrzymujemy 4094 − 4096 = **−2**. Sama sekwencja bitów nie podpowiada, który wariant wybrać. W fikcyjnym zestawie, gdzie Pixel Representation = 1, prawidłowy odczyt to −2.

## Zadanie
Dwie fikcyjne próbki mają po 12 zapisanych bitów: A = **1000 0000 0000**, B = **0000 0111 1111**. Odczytaj każdą jako liczbę bez znaku i ze znakiem. Którą próbkę da się odczytać tak samo w obu wariantach? Co odnotujesz, jeśli w ćwiczeniu nie podano Pixel Representation?

## Odpowiedź i uzasadnienie
- **A:** bez znaku 2048, ze znakiem 2048 − 4096 = **−2048**. Próbka zaczyna się od jedynki, więc wybór reprezentacji zmienia wynik.
- **B:** **127** w obu wariantach, bo najwyższy zapisany bit jest zerem.
- Jeśli pole nie jest znane, odnotuj, że reprezentacja nie została potwierdzona. Dla A podaj obie możliwości zamiast wybierać jedną po wyglądzie obrazu. Zgodność wyniku B nie potwierdza reprezentacji pozostałych pikseli.

Źródło: [DICOM PS3.5, §8.1.1 i §8.1.2: zapis danych pikselowych i reprezentacja próbki](https://dicom.nema.org/medical/dicom/current/output/chtml/part05/chapter_8.html).

# 5.5. Lekcja: pozycja czasowa obrazu MR nie jest długością ciągu echa

**Cel:** odróżnić numer pozycji w serii dynamicznej, planowaną liczbę pozycji w czasie i liczbę linii danych zbieranych po wzbudzeniu.

## Teoria

W klasycznym module MR Image DICOM pole **Temporal Position Identifier** (0020,0100) opisuje kolejność czasową obrazu w zestawie dynamicznym lub funkcjonalnym. **Number of Temporal Positions** (0020,0105) podaje łączną liczbę zaplanowanych pozycji w czasie; sam zapis liczby nie potwierdza, że wszystkie odpowiadające jej obrazy znajdują się w dostarczonym zestawie. **Echo Train Length** (0018,0091) mówi, ile linii przestrzeni k zebrano na jedno wzbudzenie na obraz. Nie jest licznikiem chwil obserwacji. Są to osobne osie opisu: jedna porządkuje obrazy w czasie, druga opisuje sposób zbierania danych do obrazu.

## Przykład rozwiązany

Fikcyjna karta MR ma **Temporal Position Identifier = 3**, **Number of Temporal Positions = 8** i **Echo Train Length = 12**. Obraz reprezentuje trzecią pozycję czasową; zaplanowano osiem pozycji; po jednym wzbudzeniu zbierano 12 linii przestrzeni k na obraz. Jedna karta nie dowodzi, że dostępnych jest osiem obrazów, ani że odstęp między dwiema pozycjami wynosi 12 jednostek czasu.

## Zadanie do samodzielnego wykonania

W dostarczonym zestawie fikcyjnych danych widzisz trzy obrazy. Dwa różne przekroje mają **Temporal Position Identifier = 2**, a trzeci obraz ma identyfikator **4**. Na każdej karcie zapisano **Number of Temporal Positions = 6** i **Echo Train Length = 16**.

1. Ile różnych pozycji czasowych jest reprezentowanych przez dostarczone obrazy i ile pozycji zaplanowano?
2. Czy dwie karty z pozycją 2 muszą oznaczać powielony obraz?
3. Czy z liczby 16 lub różnicy 4 − 2 można wyliczyć czas pomiędzy pozycjami w sekundach?

## Odpowiedź i uzasadnienie

1. **Dwie różne pozycje** (2 i 4); według metadanych zaplanowano **sześć**. Trzy obrazy nie muszą oznaczać trzech różnych pozycji.
2. **Nie.** Dwa przekroje mogą należeć do tej samej pozycji czasowej, zachowując odrębną treść.
3. **Nie.** 16 to liczba linii, a różnica identyfikatorów 4 − 2 to różnica pozycji, nie czas. Potrzebna jest wiarygodna informacja o czasie, a nie odczyt tych dwóch liczb.

Źródło: [DICOM PS3.3, tabela C.8-4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html). Ćwiczenie dotyczy fikcyjnych metadanych, nie interpretacji obrazów pacjenta.

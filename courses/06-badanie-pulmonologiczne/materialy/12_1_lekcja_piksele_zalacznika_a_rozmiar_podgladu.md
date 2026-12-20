# 12.1. Piksele załącznika to nie rozmiar podglądu

**Cel:** odróżnić wymiary fotograficznego lub filmowego załącznika zapisane w HL7 FHIR R5 od rozmiaru widocznego okna i od pomiaru fizycznego.

## Teoria

Pola `Attachment.width` i `Attachment.height` określają odpowiednio szerokość i wysokość obrazu zdjęcia lub wideo w pikselach. Każde może wystąpić najwyżej raz i ma typ `positiveInt`, więc podane zero nie jest poprawną wartością tego typu. Rozmiar miniatury w aplikacji nie mówi, ile pikseli ma załącznik. Piksele nie mówią też same, ile milimetrów ma widoczny obiekt: do przeliczenia byłaby potrzebna odpowiednia, zweryfikowana informacja o skali. Rozmiar pliku w bajtach jest odrębną informacją.

## Rozwiązany przykład

W fikcyjnym dokumencie zapisano `width=1600` i `height=900`. Okno podglądu ma 400 × 225 na ekranie. W opisie załącznika należy odczytać **1600 × 900 pikseli**; mniejsze okno nie zmienia tych metadanych. Proporcja liczb w obu zapisach to 16:9, ale z tego nie wynika ani skala w milimetrach, ani weryfikacja rzeczywistej zawartości pliku.

## Zadanie samodzielne

| Fikcyjny załącznik | Metadane szer. × wys. | Podgląd |
|---|---|---|
| A | 1280 × 720 | 320 × 180 |
| B | brak szerokości, wysokość 720 | 320 × 180 |
| C | 0 × 720 | 320 × 180 |
| D | 640 × 480 | 320 × 180 |

1. Co można zapisać jako zadeklarowane wymiary przy A, B i C? Czy wolno przepisać szerokość podglądu?
2. Oblicz proporcje zadeklarowanych wymiarów A i D. Czy podobny widok dowodzi równych proporcji plików lub przyczyny ich różnicy?
3. Czy z tych danych da się zmierzyć długość obiektu w milimetrach?

### Odpowiedź i uzasadnienie

1. **A:** 1280 × 720 px. **B:** 720 px wysokości, szerokość niepodana. **C:** 720 px wysokości, szerokość niepoprawna. Nie podstawiamy 320 z widoku ani zera za brak.
2. **A: 16:9; D: 4:3.** Wspólny rozmiar podglądu nie dowodzi tych samych wymiarów ani nie wyjaśnia sposobu wyświetlania. W razie potrzeby należy zweryfikować metadane względem pliku w uprawnionym środowisku testowym.
3. **Nie.** Nie ma danych o odpowiedniej skali fizycznej. Przykład sprawdza poprawność odczytu dokumentacji, nie pozwala interpretować klinicznie obrazu.

[Źródło: HL7 FHIR R5, szczegółowe definicje pól Attachment](https://hl7.org/fhir/R5/datatypes-definitions.html#Attachment.width).

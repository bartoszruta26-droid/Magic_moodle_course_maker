# 5.6. Obrót przed odbiciem: kolejność zmienia obraz na ekranie

[Wróć do programu](../course.md) · [Powiększenie ekranu a fizyczny rozmiar](5_6_lekcja_powiekszenie_ekranu_a_rozmiar_fizyczny.md)

**Cel:** Z dwóch pól prezentacji DICOM odtworzysz położenie znaczników w fikcyjnej siatce i odróżnisz zmianę wyświetlania od zmiany obrazu źródłowego.

## Teoria

W module *Spatial Transformation* pole `Image Rotation` (0070,0042) podaje obrót zgodny z ruchem wskazówek zegara: 0°, 90°, 180° lub 270°. Dopiero potem stosuje się `Image Horizontal Flip` (0070,0041), jeśli ma wartość `Y`. Odbicie poziome zamienia lewą i prawą stronę **już obróconego** widoku. Metadane prezentacji opisują wyświetlenie, a nie nową akwizycję ani zmianę stron ciała.

## Rozwiązany przykład

Obraz źródłowy zapisano jako dwa wiersze: **A B C / D E F**. Po obrocie 90° w prawo na ekranie są trzy wiersze **D A / E B / F C**. Po odbiciu poziomym każdego wiersza wynik to **A D / B E / C F**. Gdyby najpierw odbić źródło, a potem obrócić, wyszłoby **F C / E B / D A**. Te same dwie czynności w innej kolejności nie dają tego samego wyniku.

## Ćwiczenie samodzielne

Zachowaj źródło **A B C / D E F**. W nowej prezentacji `Image Rotation = 180`, a `Image Horizontal Flip = Y`. Zapisz siatkę po obrocie i po odbiciu. Czy litera A może zmienić widoczne położenie mimo niezmienionego pliku obrazu?

## Odpowiedź i uzasadnienie

Po obrocie jest **F E D / C B A**, a po odbiciu **D E F / A B C**. A przechodzi z górnego lewego do dolnego lewego pola widoku. To skutek prezentacji, a nie zmiany pikseli źródłowych. W zapisie medycznym nie wnioskuj o stronie ciała z samej strony ekranu po przekształceniach.

**Źródło:** [DICOM PS3.3, C.10.6: Spatial Transformation Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.10.6.html). Ćwiczenie na literach, bez rzeczywistych obrazów i interpretacji klinicznej.

# 5.11. Numer serii na ekranie a jej unikalny identyfikator

**Cel:** rozpoznasz, kiedy dwa wpisy oznaczają tę samą serię DICOM, mimo że ich etykiety ekranowe wyglądają podobnie lub inaczej.

## Teoria

W module General Series standard DICOM rozróżnia `Series Number` (0020,0011), czyli numer serii, oraz `Series Instance UID` (0020,000E), czyli jej unikalny identyfikator. Dwa różne badania mogą mieć serię o numerze 3. Łączenie rekordów wyłącznie po takim numerze może więc przypisać adnotację do niewłaściwego zestawu obrazów. Zgodność UID serii w poprawnych metadanych wiąże wpisy z tą samą serią, ale sama nie dowodzi zgodności konkretnego obrazu lub klatki.

## Przykład rozwiązany

Fikcyjna przeglądarka pokazuje dwie serie z różnych badań jako „Seria 3”. W metadanych pierwszej widnieje UID α, a drugiej UID β (symbole zastępują rzeczywiste wartości). Adnotacja powiązana z UID α nie pasuje do drugiej serii tylko dlatego, że oba numery to 3. Dwa obrazy, które mają UID α jako identyfikator serii, nadal mogą być różnymi obrazami tej serii.

## Ćwiczenie samodzielne

Zespół otrzymał cztery wpisy z fikcyjnego katalogu:

| Wpis | Numer serii | UID serii |
| --- | ---: | --- |
| A | 3 | α |
| B | 3 | β |
| C | 3 | α |
| D | 3 | niepodany w eksporcie |

Wskaż: (1) które wpisy można powiązać jako tę samą serię, (2) które dwa wpisy mają taki sam numer, ale na pewno różne UID, (3) którego wpisu nie da się przypisać bez uzupełnienia metadanych. Czy po połączeniu wpisów jako jednej serii można już potwierdzić zgodność klatki?

## Odpowiedź i uzasadnienie

A i C mają tę samą serię według UID. B ma UID β, a zatem różni się pod tym względem od A i C, choć numer jest taki sam. D pozostaje nieprzypisany: brak pola w eksporcie nie pozwala zastąpić go numerem serii. Zgodności konkretnej klatki nie potwierdza identyfikator serii. To próba przypisywania wpisów w katalogu, nie interpretacji obrazów ani kwalifikacji do badania.

Źródło: [DICOM PS3.3, General Series Module, tabela C.7-5a](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.3.html#table_C.7-5a).

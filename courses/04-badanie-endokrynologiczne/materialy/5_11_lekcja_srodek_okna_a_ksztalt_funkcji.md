# 5.11. Ten sam środek i szerokość okna, inna funkcja

**Cel:** przewidzieć, dlaczego te same wartości okna DICOM mogą dać różne poziomy wyjściowe, bez zmiany danych wejściowych. Używamy liczb syntetycznych, bez obrazów klinicznych.

## Teoria

Środek c i szerokość w to parametry, ale o przekształceniu decyduje także `VOI LUT Function`. W umownej skali wyjściowej od 0 do 1 funkcja `LINEAR_EXACT` rośnie liniowo między c − w/2 i c + w/2, a dalej utrzymuje skrajne wartości. `SIGMOID` przechodzi płynnie między poziomami za pomocą funkcji 1/(1 + exp(−4(x − c)/w)). Obie dają 0,5 w środku, lecz nie jednakowy wynik w innych punktach. To wartości na wejściu kolejnego etapu prezentacji, a nie odczyt fizyczny z obrazu ani gwarantowana jasność monitora.

## Przykład rozwiązany

Przy c = 50 i w = 20 dolna i górna granica liniowa to 40 i 60. Dla x = 40 funkcja `LINEAR_EXACT` daje 0, a `SIGMOID` około 0,119. Dla x = 60 otrzymujemy odpowiednio 1 i około 0,881. Przekształcenia inaczej rozkładają poziomy, choć wejście i oba parametry są identyczne.

## Ćwiczenie samodzielne

Dla c = 100 i w = 40 przeanalizuj x = 90, 100 i 110. Oblicz wyjście `LINEAR_EXACT`, używając wewnątrz okna wzoru (x − c)/w + 0,5. Następnie oblicz lub oszacuj wyjście `SIGMOID`. Czy różnica oznacza, że w jednym obrazie zmieniono wartości źródłowe?

## Odpowiedź i uzasadnienie

| Wejście x | LINEAR_EXACT | SIGMOID (zaokrąglenie) |
| ---: | ---: | ---: |
| 90 | 0,25 | 0,269 |
| 100 | 0,50 | 0,500 |
| 110 | 0,75 | 0,731 |

Nie. Różni się sposób mapowania tych samych liczb. Przed porównaniem prezentacji trzeba znać nie tylko środek i szerokość, ale też funkcję. Ćwiczenie nie określa, które ustawienie jest właściwe do oceny klinicznej.

Źródło: [DICOM PS3.3, C.11.2.1.3](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.11.2.html#sect_C.11.2.1.3).

# Lekcja 5.5: czas i głębokość na zapisie USG w trybie M

**Cel:** odróżnić czas i głębokość na schemacie M-mode oraz wyjaśnić, dlaczego nie jest to przestrzenny obraz szerokości klatki piersiowej.

## Teoria

Obraz 2D (B-mode) pokazuje przestrzenny przekrój. Zapis M-mode pokazuje, jak sygnał wzdłuż **jednej wybranej linii** zmienia się w czasie. Na poniższych schematach oś pozioma to czas w sekundach, a pionowa to głębokość w centymetrach. Długi ślad poziomy na stałej głębokości oznacza, że wzdłuż tej linii sygnał był widoczny przez dany czas, a nie że struktura była szeroka. W dokumentacji przed porównaniem odczytaj skalę i ustal położenie linii próbkowania.

## Przykład rozwiązany

Na papierowym schemacie ślad na głębokości 2 cm trwa od 1 s do 4 s. Odczytujemy czas 3 s, nie szerokość 3 cm. Nie wiemy, jaki jest przebieg sygnału na sąsiedniej linii przekroju 2D, bo schemat jej nie rejestruje.

## Zadanie

Porównaj trzy fikcyjne papierowe zapisy tej samej głębokości. Czas na osi poziomej wyrażono od początku każdego zapisu.

| Zapis | Linia próbkowania | Głębokość | Początek śladu | Koniec śladu |
| --- | --- | ---: | ---: | ---: |
| A | P | 2 cm | 0,5 s | 2,5 s |
| B | P | 2 cm | 1,0 s | 4,0 s |
| C | nieoznaczona | 2 cm | 0,0 s | 3,0 s |

1. Oblicz czas trwania śladu w A, B i C. Na której osi leży ta różnica?
2. Ktoś napisał: „B jest o jedną jednostkę szerszy niż A”. Zastąp to zdanie zapisem z właściwą jednostką i bez domysłu o anatomii.
3. B i C trwają tyle samo. Jakiej informacji brakuje, by stwierdzić, że linie próbkowania są porównywalne? Czy z równego czasu można wnioskować o całym przekroju 2D?

## Odpowiedź i uzasadnienie

1. A: 2,0 s, B: 3,0 s, C: 3,0 s. Różnice dotyczą osi poziomej, czyli czasu.
2. „Ślad w B trwał o 1,0 s dłużej niż w A, na tej samej umownej głębokości.” Nie przypisujemy temu zmiany rozmiaru.
3. W C brakuje położenia linii próbkowania w przekroju, więc nie wiadomo, czy odpowiada linii P. Nawet przy tej samej linii równe czasy odnoszą się do sygnału wzdłuż linii, nie do całego obrazu.

**Źródła:** [Stanowisko ERS w sprawie ultrasonografii klatki piersiowej, przykłady B-mode i M-mode](https://publications.ersnet.org/content/erj/57/3/2001519) oraz [DTU, omówienie osi M-mode](https://home.healthtech.dtu.dk/jw/webbook/Ultrasound/main.pdf#page=14). Karta uczy odczytu osi, nie rozpoznawania choroby ani samodzielnej obsługi aparatu.

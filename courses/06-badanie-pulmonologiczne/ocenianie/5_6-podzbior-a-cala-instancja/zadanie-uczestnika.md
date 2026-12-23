# 5.6. Odsyłacz do części klatek a odsyłacz do całej instancji (8 pkt)

**Cel:** sprawdzić, czy odsyłacz obejmuje zadeklarowany zakres klatek i czy wyciąg wystarcza do weryfikacji.

## Teoria i przykład rozwiązany

W makrze odsyłacza do obrazu DICOM `Referenced Frame Number` wskazuje numery klatek we wskazanej instancji. Przy odsyłaczu do części obrazu wieloklatkowego, bez odsyłacza do segmentu, potrzebne są numery tych klatek. W pełnym, udokumentowanym odsyłaczu do całej instancji pole to nie jest obowiązkowe z tego powodu. Brak pola w wyciągu, który nie musi kopiować wszystkich atrybutów, nie dowodzi braku w źródle.

Przykład: instancja X ma pięć klatek. Odsyłacz z numerami 2 i 4 obejmuje dwie klatki X. Nie można go uznać za odsyłacz do całej instancji tylko dlatego, że oba numery są poprawne.

## Zadanie

Poniższy rejestr jest fikcyjny. Instancja A ma cztery klatki, B ma trzy. Żaden odsyłacz nie dotyczy segmentu. W kolumnie „zamiar” podano niezależny, wcześniej zapisany zakres.

| Karta | Zamiar | Dostępny zapis | Numery klatek w dostępnym zapisie |
|---|---|---|---|
| K1 | cała A | pełny odsyłacz | brak pola |
| K2 | klatki 1 i 3 w A | pełny odsyłacz | 1, 3 |
| K3 | klatka 2 w B | pełny odsyłacz | brak pola |
| K4 | klatka 2 w B | skrócony wyciąg | brak pola w wyciągu |

1. Ile klatek obejmują odpowiednio K1 i K2? Uzasadnij różnicę.
2. Oceń zgodność K3 z zamiarem. Jakiego wpisu wymaga ta karta?
3. Czy można tak samo ocenić K4? Podaj następny krok weryfikacji.
4. Czy z poprawnego odsyłacza wynika, że klatki wczytano do wyświetlenia? Wyjaśnij różnicę między zakresem odsyłacza a faktycznie wyświetlanym materiałem.

Źródło: [DICOM PS3.3, C.18.4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.4.html). Nie użyto obrazów ani danych pacjentów.

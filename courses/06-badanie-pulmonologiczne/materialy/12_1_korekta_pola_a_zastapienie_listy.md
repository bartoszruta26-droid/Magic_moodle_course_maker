# 12.1. Korekta jednego pola nie działa tak samo jak korekta listy

**Cel:** Przewidzisz, co zachowa się w fikcyjnym zapisie po zastosowaniu korekty do obiektu, a co zastąpi nowa lista.

## Teoria

W JSON Merge Patch obiekt może zmieniać tylko podane pola także wewnątrz zagnieżdżonego obiektu. Pozostałe pola tego obiektu zostają, o ile nie ma osobnej instrukcji usunięcia. Lista działa inaczej: nowa lista zastępuje całą poprzednią. Jednoelementowa lista w korekcie nie oznacza „edytuj tylko pierwszą pozycję” ani „dopisz ten element”. To reguła danego formatu, a nie ogólne zachowanie każdego systemu dokumentacji.

## Rozwiązany przykład

Fikcyjna karta ma zapis `{"notatka":{"tekst":"wersja A","źródło":"karta 1"},"załączniki":["rysunek","tabela"]}`. Korekta `{"notatka":{"tekst":"wersja B"},"załączniki":["tabela"]}` zmieni tekst, zachowa źródło „karta 1” i zastąpi całą listę. W wyniku zostanie „tabela”; „rysunek” nie będzie już pozycją tej listy. Nie wynika z tego, że plik rysunku został skasowany z innego miejsca.

## Ćwiczenie samodzielne

Zapis szkolny wygląda tak:

`{"opis":{"miejsce":"sala A","tekst":"kopia robocza"},"podpisy":["obserwator","prowadzący"]}`

Porównaj dwie **niezależne** korekty stosowane do tego zapisu:

- **P:** `{"opis":{"tekst":"zapis poprawiony"}}`
- **Q:** `{"opis":{"tekst":"zapis poprawiony"},"podpisy":["prowadzący"]}`

Podaj pełny zapis po każdej korekcie. Wskaż, czy Q tylko potwierdza istniejący wpis „prowadzący”, czy zmienia skład listy. Jeśli celem jest wyłącznie poprawa tekstu, wybierz właściwą korektę i zapisz, które pola sprawdzisz w ponownym odczycie.

## Odpowiedź i uzasadnienie

Po P: `{"opis":{"miejsce":"sala A","tekst":"zapis poprawiony"},"podpisy":["obserwator","prowadzący"]}`. Po Q: `{"opis":{"miejsce":"sala A","tekst":"zapis poprawiony"},"podpisy":["prowadzący"]}`. W Q lista została zastąpiona, więc wpis „obserwator” znika z tej listy. Do samej poprawy tekstu wybierz P: sprawdź nowy tekst, zachowane miejsce oraz oba wpisy listy, zamiast polegać wyłącznie na komunikacie „zapisano”. Przykład nie dotyczy podpisów elektronicznych ani prawdziwej dokumentacji.

Źródło: [RFC 7396, sekcja 2](https://www.rfc-editor.org/rfc/rfc7396.html#section-2).

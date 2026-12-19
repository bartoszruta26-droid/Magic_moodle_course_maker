# Moduł 8. Ta sama wartość zmierzona nie oznacza tej samej odpowiedzi

**Cel:** obliczysz różnicę między celem a odczytem i rozpoznasz, jak zmiana celu może zmienić odpowiedź regulatora bez zmiany odczytu.

## Teoria

W prostym modelu ujemnego sprzężenia zwrotnego czujnik podaje odczyt, a regulator porównuje go z wartością docelową. Odpowiedź ma zmniejszać różnicę. Jeżeli zmienia się cel, ten sam odczyt może wymagać innej odpowiedzi. Samo zauważenie, że regulator zaczął działać, nie wyjaśnia, czy zmienił się pomiar, czy cel.

Użyjemy papierowego modelu temperatury. Różnica to **cel − odczyt**. Ustalamy umowną regułę: różnica dodatnia to polecenie „grzej”, ujemna „chłódź”, a zero „bez korekty”. Prawdziwe regulatory i organizmy mogą działać w zakresie tolerancji, z opóźnieniem i więcej niż jedną drogą odpowiedzi.

## Rozwiązany przykład

Czujnik podaje 20 jednostek. Przy celu 22 różnica wynosi +2, więc model każe grzać. Przy celu 18 z tego samego pomiaru wynika −2 i model każe chłodzić. Zmieniło się odniesienie, nie odczyt.

## Ćwiczenie samodzielne

Zapisz różnicę i odpowiedź dla każdej karty.

| Karta | Cel | Odczyt |
| --- | ---: | ---: |
| A | 24 | 21 |
| B | 21 | 21 |
| C | 24 | 25 |
| D | nie zapisano | 21 |

Wskaż, co różni A i B, a co różni A i C. Czy można wywnioskować odpowiedź dla D z samego odczytu?

## Odpowiedź i uzasadnienie

- A: +3, grzej. B: 0, bez korekty. Między A i B odczyt się nie zmienił, ale cel się zmienił.
- C: −1, chłódź. Między A i C zmienił się odczyt, a cel pozostał 24.
- D: nie da się ustalić nawet znaku różnicy bez wartości docelowej. Brak danych nie jest równowagą.

Model nie wyznacza temperatur docelowych u ludzi i nie służy do oceny objawów.

Źródło: [OpenStax, Anatomy and Physiology 2e, 1.5 Homeostasis](https://openstax.org/books/anatomy-and-physiology-2e/pages/1-5-homeostasis).

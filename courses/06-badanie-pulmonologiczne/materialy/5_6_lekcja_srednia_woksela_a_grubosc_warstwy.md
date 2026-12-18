# 5.6. TK: średnia w wokselu nie pokazuje jego wnętrza

**Cel:** obliczysz przybliżony odczyt grubszego woksela i wyjaśnisz, dlaczego identyczna liczba HU nie dowodzi identycznego składu.

## Teoria

Woksel to element obrazu o określonej objętości. Jeśli obejmuje fragmenty różniące się osłabianiem promieniowania, wynik w uproszczonym modelu przypomina średnią ważoną ich udziałem. To efekt objętości częściowej. Grubsza warstwa może uśrednić mały element z sąsiednimi obszarami. Mniejsza grubość może zmniejszać ten efekt, ale sama w sobie nie usuwa innych ograniczeń obrazu.

W tym zadaniu warstwy papierowe mają jednakowe grubości. Dodajemy ich fikcyjne wartości HU i dzielimy przez liczbę warstw. To model edukacyjny, nie algorytm rekonstrukcji ani sposób odtworzenia wnętrza rzeczywistego woksela z raportu.

## Rozwiązany przykład

W trzech sąsiednich cienkich warstwach w tym samym miejscu zapisano: **+120, −480 i −480 HU**. Ich idealizowany odczyt w grubej warstwie to (120 − 480 − 480) ÷ 3 = **−280 HU**. Nie wynika z tego, że którakolwiek cienka warstwa miała dokładnie −280 HU. Zmiana okna wyświetlania może inaczej pokazać tę liczbę, lecz nie odtworzy trzech liczb, jeżeli zachował się tylko uśredniony zapis.

## Ćwiczenie

Ułóż dwa stosy papierowych kartek:

| Stos | Cztery cienkie warstwy w HU |
| --- | --- |
| A | −600, −600, 0, 0 |
| B | −300, −300, −300, −300 |

1. Oblicz idealizowany odczyt po połączeniu wszystkich czterech warstw w każdym stosie.
2. Dla A połącz tylko dwie pierwsze kartki, a potem tylko dwie ostatnie. Oblicz odczyty obu połówek.
3. Napisz zdanie do fikcyjnej notatki: czy z samej zgodności dwóch odczytów grubych warstw można uznać, że ich wnętrze wygląda jednakowo?

## Odpowiedź i uzasadnienie

1. Oba wyniki to **−300 HU**: suma w A i B wynosi −1200 HU, a liczba równych warstw to cztery.
2. Pierwsza połowa A daje **−600 HU**, druga **0 HU**. Krótszy zakres uśredniania w tym modelu zachowuje ich różnicę.
3. „Jednakowy odczyt grubej warstwy nie rozstrzyga o wartościach w jej częściach”. Odczyty A i B są równe, mimo że rozkłady były różne. Nie przypisujemy wartości żadnej rzeczywistej tkance ani zmianie chorobowej.

**Źródło:** [IAEA, Quality Assurance Programme for Computed Tomography, część o efekcie objętości częściowej](https://www-pub.iaea.org/MTCD/Publications/PDF/Pub1557_web.pdf#page=35).

[Program: 5.6. Tomografia komputerowa klatki piersiowej](../course.md#56-tomografia-komputerowa-klatki-piersiowej).

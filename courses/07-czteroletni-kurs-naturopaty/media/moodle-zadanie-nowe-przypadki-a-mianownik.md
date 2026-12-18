# Zadanie Moodle: tyle samo nowych przypadków, różne mianowniki

**Powiązanie:** moduł 88, epidemiologia. **Cel:** obliczysz zapadalność skumulowaną i chorobowość punktową dla dwóch fikcyjnych grup oraz wyjaśnisz, dlaczego te miary nie odpowiadają na to samo pytanie.

## Teoria i przykład

Przy pełnej obserwacji zamkniętej grupy zapadalność skumulowana to odsetek osób, u których cecha pojawiła się w okresie, wśród osób **bez cechy na początku**. Chorobowość punktowa opisuje udział osób **mających cechę w danej chwili** w całej grupie. Przykład: w grupie 20 osób dwie mają cechę na początku i u czterech kolejnych pojawia się ona w okresie. Nikt jej nie traci. Zapadalność skumulowana to **4/18**, a chorobowość na koniec **6/20**.

## Polecenie

Scenariusz szkoleniowy dotyczy umownej cechy Z. Grupy się nie zmieniają, wszyscy są obserwowani do końca miesiąca.

| Grupa | Wszystkie osoby | Mają cechę na początku | Nowe przypadki | Cecha ustąpiła u osób z pierwszej kolumny przypadków |
|---|---:|---:|---:|---:|
| A | 50 | 10 | 8 | 2 |
| B | 100 | 20 | 8 | 0 |

Zakładamy, że żaden nowy przypadek nie ustąpił w tym miesiącu.

1. Oblicz zapadalność skumulowaną w A i B.
2. Oblicz chorobowość punktową na koniec w A i B.
3. Wyjaśnij, dlaczego zdanie „w obu grupach zapadalność była taka sama, bo pojawiło się po osiem nowych przypadków” jest mylące.
4. Czy dwie osoby, u których cecha ustąpiła, odejmiesz od liczby nowych przypadków?

## Klucz

1. **A: 8/40 = 20%; B: 8/80 = 10%.**
2. **A: (10 + 8 − 2)/50 = 32%; B: (20 + 8)/100 = 28%.**
3. Licznik jest taki sam, ale w B grupa bez cechy na początku jest dwa razy większa. Liczba zdarzeń to nie to samo co udział nowych przypadków w grupie narażonej na ich wystąpienie.
4. Nie. Cecha ustąpiła u dwóch osób, które miały ją już na początku. Odjęcie dotyczy liczby istniejących przypadków na koniec miesiąca.

## Kryteria: 8 punktów

- Dwa poprawne wyniki zapadalności: po 1 pkt; dwa właściwe mianowniki: 1 pkt.
- Dwa poprawne wyniki chorobowości: po 1 pkt; uwzględnienie ustąpienia w A: 1 pkt.
- Wyjaśnienie różnych mianowników oraz poprawna odpowiedź dotycząca ustąpienia: po 1 pkt.

Przykład jest rachunkowy, nie dotyczy choroby ani skuteczności praktyki.

- [Program kursu: moduł 88](../course.md)
- [CDC: Principles of Epidemiology, miary częstości](https://stacks.cdc.gov/view/cdc/13178/cdc_13178_DS1.pdf#page=196)

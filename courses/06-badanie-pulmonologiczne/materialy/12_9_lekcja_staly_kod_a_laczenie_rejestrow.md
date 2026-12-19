# 12.9. Stały kod pozwala połączyć dwa rejestry

**Cel:** rozpoznać, kiedy wspólny kod umożliwia połączenie dwóch fikcyjnych tabel, choć w żadnej z nich nie ma nazwisk. Używamy wyłącznie papierowych wpisów ćwiczeniowych.

## Teoria

Usunięcie nazwiska nie sprawia, że pozostałych danych nie można z niczym połączyć. Jeśli ten sam kod oznacza tę samą osobę w dwóch zbiorach, odbiorca obu tabel może skleić informacje według kodu, nawet bez wiedzy, czyj to kod. Oddzielny klucz łączący kody z tożsamością to jeszcze inny element: jego brak u odbiorcy nie usuwa możliwości połączenia dwóch tabel z tymi samymi kodami.

## Rozwiązany przykład

Tabela ćwiczeniowa „obecność” mówi, że **K7** ma jeden potwierdzony wpis. Tabela „ankieta” mówi, że **K7** wybrał odpowiedź B. Odbiorca obu tabel może połączyć obecność z odpowiedzią ankietową. Nie ustala to nazwiska. Jeśli druga tabela użyje **Q3** i nie ma mapy między kodami, nie da się wykonać **tego konkretnego** połączenia przez identyczny kod. Nie jest to dowód, że nie istnieje inna droga powiązania.

## Ćwiczenie samodzielne

Prowadzący fikcyjne zajęcia chce przekazać koleżance tylko łączną liczbę odnotowanych obecności.

| Tabela obecności | Liczba wpisów | Tabela ankiety | Odpowiedź |
|---|---:|---|---|
| K1 | 2 | K3 | C |
| K2 | 0 | K1 | A |
| K3 | 1 | K8 | B |

1. Które kody można połączyć? Zapisz te pary.
2. Czy brak K2 w ankiecie oznacza, że osoba nie odpowiedziała? Czy znasz tożsamość K1?
3. Przygotuj krótkie zdanie dla koleżanki, które odpowiada na jej pytanie bez przesyłania kodów i odpowiedzi. Czy mówisz o liczbie wpisów, czy osób?

## Odpowiedź i uzasadnienie

1. **K1: dwa wpisy i odpowiedź A; K3: jeden wpis i odpowiedź C.** Wiersze można zestawić niezależnie od ich kolejności.
2. Nie. Nie ma odpowiadającego wiersza w udostępnionej tabeli; przyczyna nie jest podana. Tożsamość K1 nie wynika z kodu.
3. „W fikcyjnym rejestrze zarejestrowano łącznie **3 wpisy obecności**.” To suma 2 + 0 + 1, nie liczba uczestników. Przesłanie całych tabel dodałoby dane, których nie potrzeba do odpowiedzi.

**Źródło pojęcia łączliwości:** [Europejska Rada Ochrony Danych, materiały dotyczące pseudonimizacji, glosariusz](https://www.edpb.europa.eu/system/files/2025-01/edpb_guidelines_202501_pseudonymisation_en.pdf#page=45). Ćwiczenie nie rozstrzyga statusu prawnego konkretnego zbioru.

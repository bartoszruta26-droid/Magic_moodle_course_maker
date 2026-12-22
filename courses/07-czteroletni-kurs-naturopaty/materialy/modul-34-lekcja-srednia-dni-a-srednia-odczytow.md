# Moduł 34. Średnia z dni to nie zawsze średnia z odczytów

**Cel:** Dobierzesz wagi do pytania o średnią z dwóch dni lub ze wszystkich odczytów i policzysz wynik wraz z niepewnością standardową.

## Teoria

Jeżeli pierwszego dnia zrobiono mniej odczytów, zwykła średnia ze wszystkich odczytów bardziej odzwierciedla drugi dzień. To właściwe, gdy każdy odczyt ma mieć jednakowy udział. Jeśli jednak chcesz, by **każdy z dwóch konkretnych dni miał równy udział**, najpierw liczysz średnią każdego dnia, a potem średnią tych dwóch liczb.

W modelu tego ćwiczenia każdy dzień ma własną, wspólną dla jego odczytów składową o niepewności standardowej b. Każdy odczyt ma ponadto niezależną składową o niepewności s. Zakładamy niezależne efekty dwóch dni oraz niezależność obu rodzajów składowych. Dla średniej dnia o n odczytach wariancja wynosi b² + s²/n. Dla średnich dni x₁, x₂ i ich wag w₁, w₂ wynik to w₁x₁ + w₂x₂, a wariancja wyniku to:

u² = w₁²(b² + s²/n₁) + w₂²(b² + s²/n₂).

Niepewność standardowa u jest pierwiastkiem z wariancji. Zwiększenie liczby odczytów jednego dnia zmniejsza składnik s²/n tego dnia, ale nie wspólny dla niego składnik b².

## Rozwiązany przykład

Na fikcyjnym stanowisku pomiarowym w pierwszym dniu dwa odczyty dały średnią 20, w drugim osiem dało średnią 30. Przyjmij b = 2 i s = 4 w jednostkach odczytu. Wariancje dziennych średnich wynoszą 12 i 6.

- **Każdy dzień liczy się tak samo:** wagi ½ i ½. Średnia to 25, a u = √[(12 + 6)/4] ≈ **2,12**.
- **Każdy odczyt liczy się tak samo:** wagi dni 0,2 i 0,8. Średnia to 28, a u = √(0,04 × 12 + 0,64 × 6) ≈ **2,08**.

Mniejsza niepewność drugiego wyniku nie odpowiada na pytanie o średnią dwóch równoważnych dni. Wyniki dotyczą dwóch inaczej zdefiniowanych średnich.

## Zadanie do samodzielnego wykonania

W pierwszym dniu trzy odczyty dają średnią 40, w drugim dziewięć odczytów daje 52. Przyjmij b = 3 i s = 3. Oblicz średnią i jej niepewność, jeśli oba dni mają być równoważne. Porównaj ze średnią ze wszystkich odczytów. Którą parę liczb wpiszesz, jeśli polecenie brzmi „połowa wagi na każdy dzień”?

### Odpowiedź i uzasadnienie

Wariancje dziennych średnich to 12 i 10. Dla równych wag dni średnia wynosi **46**, u = √5,5 ≈ **2,35**. Dla równych wag odczytów wagi dni to ¼ i ¾; średnia wynosi **49**, u = √6,375 ≈ **2,52**. Do raportu z poleceniem „połowa wagi na każdy dzień” wpiszesz 46 i 2,35. Sam wybór wag nie mówi nic o wyniku w innym dniu, a wspólna niepewność obu dni, gdyby występowała, wymagałaby uwzględnienia zależności.

**Źródło metody:** [JCGM 100:2008 (GUM), §5.1.2 i §5.2](https://www.iso.org/sites/JCGM/GUM/JCGM100/C045315e-html/C045315e_FILES/MAIN_C045315e/05_e.html). Przykłady są fikcyjne; nie są interpretacją oznaczeń klinicznych.

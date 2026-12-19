# Moduł 104. Przedział ufności średniego efektu a przedział predykcji

Rok IV · Semestr VII · Metodologia badań naukowych i medycyna oparta na dowodach  
[Wróć do programu](../course.md) · Czas: około 15 minut  
Warto wcześniej przeczytać: [„Nie wykazano różnicy” to nie to samo co „różnica jest mała”](modul-104-lekcja-brak-roznicy-a-precyzja.md).

## Cel

Po lekcji wybierzesz właściwy przedział do dwóch pytań: jak precyzyjnie oszacowano średni efekt wielu badań i jak różny może być efekt w nowym, porównywalnym badaniu.

## Teoria

W metaanalizie z efektami losowymi model dopuszcza, że efekty w poszczególnych badaniach naprawdę się różnią. **Przedział ufności** przy wyniku zbiorczym dotyczy niepewności oszacowania **średniego efektu**. **Przedział predykcji** pozwala opisać rozrzut efektów między badaniami i pokazuje, jakie wartości efektu można przewidywać w kolejnym **podobnym badaniu**, jeśli przyjęty model pasuje. Nie jest przewidywaniem wyniku pojedynczej osoby ani gwarancją dla dowolnego nowego miejsca. Przy niewielu badaniach jego granice mogą być bardzo niepewne.

W ćwiczeniu mierzona jest różnica punktów na tym samym quizie: wynik po zajęciach z kartami minus wynik po zajęciach bez kart. Zero oznacza brak różnicy, plus oznacza wynik na korzyść zajęć z kartami. Przedziały są fikcyjne i podane do odczytu, nie do obliczenia.

## Przykład rozwiązany

Metaanaliza fikcyjnych warsztatów podaje średnią różnicę **+3 punkty**, 95% przedział ufności **od +2 do +4**, a 95% przedział predykcji **od −2 do +8**.

- Pytanie „Jak precyzyjnie oszacowano średnią różnicę?” odsyła do **+2 do +4**. W tym modelu średnia różnica jest dodatnia.
- Pytanie „Czy w nowym podobnym warsztacie efekt może być zerowy lub ujemny?” odsyła do **−2 do +8**. Przedział zawiera zero i liczby ujemne, więc takie efekty są zgodne z przewidywaniem modelu.
- Wniosek „każdy warsztat poprawi wynik o co najmniej 2 punkty” myli oba przedziały.

## Praktyka samodzielna

Dwie niezależne fikcyjne metaanalizy używają tej samej skali i tego samego poziomu 95%.

| Zestaw | Średni efekt | Przedział ufności | Przedział predykcji |
|---|---:|---|---|
| A | +2 | od +1 do +3 | od +0,5 do +3,5 |
| B | +2 | od +1 do +3 | od −3 do +7 |

1. Narysuj wspólną oś od −4 do +8. Nanieś cztery przedziały i zaznacz zero. Zapisz, które przedziały mają tę samą szerokość oraz który z przedziałów predykcji jest szerszy i o ile.
2. Oceń zdanie: „Skoro obie metaanalizy podają tę samą średnią i przedział ufności, tak samo przewidują wynik w innym podobnym warsztacie”.
3. W zestawie B zaplanowano teraz zajęcia dla grupy wiekowej, której nie uwzględniono w żadnym badaniu. Czy przedział B daje już wiarygodną prognozę dla tej grupy?

## Odpowiedzi z uzasadnieniem

1. Oba przedziały ufności mają szerokość **2 punkty**. Przedział predykcji A ma szerokość **3 punkty**, B **10 punktów**, czyli B jest szerszy o **7 punktów**. Tylko przedział predykcji B zawiera zero.
2. **Nie.** Niepewność oszacowania średniej wygląda tak samo, ale przewidywany rozrzut efektów różni się. Zakres A pozostaje dodatni w modelu, B obejmuje zero i wartości ujemne. Żaden nie jest gwarancją.
3. **Nie.** Przed użyciem wyniku trzeba sprawdzić, czy nowe warunki są porównywalne z badanymi. Tu nie ma danych pozwalających przyjąć podobieństwo tej grupy; szeroki przedział nie rekompensuje tej luki.

Źródło: [Cochrane Handbook, rozdział 10, sekcje 10.10.4.2–10.10.4.3](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10), interpretacja metaanalizy i jej przedziałów predykcji. Dane warsztatów są wyłącznie dydaktyczne.

# 12.8. Przedział dla średniej a przedział dla kolejnego odczytu

**Cel:** obliczyć dwa przedziały z tej samej fikcyjnej próby i wybrać ten, który odpowiada zadanemu pytaniu.

## Teoria i przykład

Przedział ufności dla średniej opisuje precyzję oszacowania średniej populacyjnej. Przedział predykcji dla jednej nowej obserwacji obejmuje dodatkowo zmienność poszczególnych odczytów. W ćwiczeniu zakładamy niezależne odczyty z rozkładu normalnego i niezmienione warunki. Przy średniej m, odchyleniu standardowym s, liczebności n i odpowiedniej wartości krytycznej t:

- przedział ufności dla średniej: m ± t × s/√n;
- przedział predykcji dla jednego nowego odczytu: m ± t × s × √(1 + 1/n).

Przykład: m = 60, s = 5, n = 25, t = 2,064. Przedział dla średniej to [57,94; 62,06], a dla nowego odczytu [49,48; 70,52], po zaokrągleniu końców. Nowy odczyt 68 nie mieści się w pierwszym, lecz mieści się w drugim. Nie przeczy to oszacowaniu średniej.

## Zadanie (8 pkt)

Na fikcyjnym stanowisku edukacyjnym otrzymano **16 niezależnych odczytów** z demonstracyjnego symulatora. Średnia wynosi **100**, odchylenie standardowe **8**, a wartość krytyczna dla przedziałów 95% wynosi **t = 2,131**. Jednostki są umowne.

1. Oblicz przedział ufności dla średniej.
2. Oblicz przedział predykcji dla jednego nowego odczytu. Zaokrąglij końce obu przedziałów do dwóch miejsc.
3. Nowy odczyt to 111. W którym przedziale się mieści i jaki wniosek jest uzasadniony?
4. Czy ten sam przedział predykcji można bez sprawdzenia zastosować po zmianie ustawień symulatora? Wyjaśnij.

[Źródło wzoru predykcji: NIST, Prediction Limits](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/predlimi.htm). Żadna z granic nie jest progiem klinicznym.

# 1.6. Odstęp czasu zmienia wagę filtru, lecz nie uzupełnia pomiaru

**Cel:** przeliczyć wpływ odstępu czasu w prostym filtrze modelowym i odróżnić wytworzony odczyt od zaobserwowanej próbki.

## Teoria

W poprzednim ćwiczeniu pozostałość starego odczytu malała o połowę przy **każdej próbce**. Można zdefiniować inny model: pozostałość maleje o połowę co **2 sekundy**. Jeżeli w całym rozpatrywanym odstępie wejście w modelu ma stałą wartość x, to po Δt sekundach filtr daje **yₙ = x + (yₛ − x)·2^(−Δt/2 s)**. yₛ to stan na początku odstępu. Po 2 s zostaje połowa różnicy względem x, a po 4 s jedna czwarta. To model wykładniczej odpowiedzi pierwszego rzędu. Przy brakującym pomiarze nie wiadomo, czy wejście rzeczywiście było stałe; obliczenie pod tym założeniem nie odtwarza brakujących próbek.

## Rozwiązany przykład

W fikcyjnym modelu sygnału kalibracyjnego wejście od chwili 0 jest znane i wynosi stale 4, a filtr zaczyna od 12. Po jednym odstępie 4 s wynik to **4 + (12 − 4)/4 = 6**. Po dwóch kolejnych odstępach po 2 s otrzymujemy **8**, a potem **6**. Ten sam wynik końcowy wynika ze znanej stałości wejścia i tego samego upływu czasu, nie z liczby aktualizacji.

## Zadanie samodzielne

1. Filtr startuje od 18 przy znanym stałym wejściu 2. Ile pokaże po 2 s i po 6 s od początku?
2. Porównaj jeden odstęp 6 s z trzema odstępami po 2 s. Co powinno pokazać obliczenie na końcu przy podanych założeniach?
3. W innym zapisie wartości wejściowe w chwili 0 i 6 s wynoszą 2, lecz przez 6 sekund brak jakichkolwiek innych danych. Czy ten sam rachunek dowodzi, że nie było krótkiego skoku?

### Odpowiedź i uzasadnienie

1. **10 po 2 s** (2 + 16/2) i **4 po 6 s** (2 + 16/8).
2. W obu przypadkach **4**. Trzy połowy oznaczają pozostawienie 1/8 początkowej różnicy. W trzech krokach po 2 s wyniki to 10, 6 i 4.
3. **Nie.** Dwa punkty końcowe mogą wyglądać tak samo przy różnych przebiegach między nimi. Raport powinien odróżnić odcinek bez danych od odcinka o potwierdzonej stałej wartości. To ćwiczenie jakości zapisu, nie interpretacja rzeczywistego oddechu.

[Źródło modelu wykładniczej odpowiedzi pierwszego rzędu: OpenStax, obwody RC](https://openstax.org/books/university-physics-volume-2/pages/10-5-rc-circuits).

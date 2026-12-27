# 6.8. Praktyka formująca: wiek obiektu, okres obserwacji i seria pochodzenia

🧭 Temat programowy: starzenie się a oś gonadalna, w obrębie 6.8. W tej samodzielnej, **nieocenianej** praktyce uczymy się tylko ogólnego problemu interpretowania zmian w czasie: wiek, okres i kohorta (APC). Ćwiczymy na całkowicie fikcyjnych papierowych albumach wydawanych w umownym kalendarzu. Nie korzystamy z opisów osób, danych medycznych, wartości hormonalnych, procedur, kryteriów klinicznych ani zaleceń. Punkty na kartkach są abstrakcyjne i nie przypominają pomiarów zdrowotnych. Zarezerwuj 60–80 minut. Po pracy otwórz [klucz](6_8_praktyka_wiek_okres_seria_klucz.md) i [samotest](6_8_praktyka_wiek_okres_seria_samotest.md).

## Kontekst teoretyczny

W badaniach nad zmianami zachodzącymi z upływem czasu należy odróżniać co najmniej trzy perspektywy: czas, który upłynął od przyjętego początku obiektu, wspólny okres kalendarzowy oraz serię wyróżnioną przez chwilę powstania. Czasami kohortą nazywa się zbiór obserwowanych jednostek z inną wspólną cechą niż czas początku; w naszym uproszczonym modelu chodzi dokładnie o wspólną datę wydania. W rzeczywistej analizie populacyjnej podobne rozróżnienie znane jest jako age-period-cohort (APC). Dokumentacja metodologiczna NCI oraz prace metodologiczne wskazują, że pomiędzy tymi trzema zmiennymi istnieje ścisły związek. Właśnie dlatego nie każdą różnicę w czasie można jednoznacznie przypisać samemu starzeniu, samemu okresowi historycznemu albo wspólnej historii jednostek.

Trzy zmienne nie są niezależnymi pokrętłami matematycznego modelu. Jeżeli umowny rok powstania albumu odejmiemy od umownego roku obserwacji, otrzymamy wiek albumu. Przyjmujemy, że wszystkie daty są indeksami pełnych obrotów wymyślonego kalendarza; nie ma niepełnych rocznic ani zaokrąglenia. Wiek nie oznacza tu fizycznego stanu papieru, lecz wyłącznie liczbę obrotów od wydania. „Okres” to konkretny wspólny moment kalendarza, a nie czas ekspozycji albumu na warunki magazynowe. „Seria” to dokładny indeks wydania, a nie etykieta jakości lub tematu drukowanych obrazów.

| Symbol | Znaczenie |
|---|---|
| A | wiek albumu liczony od wydania (upływ czasu) |
| P | okres, czyli indeks kalendarzowy obserwacji |
| C | kohorta/seria wydania, indeks początku |
| G | granica wnioskowania: czy opis danych wynika z nich jednoznacznie? |

Zatem A = P − C. Każda para wystarcza do ustalenia trzeciej zmiennej. Nie oznacza to, że każda para wystarczy do ustalenia przyczyny obserwowanej zmiany wartości. W naszym modelu umowny wynik Y jest liczbą symbolicznych punktów przydzielonych przez narratora. Może być związany z A, P albo C, może być związany z kombinacją tych perspektyw, może również zależeć od innych cech niewymienionych w tabeli. Nie mamy żadnych podstaw, by utożsamić Y ze stanem fizycznym albumu lub z jego wartością rynkową.

Powtarzanie obserwacji tego samego albumu zwykle przesuwa równocześnie jego wiek oraz okres; kohorta pozostaje stała. Porównanie różnych albumów w tym samym okresie zwykle zmienia wiek oraz serię wydania, chyba że wybrano albumy z tej samej kohorty. Zestawienie różnych serii przy tym samym wieku wymaga natomiast różnych okresów. Żaden z tych sposobów zestawienia nie dostarcza automatycznego izolowania wszystkiego poza jedną zmienną. To pułapka, którą łatwo pominąć przy lekturze tabeli.

Ścisła tożsamość w prostym modelu liniowym sprawia, że różne kombinacje współczynników mogą przewidywać dokładnie te same wartości. Matematyczne pokazanie tej własności w kilku umownych przypadkach nie wymaga znajomości statystyki. Jest to edukacyjna demonstracja niejednoznaczności, a nie metoda analizy rzeczywistych zbiorów. Nie będziemy dopasowywać parametrów statystycznych ani obliczać prawdopodobieństwa dla osób. Dobrze jest oddzielić to, co obserwowalne, od interpretacji hipotetycznej oraz od jawnego założenia.

## Infografika

![Mapa A, P, C i G: wiek, okres, seria, granica wniosku](../assets/6_8_praktyka_mapa_wiek_okres_seria.svg)

*Diagram własny. Ten sam wiek można znaleźć w różnych okresach, tę samą kohortę w kilku okresach, a relację A = P − C zachowujemy we wszystkich kartach.*

```mermaid
flowchart TD
 P["P: kalendarz"] --> A["A = P minus C"]
 C["C: wydanie"] --> A
 A --> G["G: ograniczenie interpretacji"]
 P --> G
 C --> G
```

Alternatywa tekstowa: wybierz dwie wartości spośród A, P i C. Oblicz trzecią na podstawie tożsamości. Następnie zatrzymaj się na granicy informacji: powiązanie indeksów nie ustala wyłącznej przyczyny wyniku Y. W kolejnych zadaniach zobaczysz, że można zachować identyczną tabelę Y, zmieniając jej hipotetyczne wyjaśnienie.

## Rozwiązany przykład 📘

Fikcyjna seria albumów C = 4 jest obserwowana w okresach P = 6, 8 i 10. Ich umowne wieki wynoszą odpowiednio A = 2, 4 i 6. Narrator przypisuje Y równe 4, 8 i 12 punktów. Ktoś pisze „Y wzrasta o dwa punkty na jednostkę wieku albumu, więc starzenie jest przyczyną wzrostu”. Po pierwsze, część arytmetyczna jest zgodna z zapisami: wzrost wieku o dwa współwystępuje ze wzrostem Y o cztery. Po drugie, przypisanie wyłącznej przyczyny nie jest uprawnione. Dla tej serii równie dobrze pasuje wzór Y = 2A oraz Y = 2P − 8. Obie formuły dają 4, 8, 12, ponieważ C wynosi 4 i A = P − 4.

Pierwsza formuła odwołuje się do wieku, druga do okresu obserwacji. Można je rozróżnić poprzez dodatkowe założenie o tym, że jedna z nich powinna obowiązywać również wobec innych serii. Należy odróżniać właśnie to dodatkowe założenie od zaobserwowanego zestawienia. Nie oznacza ono, że żaden wniosek nie jest możliwy: można trafnie opisać trzy wartości, ich zmianę i to, które perspektywy się zmieniły. Nie trzeba do tego wybierać mechanizmu. Dobry komentarz brzmi: „W obrębie serii 4, pomiędzy okresami 6 i 10, Y zwiększa się z 4 do 12. Jednocześnie wiek rośnie z 2 do 6. Sam opis nie rozstrzyga, która perspektywa wyjaśnia zmianę”. Wartość Y nie jest cechą stałą każdego albumu: dotyczy dokładnie określonej fikcyjnej karty obserwacji.

## Stacja 1. Które dwie perspektywy porównano?

Uzupełnij tabelę bez zmieniania danych wpisanych przez narratora:

| Karta | A | P | C | Y |
|---|---:|---:|---:|---:|
| K1 | 2 | 9 | ? | 5 |
| K2 | ? | 11 | 7 | 8 |
| K3 | 2 | ? | 9 | 6 |
| K4 | 4 | 13 | ? | 7 |
| K5 | ? | 9 | 5 | 12 |
| K6 | 4 | 11 | 7 | 10 |

Tablica jest przygotowana celowo tak, że K2 i K6 mają tę samą parę A/P/C, ale różne Y. Są osobnymi kartami dwóch albumów z tej samej serii, nie zapisem jednego przedmiotu. Wskaż pary o tym samym C, ale różnych A i P; pary o tym samym P, lecz różnych A i C; oraz pary o tym samym A, lecz różnych P i C. Następnie wybierz dwie pary i opisz, jakie różnice Y można stwierdzić, nie wyjaśniając ich przyczyn. Co zmieni się w zdaniu, jeśli pomylisz serię z tożsamością albumu? Czy rozbieżne Y w K2/K6 unieważniają tożsamość A = P − C? Uzasadnij odpowiedź. Użyj oznaczenia G dla tego, czego dane nie rozstrzygają.

## Stacja 2. Mapa okresów i kohort

Korzystamy z tabeli, w której wiersze odpowiadają A, kolumny P, a każda komórka zawiera Y. To wszystkie podane komórki; nie oznacza to, że istnieją obserwacje poza tabelą.

| A/P | 8 | 9 | 10 |
|---|---:|---:|---:|
| 1 | 3 | 4 | 5 |
| 2 | 5 | 6 | 7 |
| 3 | 7 | 8 | 9 |

Przepisz tabelę na kartkę. Obok każdej wartości Y wpisz w nawiasie C. Zakreśl komórki tej samej serii C = 7; zaznacz drugi wzór dla P = 9 i trzeci dla A = 2. Nie używaj wyłącznie koloru: symbole kreska, kółko i trójkąt mogą się nałożyć. Wypisz po trzy wartości należące do każdej zaznaczonej grupy. Porównaj zmianę Y wzdłuż wiersza, wzdłuż kolumny oraz wzdłuż śladu stałego C. Wyjaśnij, dlaczego te trzy różnice odpowiadają innym zestawieniom, a nie trzem niezależnym efektom przyczynowym. 

Kolega komentuje: „Kolumna P9 pokazuje bezpośrednio, jak dany album zmienił się z wiekiem”. Co myli? Czy ślad C7 dowodzi obserwacji tego samego egzemplarza? W tabeli nie ma identyfikatorów indywidualnych. Zaproponuj odpowiedź uwzględniającą tę granicę. 

## Stacja 3. Dwa wyjaśnienia, identyczne przewidywania

W umownym świecie wyrażamy Y za pomocą prostego przepisu A, P i C. Rozpatrz dwie fikcyjne propozycje:

- M1: Y = 10 + 3A + 2P + C.
- M2: Y = 10 + 4A + P + 2C.

Oblicz Y obiema formułami dla kart z A/P/C równymi 2/6/4, 3/7/4 i 2/9/7. Sprawdź najpierw tożsamość A = P − C. Zapisz różnicę M2 − M1 w postaci symbolicznej. Czy dopisanie czwartego zestawu z poprawną tożsamością może samo w sobie odróżnić M1 od M2? Następnie rozważ M3, w którym Y = 10 + 3A + 2P + 2C. Dla których z trzech kart jest inny wynik i dlaczego? Nie zakładaj, że M3 jest błędny jako hipoteza o świecie; zadanie wymaga jedynie porównania przewidywań. Podaj, jakiego typu informacja bądź jawne założenie byłoby potrzebne do wyboru interpretacji M1 lub M2. Nie projektuj rzeczywistych eksperymentów ani pomiarów; mów wyłącznie o fikcyjnej regule gry.

## Stacja 4. Warunek i skutki jego zmiany

W fikcyjnej grze redaktor ustala regułę, że wpływ C na Y ma współczynnik równy zero. Propozycja R1 brzmi Y = 7 + 2A + 3P. Drugi redaktor chce przyjąć regułę, że współczynnik A wynosi zero. Zauważa, że A = P − C i proponuje R2: Y = 7 + 5P − 2C. Oblicz wynik obu reguł dla A/P/C: 1/5/4, 3/7/4, 1/8/7. Wyjaśnij algebrą równość lub różnicę. Czy zapisanie jednej reguły „bez efektu serii” pokazuje, że seria w rzeczywistym świecie jest nieistotna? Czy druga reguła dowodzi, że wiek niczego nie zmienia? Przeformułuj oba stwierdzenia, by jasno odróżnić przyjęte założenie od obserwacji. 

Opisz również, za jaką cenę obie propozycje stają się jednoznaczne: jeden współczynnik ustalono a priori, wykorzystując zależność między trzema indeksami. Wymaga to uzasadnienia poza samym zapisem Y. Nie myl takiego uzasadnienia z wyborem prostszego równania. Obie formuły mają tę samą liczbę składników i podobną złożoność.

## Stacja 5. Recenzja narracji o czasie

Wystawa fikcyjnego archiwum przedstawia cztery zdania: „Stare albumy mają zawsze większe Y”, „Seria z indeksu 4 poprawiła się dzięki starzeniu”, „Okres 11 wyjaśnia wszystkie różnice”, „Dodanie wielu obserwacji rozwiązuje problem identyfikacji”. Masz tylko tabelę ze stacji 1 i schemat ze stacji 2, które opisują dwie odrębne gry. Nie wolno ich sumować ani dopasowywać wspólnej formuły. Odpowiedz na każde zdanie i wskaż konkretny ograniczający fakt. W przypadku drugiego zdania zauważ, która seria występuje w przykładzie rozwiązanym i co wolno opisać, nie przypisując przyczyny. Dla pierwszego wykorzystaj porównanie K4 i K5: oba albumy mają ten sam wiek, ale różny okres oraz serię. Dodatkowo porównaj K1 i K2, aby rozpoznać, kiedy różnica wieku współwystępuje ze zmianą okresu. Sam przykład nie przesądza uniwersalnej zależności.

Napisz nową, krótką wersję każdej deklaracji, rozdzielając opis, hipotezę i założenie. Dla czwartego podaj tożsamość, która zachowuje się po dopisaniu kolejnej poprawnej karty. Uzasadnij, dlaczego precyzyjniejsze dane mogą zwiększyć wiedzę o obserwowanych wartościach, ale nie muszą usunąć strukturalnej niejednoznaczności modelu liniowego. Zakończ zdaniem o granicach przenoszenia fikcyjnej analogii do rzeczywistej oceny zdrowotnej.

## Interaktywna powtórka i źródła

[H5P](../h5p/6_8_praktyka_mapa_wiek_okres_seria.h5p) przewiduje cztery pola odkrywane, cztery fazy, własną jednorazową animację i pytania z feedbackiem. Pełny odpowiednik tekstowy to tabela A/P/C/G oraz przykład. Nie testowano renderu w Moodle.

- NCI, [Age-Period-Cohort Analysis Tool: informacje metodologiczne](https://dceg.cancer.gov/tools/analysis/apc), EN. Wyłącznie koncepcja zależności i identyfikowalności; nie wykorzystujemy narzędzia ani jego danych.
- Osmond i Gardner, [Age, period, and cohort models. Non-overlapping cohorts don't resolve the identification problem](https://pubmed.ncbi.nlm.nih.gov/2910069/), 1989, EN, pierwotna praca metodologiczna; zakres ograniczenia matematycznego.
- California Center for Population Research, [Fosse and Winship – Models of Social Change: Principles and Methods of Age-Period-Cohort Analysis](https://www.youtube.com/watch?v=bCP1LDZE--8), EN, USA, data dzienna niepotwierdzona; metadane wskazują publikację około 2021 r.
- James R. Carey, UC Davis, [Biodemography: Lexis Diagrams](https://www.youtube.com/watch?v=_TGXBqbyLCg), 23.02.2022, EN, USA, chroniony materiał wg opisu, tylko link.
- Ted Holford, TCORS CAsToR, [Age-period-cohort modeling (conceptual)](https://www.youtube.com/watch?v=xNOLYGZzIpA), 07.09.2022, EN, USA, kontekst ogólnych pojęć, nie odtwarzano ani nie wykorzystujemy tematyki zdrowotnej nagrania w zadaniach.

Metadane sprawdzono 27.12.2026. Nie potwierdzono swobodnych licencji całości, nie kopiujemy grafiki, audio ani klatek, nie twierdzimy, że nagrania zostały obejrzane. Oryginalny model albumów jest jedynym materiałem zadaniowym, bez odtwarzania danych ze źródeł. Wszystkie linki z tego wyboru są anglojęzyczne; nie dodajemy przypadkowych niezweryfikowanych linków.

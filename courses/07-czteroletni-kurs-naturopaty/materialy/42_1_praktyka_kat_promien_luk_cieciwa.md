# 42.1. Praktyka formująca: kąt, promień, łuk i cięciwa w papierowym modelu

**Czteroletni kurs naturopaty, semestr IV, moduł 42.1:** kinezyterapia — ćwiczenia miejscowe proste, wątek rozumienia celu i dokumentacji. Niniejszy dodatek dotyczy wyłącznie czytania geometrycznego modelu na papierze. Nie przedstawia ciała, stawu, zakresu anatomicznego, testu ruchowego ani ćwiczenia do wykonania przez osobę. Podane kąty, długości i jednostki nie są wskazaniami, wartościami pomiarowymi, normami czy progami klinicznymi. Nie wykonujemy ruchów, zabiegów, diagnozy ani pomiarów żywego człowieka; nie używamy urządzeń. Wszystkie przykłady to wymyślone okręgi i łuki w projekcie planszy szkolnej. Bez punktów, bez oceny i bez zbierania danych uczestników.

## 🎯 Cztery pojęcia: K / R / Ł / C

W geometrii kąt i odległość liniowa opisują różne cechy modelu. W rozdziale OpenStax *Precalculus 2e* o kątach przedstawiono związek między kątem w radianach, promieniem i długością łuku koła. W tym ćwiczeniu nie modelujemy ruchu człowieka ani nie przeliczamy wyników badania. Używamy tej zależności wyłącznie do odczytu papierowych rysunków, aby nauczyć się precyzyjnego nazywania wielkości. Wszystkie kartki przedstawiają statyczne fragmenty okręgów o określonej miarze, nie przebieg ruchu w czasie.

**K — kąt środkowy.** Jest to kąt między dwoma promieniami wyprowadzonymi z tego samego środka okręgu. W modelu każdy kąt jest opisany w stopniach albo radianach. Pełny okrąg ma 360 stopni, czyli 2π radianów. Radian to jednostka miary kąta, nie jednostka długości. Jeśli w tabeli widzimy liczbę bez jednostki, nie wolno jej interpretować automatycznie jako stopnie ani jako radiany. Możemy zanotować, że jednostka nie jest potwierdzona. Dwa identyczne kąty mogą występować w okręgach o różnym promieniu; kąt nie opisuje samodzielnie wielkości całego rysunku.

**R — promień.** Odległość środka od punktu leżącego na okręgu. Promień nie jest średnicą, czyli odcinkiem łączącym dwa przeciwległe punkty przez środek. Ta różnica ma znaczenie arytmetyczne, ponieważ średnica to dwukrotność promienia. W fikcyjnym katalogu podajemy długości w umownych jednostkach papierowej siatki, nie w jednostkach używanych do pomiaru człowieka. Jeżeli znana jest średnica, można wyznaczyć promień z definicji, lecz nie wolno nazywać obu danych „promieniem”.

**Ł — długość łuku.** To długość fragmentu okręgu wskazanego przez odpowiedni kąt. W przypadku kąta θ w radianach oraz promienia r długość łuku wynosi rθ. Jeśli kąt α jest podany w stopniach, długość wyznacza się jako ułamek obwodu 2πr: α/360 × 2πr. Oba zapisy są równoważne dla tego samego kąta. Nie mnożymy długości promienia bezpośrednio przez liczbę stopni, jakby była liczbą radianów. Gdy nie wiemy, jaki kąt lub promień opisano, długości łuku nie można wyznaczyć jednoznacznie.

**C — cięciwa.** To odcinek prosty pomiędzy dwoma punktami okręgu, a nie odległość wzdłuż krzywej. Łuk i cięciwa mają te same końce, ale prowadzą po różnych liniach. Dla dowolnego niezerowego łuku krótszego niż pełny okrąg jego długość przekracza odległość prostą między końcami. W matematycznym modelu kąta środkowego α i promienia r długość odpowiadającej cięciwy można wyrazić jako 2r sin(α/2); w tej lekcji ograniczamy się do prostych kątów, dla których można wyznaczyć cięciwę również z geometrii trójkąta. Dla kąta 90 stopni promienie tworzą trójkąt prostokątny o równych przyprostokątnych, a długość cięciwy wynosi r√2. Dla kąta 180 stopni cięciwa jest średnicą 2r. Te zależności dotyczą wyłącznie geometrii idealnego okręgu na papierze.

Na karcie rysunku dwie wielkości o tej samej jednostce długości nie muszą oznaczać tej samej cechy. Łuk i cięciwa są dobrym przykładem: obie liczby wyrażamy w jednostkach długości, ale odnoszą się do innych linii. Z drugiej strony kąt wyrażony w stopniach lub radianach może opisywać dokładnie ten sam wycinek, chociaż jego wartości liczbowe są inne. Rzetelny opis wskazuje miarę, jednostkę, geometrię i to, który fragment rysunku jest objęty stwierdzeniem.

## 🧩 Wizualne podsumowanie

![Mapa K/R/Ł/C — kąt środkowy, promień, łuk i cięciwa](../assets/42_1_praktyka_mapa_luku.svg)

[H5P: mapa czterech pojęć](../h5p/42_1_praktyka_mapa_luku.h5p) — cztery pola odkrywane samodzielnie, przewijane fazy, krótka jednokrotna animacja i trzy pytania próbne z informacją zwrotną. Alternatywa dostępna bez obrazu oraz bez animacji: słownik i przykład poniżej. Pakiet wymaga osobnego sprawdzenia dostępności i zgodności z Moodle; nie był tam importowany ani uruchamiany.

```mermaid
flowchart TD
  A["🗂️ Papierowy okrąg"] --> K["K: kąt środkowy i jednostka"]
  A --> R["R: promień"]
  K --> L["Ł: długość wybranego łuku"]
  R --> L
  K --> C["C: odległość prosta między końcami"]
  R --> C
  L --> D["Nazwij odrębne cechy"]
  C --> D
```

Alternatywa: najpierw ustalamy kąt i jego jednostkę oraz promień. Z tych danych można obliczyć długość łuku i odrębnie długość cięciwy. Wyniki opisują różne geometryczne cechy, a nie dwa wzajemnie wymienne pomiary.

## 📝 Przykład rozwiązany — dwa papierowe znaki

Rysunek A jest okręgiem o promieniu 4 jednostki i kącie środkowym 90 stopni. Rysunek B ma promień 8 jednostek i ten sam kąt. W obydwu rysunkach wybrano mniejszy łuk między dwiema końcówkami kąta.

| Rysunek | K | R | Ł | C |
|---|---:|---:|---:|---:|
| A | 90° = π/2 | 4 | 2π | 4√2 |
| B | 90° = π/2 | 8 | 4π | 8√2 |

Kąty pozostają takie same. Długość łuku w B jest dwukrotnie większa niż w A, ponieważ większy promień wyznacza większy okrąg przy tym samym udziale obwodu. Cięciwy również mają dwukrotny stosunek, lecz na każdej karcie cięciwa jest krótsza od łuku. Możemy sprawdzić rachunek porównując na A około 6,28 i około 5,66; na B około 12,57 i 11,31. Nie musi to oznaczać, że odcinki są realnymi pomiarami lub że rysunki przedstawiają coś żywego.

Załóżmy, że A wydrukowano większą czcionką i dwukrotną skalą całej ilustracji. Jeżeli legenda nadal podaje promień 4 i kąt 90 stopni, jest to ta sama geometria opisana w jednostkach modelu, tylko w innym rozmiarze wydruku. Gdyby powstała faktycznie nowa figura z promieniem 8 w tych samych jednostkach modelowych, dostalibyśmy B. Z tego powodu należy odróżniać wygląd kopii od wartości opisujących obiekt.

## ✍️ Pięć niezależnych stacji

Do każdego zadania potrzebujesz wyłącznie danych z tabel i rachunku na kartce. Możesz zostawić π oraz √2 w postaci symbolicznej lub użyć przybliżeń i zaznaczyć ich dokładność. Nie korzystamy z pomiarów fizycznych. Po wykonaniu stacji odczytaj [klucz samokształceniowy](42_1_praktyka_kat_promien_luk_cieciwa_klucz.md), a potem [samotest](42_1_praktyka_kat_promien_luk_cieciwa_samotest.md).

### Stacja 1. Ten sam kąt, inna długość

| Karta | Kąt środkowy | Promień |
|---|---:|---:|
| A1 | 90° | 2 |
| A2 | 90° | 6 |
| A3 | 180° | 3 |
| A4 | 180° | 6 |

Dla każdej karty oblicz długość łuku i cięciwy zgodnie z podanymi definicjami. Następnie uszereguj cztery karty według kąta, osobno według długości łuku. W przypadku remisów zachowaj je w tabeli, a nie rozdzielaj według ulubionego kryterium. Wskaż parę kart o tej samej długości łuku, lecz innym kącie. Porównaj ich cięciwy.

Napisz zdanie wyjaśniające różnicę między „kąt większy” i „łuk dłuższy”. Użyj danych, w których oba kryteria nie prowadzą do jednakowej kolejności. Zaproponuj dodatkową papierową kartę, która ma kąt 90 stopni i długość łuku równą 6π. Wyznacz odpowiadający promień. Nie przypisuj tym liczbom żadnego znaczenia medycznego.

### Stacja 2. Ta sama długość łuku, inne końce

Na karcie B1 promień wynosi 8 i kąt 90 stopni. Karta B2 ma promień 4 i kąt 180 stopni. Oblicz długości łuków, a potem cięciw. Czy równość wartości Ł oznacza równość odległości prostych C? W porównaniu między kartami zachowaj dokładną postać 8√2 i 8.

Redaktor proponuje opis „obie linie mają te same końce”. Nie wiemy, czy przy tym samym układzie współrzędnych ich punkty początkowe i końcowe pokrywają się, ponieważ w danych nie podano położenia rysunków. Znamy tylko promień i kąt. Wyjaśnij różnicę między tymi informacjami. Na każdej karcie łuk i odpowiadająca mu cięciwa mają te same końce wewnątrz danego rysunku, ale między kartami nie muszą leżeć w tych samych miejscach. 

Karta B3 ma długość łuku 4π, lecz promień opisano jedynie jako „jedna z dwóch wartości: 4 lub 8”. Wykaż, że może odpowiadać obu dotychczasowym konstrukcjom o różnych kątach. Zapisz, którą dodatkową informację trzeba ustalić, aby jednoznacznie wyznaczyć kąt. Nie wybieraj wartości promienia na podstawie wyglądu rysunku bez jawnej skali.

### Stacja 3. Jednostka i średnica

| Karta | Podana wielkość okręgu | Kąt |
|---|---|---|
| C1 | promień 5 | π/2 rad |
| C2 | średnica 10 | 90° |
| C3 | promień 10 | 90° |
| C4 | średnica 10 | 90 (brak jednostki) |

Ustal promień, który rzeczywiście opisuje każda z kart. Oblicz długość łuku dla C1–C3. W C4 jednostki kąta nie odczytano. Nie stosuj umownego domysłu, że liczba 90 automatycznie musi oznaczać stopnie; w tym zadaniu wymagana jest jawna jednostka. Wskaż możliwą odpowiedź warunkową „jeżeli to stopnie, to …”, ale nie podawaj jej jako wyniku potwierdzonego.

Wyjaśnij, dlaczego identyczna liczba 10 w C2 i C3 nie oznacza identycznej długości promienia. Napisz zrozumiałe zdania dla autora rysunku opisujące dwie odmienne niejasności: rodzaj podanej odległości, kiedy nie ma podpisu, oraz jednostkę kąta, kiedy brakuje stopni lub radianów. Nie zastępuj nieznanych informacji zerem.

### Stacja 4. Dwa łuki pomiędzy tymi samymi punktami

Papierowy okrąg D ma promień 3. Dwa punkty wyznaczają mniejszy łuk o kącie 90 stopni i większy łuk odpowiadający 270 stopniom. Obie drogi na obwodzie łączą te same końce, a odpowiadająca im cięciwa jest wspólna. Oblicz długość obu łuków i sumę ich długości. Następnie oblicz cięciwę dla kąta 90 stopni.

Sporządź tabelę trzech linii: mniejszy łuk, większy łuk, wspólna cięciwa. Wskaż ich związek z końcami i nie dodawaj cięciwy do sumy obu łuków jako części obwodu. Jeśli notatka brzmi „łuk między punktami”, czego w niej brakuje, aby była jednoznaczna? Wyjaśnij, dlaczego w tym przykładzie wystarcza jawna informacja, czy chodzi o mniejszy czy większy łuk, lecz na przykład kąt 180 stopni daje dwa łuki o takiej samej długości. Wówczas ich długości nie rozstrzygają, którą stronę okręgu wybrano; określony odcinek obwodu pozostaje odrębnym obiektem.

### Stacja 5. Skala wyświetlania i korekta opisu

Plansza E1 ma promień 5 jednostek modelu i kąt 90 stopni. E2 jest kopią tej samej figury wydrukowaną w skali 2:1, z zachowaniem legendy, która nadal mówi R=5 jednostek modelu. E3 jest nowym rysunkiem w tych samych jednostkach modelowych o promieniu 10 i kącie 90 stopni. E4 to E1 przedstawiona w innej proporcji poziomej i pionowej na ekranie, przy zachowaniu tych samych opisanych wartości.

Oblicz Ł i C dla E1 oraz E3. Wskaż, które karty zachowują jeden model, a która opisuje nową figurę. Jeśli dwukrotny wydruk E2 zajmuje więcej miejsca na papierze, nie zapisuj bez wyjaśnienia, że wzrosły wartości modelowe. Jeżeli E4 narysowano tak, że figura wygląda na owalną, odróżnij cechę prezentacji od treści danych w legendzie. Nie próbujemy ustalać wartości rzeczywistej poprzez pomiar ekranu.

Następnie przepisz dwie błędne notatki: „E2 potwierdza podwojenie wszystkich wartości, w tym kąta” oraz „E4 musi być innym obiektem, bo wygląda inaczej”. Przygotuj własną poprawioną tabelę z trzema niezależnymi opisywanymi cechami: promień modelu, kąt środkowy modelu i sposób prezentacji. Na koniec określ, kiedy można i kiedy nie można porównywać długości wydrukowanych linii bez znajomości przelicznika skali. 

## 📚 Źródła i publiczne multimedia

- OpenStax, [Precalculus 2e, §5.1 Angles](https://openstax.org/books/precalculus-2e/pages/5-1-angles), wydanie drugie, EN. Kąt środkowy, radiany i długość łuku. Wzory użyto wyłącznie do geometrii papierowej.
- Khan Academy, [Długość łuku na podstawie miary kąta środkowego](https://pl.khanacademy.org/math/math2/xe2ae2386aa2e13d6%3Acircles/xe2ae2386aa2e13d6%3Aarc-length-deg/v/length-of-an-arc-that-subtends-a-central-angle), PL publiczna strona filmu, data publikacji nie podana w opisie.
- Khan Academy, [Subtended angle from arc length](https://www.khanacademy.org/math/geometry/hs-geo-circles/hs-geo-arc-length-deg/v/finding-central-angle-measure-given-arc-length), EN, film o odwrotnym pytaniu geometrycznym, data nie podana.
- Khan Academy, [Longitud de arco a partir de un ángulo subtendido: radianes](https://es.khanacademy.org/math/geometry/hs-geo-circles/hs-geo-arc-length-rad/v/arc-length-from-angle-measure), ES, film oraz publiczna transkrypcja, data nie podana.

Adresy i publiczne opisy sprawdzono 27.12.2026. Nie zweryfikowano odtwarzania i praw do ponownego rozpowszechniania konkretnych kopii. Udostępniamy wyłącznie linki, bez kopiowania obrazu, transkrypcji lub dźwięku. Autorski SVG i animacja odnoszą się do abstrakcyjnych okręgów. Nie zastępują odrębnego przeglądu merytorycznego ani nie nadają uprawnień zawodowych.

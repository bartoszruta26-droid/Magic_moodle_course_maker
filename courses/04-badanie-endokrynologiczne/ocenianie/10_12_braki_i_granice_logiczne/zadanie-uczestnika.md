# 📝 10.12. Zadanie oceniane: brak wyniku końcowego, mianownik i odporność wniosku

**Powiązanie:** [10.12. Badania naukowe nad psychologią hormonalną](../../10_12_badania_naukowe_nad_psychologia_hormonalna.md). Czas 60–80 minut. Materiały: papier, ołówek, opcjonalnie kalkulator. Pracujemy na fikcyjnych liczebnościach dwóch wymyślonych kategorii A i B, które nie oznaczają płci, choroby ani stężenia określonego hormonu. Nie prowadzimy badań na ludziach, nie pobieramy materiału biologicznego, nie wywołujemy stresu, nie zmieniamy leczenia i nie zbieramy informacji zdrowotnych. Wynik X jest wyłącznie dwukategorialnym symbolem szkoleniowym: stwierdzono go albo nie stwierdzono. Nie odpowiada ocenie psychicznej osoby.

## 🎯 Oczekiwane efekty

Po wykonaniu potrafisz rozdzielić osoby włączone do badania, osoby z dostępną obserwacją końcową i osoby bez wyniku. Obliczysz odsetek stwierdzonego wyniku X wśród osób obserwowanych oraz granice logiczne dla całej grupy, bez podstawiania fikcyjnych danych za braki. Rozpoznasz, czy wniosek o kierunku różnicy zależy od nieznanych wyników. Odróżnisz prostą granicę logiczną od przedziału ufności i przygotujesz komunikat opisujący ograniczenia zamiast diagnozy czy wniosku przyczynowego.

## 📚 Podstawa teoretyczna: kogo obejmuje wynik?

Badanie psychologii hormonalnej może dotyczyć związku określonego biomarkera z wynikiem zadanego narzędzia pomiarowego. Wyniki takich badań nie zależą wyłącznie od sposobu obliczenia wskaźnika. Znaczenie ma także to, kogo udało się obserwować do końca, które wyniki są dostępne, jaki był projekt badania oraz czy grupy można porównać. Osoby, których wyniki nie są dostępne, mogą różnić się od pozostałych. Nie można domniemywać przyczyn braku ani zakładać, że przypadki nieobserwowane są identyczne z obserwowanymi.

STROBE w odniesieniu do badań obserwacyjnych zaleca opisywanie brakujących danych oraz sposobu uwzględnienia utraty obserwacji [1]. CONSORT 2025 i jego komentarz metodologiczny podkreślają znaczenie przepływu uczestników, liczebności grup przy poszczególnych wynikach i jawnych metod postępowania z brakami w raportach z prób randomizowanych [2,3]. Materiały te dotyczą przejrzystości badań, nie stanowią automatycznej gwarancji ich poprawności. Naszym zadaniem jest analiza wymyślonej tabeli; nie projektujemy rzeczywistej interwencji klinicznej ani nie oceniamy stanu osób.

Przyjęte oznaczenia:

- N: liczba wszystkich osób włączonych do fikcyjnej grupy, dla których wynik X w chwili końcowej ma sens w ramach uproszczonego modelu;
- O: liczba osób z dostępnym wynikiem końcowym;
- B: liczba osób z brakiem wyniku końcowego, czyli N minus O;
- Z: liczba osób z dostępnym wynikiem, u których X stwierdzono;
- P: liczba osób z dostępnym wynikiem, u których X nie stwierdzono, czyli O minus Z.

Możemy obliczyć Z/O, jeśli O jest większe od zera. Jest to odsetek opisujący wyłącznie osoby, dla których wynik znamy. Nie oznacza automatycznie odsetka całej grupy. Jeśli chcemy ustalić granice możliwego odsetka całej grupy bez przypisywania nieznanych wyników, w tym modelu stosujemy dwa skrajne założenia: wszystkie braki oznaczałyby brak wystąpienia X albo wszystkie braki oznaczałyby wystąpienie X. Wtedy najmniejsza możliwa proporcja wynosi Z/N, a największa (Z+B)/N. Żadne z tych założeń nie jest potwierdzone. Są to granice logiczne wynikające z założonej budowy kart, a nie oszacowania rzeczywistego odsetka.

Tych granic nie należy nazywać przedziałem ufności. Nie opisują w sposób probabilistyczny błędu losowania, nie uwzględniają niepewności pomiaru ani nie rozstrzygają związku przyczynowego. Zależą od tego, że w syntetycznych kartach wszystkie brakujące wyniki byłyby w zasadzie określone jako jedno z dwóch rozłącznych zdarzeń. W rzeczywistym badaniu czasem wynik nie ma sensu dla części uczestników z powodu zdarzeń klinicznych lub innego kontekstu. Wtedy automatyczne przypisywanie opisanych granic byłoby błędem; trzeba ustalić właściwe pytanie badawcze i sposób definiowania populacji analizy. Nie próbujemy uzupełniać danych po wycofaniu zgody i nie kontaktujemy się z rzeczywistymi osobami.

## 🔎 Przykład rozwiązany krok po kroku

Fikcyjna grupa A liczy 40 osób: dostępne wyniki końcowe dla 30, wśród nich stwierdzono X u 18. Grupa B liczy 50 osób: dostępne wyniki końcowe dla 45, X stwierdzono u 27.

1. Oblicz brakujące wyniki: A ma 40 minus 30 = 10, czyli 25% osób włączonych; B ma 50 minus 45 = 5, czyli 10%.
2. Oblicz odsetek X wśród obserwowanych: A ma 18/30 = 60%, B ma 27/45 = 60%. W tej wybranej podgrupie oba odsetki są jednakowe.
3. Wyznacz granice logiczne dla całych grup: w A od 18/40 = 45% do 28/40 = 70%; w B od 27/50 = 54% do 32/50 = 64%.
4. Rozważ różnicę A minus B: najmniejsza możliwa różnica to 45% minus 64%, czyli -19 punktów procentowych. Największa to 70% minus 54%, czyli +16 punktów procentowych.
5. Uzasadnij: identyczne 60% wśród obserwowanych nie dowodzi identycznego odsetka X w całych grupach. Nie znamy wyników osób nieobserwowanych; w modelu możliwe są odmienne kierunki różnicy. Granice rozstępu nie wskazują, co z większym prawdopodobieństwem się wydarzyło.

```mermaid
flowchart TD
 A["Grupa włączona: N"] --> B["Dostępny wynik: O"]
 A --> C["Brak wyniku: B"]
 B --> D["Stwierdzono X: Z"]
 B --> E["Nie stwierdzono X: P"]
 D --> F["Opis obserwowanych: Z dzielone przez O"]
 E --> F
 C --> G["Sprawdź zakres możliwych wyników"]
 D --> G
 G --> H["Dolna granica Z przez N; górna Z plus B przez N"]
 F --> I["Przekaż różne mianowniki i jawne ograniczenia"]
 H --> I
```

**Opis alternatywny:** ogólną liczbę osób rozdziel na osoby z dostępnym wynikiem i osoby bez niego. Wśród obserwowanych wskaż, ilu osobom przypisano X. Oblicz odsetek wśród obserwowanych, a osobno zakres możliwych odsetków całej grupy przy dwóch hipotetycznych skrajnych założeniach. Nigdy nie przedstawiaj skrajnych wartości jako zmierzonych danych.

## ✍️ Zadanie A. Dwie kolejne grupy i odwracalny kierunek

| Grupa | N włączonych | O z wynikiem | Z z wynikiem X |
| --- | ---: | ---: | ---: |
| C | 40 | 30 | 21 |
| D | 40 | 36 | 18 |

Oblicz liczbę B i P, odsetek braku obserwacji oraz odsetek X wśród obserwowanych. Wyznacz dolną i górną granicę odsetka X w całych grupach C i D. Następnie oblicz zakres możliwej różnicy C minus D w punktach procentowych. Napisz dwa zdania o kierunku obserwowanej i kierunku potencjalnej różnicy w całej grupie. Podaj po jednym hipotetycznym zestawie brakujących wyników, w którym odsetek C jest większy, i drugim, w którym odsetek C jest mniejszy od D. Nie przedstawiaj żadnego zestawu jako faktycznego.

## ✍️ Zadanie B. Czy kierunek może okazać się jednoznaczny w modelu?

| Grupa | N | O | Z |
| --- | ---: | ---: | ---: |
| E | 40 | 38 | 26 |
| F | 40 | 35 | 12 |

Powtórz obliczenia liczb brakujących i granic dla każdej grupy. Oblicz najmniejszą i największą możliwą różnicę E minus F. Odpowiedz, czy kierunek różnicy jest odporny na wszystkie dopuszczalne kombinacje braków w tym abstrakcyjnym modelu. Następnie wyjaśnij, dlaczego nawet wykazanie takiego kierunku nie oznacza potwierdzonego związku przyczynowego, skuteczności leczenia ani klinicznej diagnozy. Wymień przynajmniej dwa inne ograniczenia rzeczywistych badań, które należałoby uwzględnić, np. projekt, selekcję, pomiar, czynniki zakłócające.

## ✍️ Zadanie C. Różne wyniki, różne mianowniki

Fikcyjna grupa G składa się z 50 kart. Wynik X dostępny jest na 42 kartach, a wynik Y na 40 kartach. Nie podano, które karty posiadają obie obserwacje. Dla X liczba wyników z daną cechą wynosi 21, dla Y 12.

1. Oblicz odsetek obserwowanych wyników X i Y zawierających daną cechę.
2. Ustal, ile osób nie ma wyniku X i ile nie ma wyniku Y.
3. Ustal najmniejszą i największą możliwą liczbę kart posiadających obie obserwacje. Wskazówka: zbiory o liczebności 42 i 40 znajdują się w zbiorze 50 kart.
4. Wyjaśnij, czy można obliczyć liczbę osób, które spełniły jednocześnie X i Y, z samych marginalnych liczebności.

## 🗣️ Zadanie D. Ocena krótkiego raportu

Fikcyjny raport zawiera zdanie: „W grupie C uzyskano 70%, a w D 50%, więc kategoria C zawsze wywołuje zmiany psychiczne. Wszystkie osoby bez wyniku pominięto, bo rezultat był zapewne ujemny”. Napisz 4–6 zdań poprawnego komentarza. Ustal, jaki zbiór opisują podane odsetki, dlaczego nie wolno zastąpić braków wynikiem ujemnym, gdzie potrzebny byłby plan i wyjaśnienie braków oraz dlaczego wniosek przyczynowy jest nieuzasadniony. Pamiętaj, że X nie oznacza choroby ani cech psychicznych realnej osoby. Nie wolno proponować zmiany leczenia ani sprowadzać osoby do kategorii biomarkera.

## 🌍 Źródła i materiały uzupełniające

1. STROBE Initiative. [Lista kontrolna badań kohortowych](https://www.strobe-statement.org/download/strobe-checklist-cohort-studies-pdf). Opis braków, utraty obserwacji i analizy wrażliwości w badaniach obserwacyjnych.
2. CONSORT Group. CONSORT 2025 statement. *BMJ*, 2025. [Publikacja](https://www.bmj.com/content/389/bmj-2024-081123). Przepływ uczestników, liczebność analiz i przejrzystość raportowania.
3. CONSORT 2025 explanation and elaboration. *BMJ*, 2025. [Komentarz metodologiczny](https://www.bmj.com/content/389/bmj-2024-081124). Wyjaśnia ryzyko wynikające z brakujących obserwacji, zwłaszcza gdy ich mechanizm może być powiązany z ocenianym wynikiem.
4. [MoodleDocs 5.2 – format GIFT](https://docs.moodle.org/502/en/GIFT_format), dokumentacja banku pytań.
5. Cochrane Training, międzynarodowa organizacja, język angielski, 5 sierpnia 2020 r., [Missing outcome data and when they lead to bias](https://www.youtube.com/watch?v=L2PKpFtur3U). W opisie wskazano zagadnienie braku danych wynikowych i ryzyka błędu; porównaj zadane scenariusze z tym tematem, bez traktowania materiału jako wskazówki terapeutycznej.
6. Polska Akademia Nauk, Polska, 19 września 2024 r., język polski, [Badania kliniczne – Rzetelność i etyka w nauce](https://www.youtube.com/watch?v=pmQL9fKnP_s). W opisie podano udział ekspertów i temat przerwania badań; analizuj kontekst jakości i etyki, nie wyszukuj prawdziwych danych uczestników.

Źródła i publiczne metadane odnośników sprawdzono 25 grudnia 2026 r.; nie analizowano pełnej ścieżki nagrań. Porównywalnych, zweryfikowanych w tym przebiegu materiałów czeskich, słowackich, rosyjskojęzycznych ani chińskojęzycznych nie dodano. Odpowiedzi oddaj jako odrębny plik tekstowy. Klucz oraz rubryka pozostają u prowadzącego, quiz jest osobną kontrolą wiedzy, a model nie stanowi rzeczywistego badania klinicznego.

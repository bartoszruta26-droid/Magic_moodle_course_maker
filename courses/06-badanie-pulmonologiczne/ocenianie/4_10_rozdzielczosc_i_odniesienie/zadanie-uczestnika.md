# 📝 4.10. Zadanie oceniane: kontrola zgodności wyniku z granicą odniesienia i dokładnością prezentacji

**Powiązanie:** [4.10. Kontrola jakości i interpretacja badań](../../4_10_kontrola_jakosci_i_interpretacja_badan.md). Czas 60–75 minut. Materiały: papier, niniejsze fikcyjne karty, opcjonalnie kalkulator. Pracujemy na wymyślonych liczbach w jednostkach modelowych JM, które nie oznaczają rzeczywistych objętości płuc ani wartości progowych. Nie wykonujemy żadnych manewrów oddechowych, prób wysiłkowych, prowokacji, podawania leków ani badań klinicznych. Zadanie dotyczy porównania zapisów, spójności dokumentu i komunikowania niepewności.

## 🎯 Efekty uczenia się

Po zakończeniu potrafisz rozróżnić wartość źródłową i wartość wyświetlaną, przeprowadzić porównanie liczb z zachowaniem rozdzielczości danych, zweryfikować granicę odniesienia, odróżnić zmianę wartości zmierzonej od zmiany klasyfikacji po zmianie odniesienia, rozpoznać brak istotnych metadanych i przygotować krótki komunikat do odpowiedniego członka zespołu. Ćwiczenie nie sprawdza samodzielnego rozpoznawania zaburzeń wentylacji ani wyboru terapii.

## 📚 Podstawa teoretyczna: trzy różne rodzaje informacji

Wynik badania czynnościowego, granica odniesienia i komentarz klasyfikacyjny nie są tym samym. Wynik może pochodzić z pomiaru, który miał określoną jakość i jednostkę. Granica jest obliczana zgodnie z odpowiednią populacją referencyjną i metodą. Komentarz stanowi interpretację tych informacji na określonym etapie. Standard ERS/ATS dotyczący interpretacji badań czynnościowych z 2022 r. [1] podkreśla potrzebę uwzględnienia niepewności i kontekstu klinicznego szczególnie w sąsiedztwie granic odniesienia. Standard spirometrii z 2019 r. [2] omawia techniczne wymagania pomiaru i ocenę jakości sesji. Zachowanie prawidłowej liczby na ekranie nie jest jeszcze dowodem, że wszystkie te warunki zostały spełnione.

W tym zadaniu potraktujemy dolną granicę modelową jako liczbę porównawczą G, a zapis wartości M jako liczbę źródłową. Ustalamy czysto dydaktyczną konwencję: jeżeli M jest ściśle mniejsze od G, zapisujemy „poniżej granicy modelowej”; jeżeli M jest dokładnie równe G, „na granicy modelowej”; jeżeli M jest większe od G, „powyżej granicy modelowej”. Te trzy opisy nie są rozpoznaniem choroby ani sposobem kodowania wyników konkretnej pracowni. Nie używamy uniwersalnego progu klinicznego i nie przenosimy reguły modelowej na rzeczywiste wartości.

Wyświetlenie liczby może wymagać zaokrąglenia do dwóch miejsc dziesiętnych. Otrzymana wartość jest krótszą prezentacją liczby źródłowej. Nie jest jednak nowym niezależnym pomiarem. Jeżeli dwie liczby po zaokrągleniu są równe, ich wartości źródłowe mogą być różne. Z tego powodu komentarz obliczony na podstawie danych o większej rozdzielczości może nie dać się odtworzyć z samej skróconej tabeli. Nie trzeba automatycznie uznawać takiego komentarza za błąd; należy sprawdzić, jakie dane i regułę rzeczywiście wykorzystano.

Również w sytuacji, gdy źródłowa liczba jest znana z wieloma miejscami dziesiętnymi, nie oznacza to automatycznie, że pomiar ma tak małą niepewność, jak sugerowałby zapis. Rozdzielczość prezentacji, rzeczywista niepewność pomiarowa i zmienność biologiczna są odrębnymi zagadnieniami. W fikcyjnym modelu rachunek porównania jest ustalony dokładnie, lecz nie wolno utożsamiać go z dokładnością pomiaru klinicznego.

## 🔎 Przykład rozwiązany krok po kroku

Fikcyjna karta W1 zawiera M = 2,341 JM, G = 2,344 JM. Karta W2 zawiera M = 2,344 JM, G = 2,341 JM. W obu kartach raport wyświetla M i G z dokładnością do dwóch miejsc po przecinku, czyli 2,34 JM i 2,34 JM.

1. Porównaj liczby źródłowe. W W1 M jest mniejsze od G, w W2 M jest większe od G.
2. Oblicz różnicę M minus G. W W1 uzyskasz -0,003 JM, w W2 +0,003 JM. Są to arytmetyczne różnice modelowe, nie progi istotności klinicznej.
3. Porównaj prezentację obu kart. Każda wyświetla identyczne dwie liczby. Z samej prezentacji nie można odtworzyć kierunku nierówności. Nie wolno też uznać, że różnica źródłowa wynosi zero.
4. Jeżeli w raporcie pozostawiono etykietę „poniżej granicy modelowej” dla W1, jej zgodność można potwierdzić na podstawie danych źródłowych. Brak takich danych w czytanej kopii oznaczałby konieczność wyjaśnienia, a nie automatyczną zmianę etykiety.
5. Przygotuj zdanie: „Obie karty wyświetlają tę samą parę liczb 2,34 JM, ale w źródłowych danych różnice mają przeciwne znaki; prezentacja nie zachowuje tej informacji”. Zwróć uwagę, że nie przekazaliśmy żadnego wniosku o przyczynie medycznej.

Dla zilustrowania zaokrąglenia możemy określić zakres wartości, które po typowym zaokrągleniu do dwóch miejsc dadzą 2,34: od 2,335 włącznie do wartości tuż poniżej 2,345 (w tym modelu stosujemy zaokrąglenie do najbliższej liczby, w połowie w górę, dla nieujemnych liczb). Ten przedział opisuje wyłącznie możliwe liczby źródłowe przy określonej regule prezentacji; nie jest przedziałem ufności, granicą błędu pomiaru ani rzeczywistą zmiennością pacjenta.

```mermaid
flowchart TD
 A["Odczytaj wartość, jednostkę, odniesienie i etykietę"] --> B{"Znana jakość i pochodzenie danych?"}
 B -->|"Nie"| C["Zgłoś brak; ogranicz wniosek"]
 B -->|"Tak"| D{"Dostępna zgodna rozdzielczość źródłowa?"}
 D -->|"Nie"| E["Zachowaj etykietę jako raportowaną; poproś o wyjaśnienie"]
 D -->|"Tak"| F["Porównaj liczby według znanej reguły"]
 F --> G["Sprawdź wersję odniesienia i kontekst"]
 C --> H["Przekaż fakty i ograniczenia"]
 E --> H
 G --> H
```

**Opis alternatywny:** sprawdź pochodzenie i jakość danych, a następnie czy możesz odtworzyć porównanie na podstawie zgodnych danych źródłowych. Jeżeli danych brakuje, nie uzupełniaj ich domysłem. Oceń wersję odniesienia, zachowaj ustalenia i przekaż ograniczenia.

## ✍️ Zadanie A. Papierowe karty z dwoma miejscami po przecinku

| Karta | M źródłowe (JM) | G źródłowe (JM) | Etykieta pracowni w modelu |
| --- | ---: | ---: | --- |
| A | 1,231 | 1,234 | poniżej |
| B | 1,234 | 1,231 | powyżej |
| C | 1,232 | 1,232 | na granicy |
| D | 1,233 | 1,231 | poniżej |
| E | niedostępne | niedostępne | poniżej; wyświetlono 1,23 i 1,23 |

Dla A–D oblicz M minus G, zaokrąglij obie liczby do dwóch miejsc po przecinku, podaj klasyfikację modelową z danych źródłowych i określ, czy zgadza się z etykietą. Dla E zapisz, dlaczego samo wyświetlenie jednakowych wartości nie rozstrzyga o poprawności etykiety. Nie ujawniaj danych prawdziwych osób ani wyników własnego badania. Wszystkie odpowiedzi mają dotyczyć wyłącznie zadanych kart.

## ✍️ Zadanie B. Zmienione odniesienie a zmiana wyniku

Trzy fikcyjne dokumenty dotyczą tej samej papierowej karty modelowej:

| Wersja | M (JM) | G (JM) | Zestaw odniesienia | Status |
| --- | ---: | ---: | --- | --- |
| R1 | 1,340 | 1,350 | A | archiwalna |
| R2 | 1,340 | 1,330 | B | aktualizacja przeliczenia tej samej liczby M |
| R3 | 1,320 | 1,330 | B | nowa obserwacja |

Oblicz klasyfikację modelową kolejnych dokumentów. Wyjaśnij, czy zmieniła się liczba M pomiędzy R1 i R2, oraz co wyjaśnia zmianę jej położenia wobec G. Następnie opisz zmianę pomiędzy R2 i R3. Czy z tego modelu wynika, że zmiana M ma znaczenie kliniczne? Wymień dwa rodzaje dodatkowych informacji potrzebnych do rozmowy o przyczynach zmiany rzeczywistego wyniku (bez wchodzenia w rozpoznawanie lub leczenie chorób).

## ✍️ Zadanie C. Audyt przekazywanych kopii

W wymyślonym rejestrze znajdują się cztery skrócone raporty:

- P: raport spirometrii zawiera zaokrąglone wartości, obie na ekranie identyczne, opis „poniżej LLN”; brak dokładności źródłowej i wersji odniesienia.
- Q: raport zawiera opis „w zakresie odniesienia”, ale autor wyraźnie zaznaczył, że jakość sesji nie została potwierdzona.
- R: dwie kopie wyniku mają identyczne liczby pomiarowe; w późniejszej zmienił się zestaw równań referencyjnych, nie wiadomo czy przeliczono stary pomiar czy wykonano nowy.
- S: raport opatrzono etykietą „wyniki nierozstrzygające”; jednego parametru nie zmierzono, w aplikacji pojawiło się pole z wartością zero.

Dla każdej kopii zapisz trzy zdania: co rzeczywiście stwierdzono, które informacje powinny zostać wyjaśnione przez właściwą pracownię i jakiego wniosku nie wyciągasz. Zaproponuj właściwe osobne pola dla formularza: nazwa parametru, jednostka, wartość źródłowa opcjonalna, wartość wyświetlona, wersja odniesienia, status jakości, etykieta raportowana, informacja o brakach. Nie zmieniaj treści źródła i nie wykonuj badań w celu uzupełnienia kart.

## 🗣️ Zadanie D. Bezpieczeństwo i komunikacja

Fikcyjny rozmówca mówi: „Obie liczby są identyczne na ekranie, więc z pewnością wynik nie jest poniżej granicy. Popraw etykietę i poproś osobę o wykonanie kolejnych prób, by ją potwierdzić”. Napisz 4–6 zdań wyjaśniających ograniczenia prezentacji, potrzebę ustalenia pochodzenia danych, zachowanie historii korekty i granice kompetencji. W przypadku rzeczywistej sytuacji bezpośredniego zagrożenia życia należy niezwłocznie wezwać pomoc pod 112 albo 999 w Polsce [3], a nie opóźniać jej przez kolejne próby lub korektę raportu.

## 📚 Źródła i materiały uzupełniające

1. Stanojevic S i wsp. ERS/ATS technical standard on interpretive strategies for routine lung function tests. *European Respiratory Journal*, 2022. [Publikacja](https://publications.ersnet.org/content/erj/60/1/2101499/). Kontekst biologicznej zmienności i niepewności w sąsiedztwie granic.
2. Graham BL i wsp. Standardization of Spirometry 2019 Update. [Publikacja ATS/ERS](https://pmc.ncbi.nlm.nih.gov/articles/PMC6794117/). Rozdzielenie jakości sesji od interpretacji wartości.
3. [Gov.pl – inne numery alarmowe](https://www.gov.pl/web/numer-alarmowy-112/inne-numery-alarmowe). Krajowe numery pomocy.
4. [MoodleDocs 5.2 – GIFT format](https://docs.moodle.org/502/en/GIFT_format). Dokumentacja budowy banku.
5. Polskie Towarzystwo Chorób Płuc, Polska, 15 marca 2022 r., język polski, [Spirometria – historia pacjentki](https://www.youtube.com/watch?v=lTP5D55mIlc). Materiał popularyzatorski; przeczytaj opis i rozdziel znaczenie współpracy i jakości badania od interpretacji wyniku. Nie wyciągaj wniosków z historii pacjentki dla fikcyjnych kart ani nie wykonuj czynności prezentowanych w nagraniu.
6. nddmed, międzynarodowy producent sprzętu, 1 grudnia 2025 r., angielski, [Webinar z dr Karlem Sylvestrem o spirometrii i wartościach należnych, kongres ERS 2025](https://www.youtube.com/watch?v=kOmMw9ziqq4). Materiał firmowy może mieć cel promocyjny: analizuj opis i odwołania do pierwotnych standardów, nie przyjmuj go jako niezależnych wytycznych.

Źródła i publiczne metadane odnośników sprawdzono 25 grudnia 2026 r. Pełnej zawartości wideo nie weryfikowano. Porównywalnych, zweryfikowanych w tym przebiegu materiałów czeskich, słowackich, rosyjskojęzycznych ani chińskojęzycznych nie dodano. Oddaj odpowiedzi w pliku tekstowym; nie dołączaj dokumentacji prawdziwych osób. Bank GIFT stanowi osobną kontrolę teorii i zastosowania, a klucz zadania opisowego pozostaje u prowadzącego.

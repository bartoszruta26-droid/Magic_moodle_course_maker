# 13.1 – Praktyka formująca: stan, odpowiedź, opóźnienie i zachowanie w czasie

🎯 **Cel:** rozróżnić w papierowym modelu stan, kierunek zapisanej odpowiedzi i kolejne skutki tej odpowiedzi; wyjaśnić, dlaczego odpowiedź zorientowana na zmniejszenie odchylenia nie gwarantuje monotonicznego zbliżania się do stanu odniesienia; wskazać granicę wnioskowania z kilku obserwowanych tur. Powiązanie z pojęciem mechanizmu i obserwacji w 13.1 czteroletniego kursu naturopatii. To odrębne ćwiczenie formujące, bez ocen i bez zmiany lekcji albo oceniania.

⚠️ Wyłącznie fikcyjne papierowe karty arytmetyczne i żetony. Nie przypisujemy wartości żadnym parametrom organizmu, chorobom, rzeczywistym osobom, urządzeniom, zabiegom lub substancjom. Nie wykonujemy badań, nie ustalamy progów klinicznych, nie projektujemy terapii ani sposobów sterowania aparaturą. Nie wykorzystujemy tej gry jako modelu pozwalającego na rozpoznanie lub leczenie rzeczywistej choroby. Wszystkie reguły i wartości są umowne, a ich obliczenia nie dowodzą jakiejkolwiek skuteczności naturopatii lub innej metody medycznej.

## 1. Orientacja teoretyczna

W podręcznikach fizjologii pojęcie sprzężenia zwrotnego odnosi się do mechanizmów, w których następstwa procesu wpływają na jego dalszy przebieg. W rozdziale OpenStax *Anatomy and Physiology* dotyczącym homeostazy rozróżniono sprzężenie ujemne, przeciwdziałające określonej zmianie, i dodatnie, wzmacniające tę zmianę. Określenia te opisują kierunek relacji, a nie ocenę moralną albo ogólną ocenę skuteczności. W naszym schemacie przechodzimy wyłącznie do arytmetyki papierowych kart. Nie kopiujemy żadnego konkretnego mechanizmu organizmu, nie opisujemy rzeczywistych wartości fizjologicznych ani sposobów ich zmiany.

Na planszy umowna liczba x oznacza stan zapisany na karcie w danej turze gry. Karta odniesienia R ma wartość umowną 0. Odchylenie od R wynosi więc x, a jego wielkość |x|, czyli wartość bezwzględna. Liczba u oznacza z góry podaną odpowiedź papierowej reguły, z którą wiąże się późniejsza karta. Liczba d oznacza jeszcze jedną, oddzielną zmianę opisaną w zadaniu. Reguła przejścia ma postać x_następne = x_bieżące + u + d. Wszystkie oznaczenia są liczbami w sztucznej grze; zero nie jest normą biologiczną ani kryterium klinicznym.

Można wybrać taką abstrakcyjną regułę, by dla dodatniego x odpowiedź miała ujemny znak, a dla ujemnego dodatni. Taki kierunek jest skierowany ku R, ale to tylko jedna informacja. Wartość u może być mniejsza od odległości do R, równa jej albo większa. Przy nadmiernej zmianie nowy stan może znajdować się po przeciwnej stronie R. Wówczas należy oddzielić przejście przez R od trwałego pozostawania na R. Sama zmiana znaku x nie dowodzi, czy bezwzględne odchylenie się zmniejszyło. 

W innym modelu odpowiedź może zależeć od starego wpisu, a nie od aktualnego. Wtedy trzeba zachować jawne odniesienie do tury, z której pochodzi użyta liczba. Jeżeli u odpowiada dawnemu x, może już nie mieć odpowiedniego znaku względem aktualnej wartości. Wynika to wyłącznie z konstrukcji arytmetycznych reguł podanych w zadaniu. W rzeczywistej biologii stosowanie jednego tak uproszczonego wzoru nie odtwarza złożonych zjawisk, a w szczególności nie pozwala interpretować przebiegu choroby.

| Warstwa | Pytanie |
|---|---|
| Stan x | Co zapisano w danej turze? |
| Odniesienie R | Do jakiej umownej karty porównujemy stan? |
| Odpowiedź u | Jaką zmianę podano przez regułę? |
| Zewnętrzny wpis d | Co jeszcze dodano w tej samej turze? |
| Skutek | Jaki stan wynika z reguły i obu składników? |
| Zakres opisu | Czy widać jedną odpowiedź, czy kilka kolejnych tur? |

![Cztery odrębne pola modelu papierowego: stan, korekta, opóźnienie i skutek](13_1_praktyka_stan_odpowiedz_opoznienie.svg)

Alt: pierwsze pole pokazuje liczbę odchyloną od umownego zera; drugie strzałkę odpowiedzi przeciwną do znaku; trzecie dwie różne tury z odrębnymi wartościami; czwarte kilka kolejnych stanów po obu stronach zera. Wzór nie stanowi rzeczywistego mechanizmu organizmu.

```mermaid
flowchart TD
 A[Stan zapisany x] --> B[Porównaj z umownym R]
 B --> C[Reguła odpowiedzi u]
 D[Odrębny wpis d] --> E[Następna karta]
 C --> E
 A --> E
 E --> F[Sprawdź znak i wartość bezwzględną]
 F --> G[Zapisz kolejną turę albo ograniczony wniosek]
```

🧩 [H5P: stan, odpowiedź, opóźnienie](../h5p/13_1_praktyka_stan_odpowiedz_opoznienie.h5p): oryginalna mapa, cztery fazy odkrywania, autorski GIF bez dźwięku oraz trzy pytania z feedbackiem. Pełny odpowiednik tekstowy dostępny jest w ćwiczeniach i kluczu. Pakiet sprawdzono statycznie, nie zaimportowano ani nie uruchamiano w Moodle.

## 2. Rozwiązany przykład

W fikcyjnej grze zaczynamy od karty x=4. Dodatkowy wpis d jest w każdym kroku zerem. Porównamy dwie jawnie ustalone reguły:

- P: u = -x/2;
- Q: u = -2x.

| Tura | x według P | u według P | x według Q | u według Q |
|---:|---:|---:|---:|---:|
| 0 | 4 | -2 | 4 | -8 |
| 1 | 2 | -1 | -4 | 8 |
| 2 | 1 | -0,5 | 4 | -8 |
| 3 | 0,5 | — | -4 | — |

W obu regułach znak odpowiedzi jest przeciwny do znaku aktualnego stanu, jeśli stan jest niezerowy. W P kolejne karty pozostają po tej samej stronie R, a |x| maleje. W Q znak stanu zmienia się w każdym kroku, ale |x| pozostaje równe 4. To dwa odmienne przebiegi wynikające z podanych reguł. Nie możemy powiedzieć, że w Q odpowiedź była ukierunkowana na wzmacnianie pierwotnego odchylenia tylko dlatego, że stan przekroczył zero. Znak odpowiedzi i skutek kolejnego kroku są odrębnymi elementami modelu.

Rzetelny raport: „W P dla kolejnych rozważanych tur wartość bezwzględna maleje, w Q występuje naprzemienność wartości o stałej wielkości. Obie reguły mają odpowiedź o przeciwnym znaku do stanu”. Nie używamy zakończenia pojedynczego papierowego kroku do interpretacji biologicznej, nie przypisujemy wynikom żadnego znaczenia klinicznego.

## 3. 📝 Sześć stacji papierowych

W każdej stacji wykonaj obliczenia na symbolicznych kartach. Nie stosuj reguł do urządzeń, sygnałów, ludzi ani substancji. Własny zapis powinien wskazywać kolejność tur oraz ewentualne założenia.

### A. Znak odpowiedzi i wielkość skutku

Trzy gry rozpoczynają się od x=6, d=0. W pierwszej przyjęto u=-x/3, w drugiej u=-x, w trzeciej u=-3x/2. Oblicz stany po pierwszej i drugiej turze oraz wartości bezwzględne odchylenia. Wskaż, w których modelach zmienił się znak x, w którym pojawiło się zero, a w którym pozostał znak dodatni. Czy wszystkie trzy reguły mają odpowiedź skierowaną przeciwnie do aktualnego odchylenia? Wyjaśnij różne skutki, nie nadając im znaczeń medycznych.

### B. Różne składniki, identyczny skutek

Fikcyjna karta początkowa x=5. W ciągu B1 zapisano u=-3 i d=2; w B2 u=-1 i d=0; w B3 u=1 i d=-2. Oblicz następny stan we wszystkich trzech modelach. Sporządź tabelę znaków u i d. W których przypadkach znak odpowiedzi jest przeciwny do dodatniego x? Czy obserwacja tylko następnego stanu pozwala odtworzyć podane składniki? Zaproponuj czwarty przykład z identycznym skutkiem, lecz innym rozkładem u i d.

### C. Odpowiedź na stary wpis

W grze C0 odpowiedź w każdej turze wynosi u=-x_bieżące. W C1 odpowiedź odnosi się do wpisu sprzed jednej tury i wynosi u=-x_poprzednie. Z góry podano x z tury -1 jako 0 oraz stan początkowy x z tury 0 jako 3. Dodatkowe d=0. Uzupełnij stany dla tur 1, 2, 3 i 4. W tabeli osobno zaznacz wartość, której użyto do obliczenia u. Wyjaśnij, dlaczego w C1 odpowiedź z tury 2 może być ujemna, nawet jeśli aktualny stan wynosi zero. 

### D. Równość końców, odmienna historia

Dwie papierowe gry miały identyczny stan początkowy 4 i końcowy 0. W D1 kolejno zapisano 4,2,1,0; w D2 zapisano 4,-6,3,0. Oblicz trzy różnice sąsiednich stanów dla obu. Porównaj maksymalną wartość bezwzględną stanu w przedstawionym fragmencie oraz liczbę przejść z wartości dodatniej na ujemną lub odwrotnie, nie zaliczając zera jako znaku. Czy znając tylko stan końcowy, można odtworzyć przebieg? Czy z listy różnic bez dodatkowej informacji można rozdzielić u i d?

### E. Aktualny i opóźniony skutek w dwóch kartach

Karta E1 podaje x=2, u=-2 i d=3, a następnie x=3. E2 podaje x=3, lecz odpowiedź przypisana jest do wcześniej zapisanej wartości 2 i wynosi -2; d=0. Oblicz następny stan E2. Projektant chce napisać, że „w obu turach odpowiedź dokładnie znosi aktualny stan”. Wskaż, do której wartości odnosi się u w każdym kroku, i oblicz, czy rzeczywiście daje zero po zsumowaniu wszystkich składników. Zaproponuj poprawione zdanie odróżniające odpowiedź od całkowitego skutku.

### F. Niepełna historia i zakres wniosku

Tabela F zawiera tury 0→4, 1→2, 2→brak, 3→0. Projektant chce opisać ten przebieg jako „monotoniczne zbliżanie się do R”. Przygotuj dwa pełne uzupełnienia: jedno zgodne z tym zdaniem, drugie niezgodne, ale zachowujące widoczne karty. Napisz dla obu trzy różnice kolejnych stanów. Czy sama obecność zera w turze 3 rozstrzyga wartość w turze 4? Zaproponuj neutralny raport, który odróżnia obserwację punktową od wniosku o pełnej historii, nie dopisując rzeczywistego mechanizmu do modelu.

## Źródła i materiały uzupełniające

- [OpenStax Anatomy and Physiology 2e, 1.5 Homeostasis](https://openstax.org/books/anatomy-and-physiology-2e/pages/1-5-homeostasis), EN, podręcznik akademicki; wykorzystano wyłącznie ogólne rozróżnienie kierunków sprzężeń, bez odtwarzania przykładów fizjologicznych.
- [OpenStax Biology 2e, 33.3 Homeostasis](https://openstax.org/books/biology-2e/pages/33-3-homeostasis), EN, uzupełniający kontekst koncepcji; przykłady papierowe są niezależne.
- [Regulación de la Homeostasia. Feedback Positivo](https://www.youtube.com/watch?v=JIPSxMzfyZY), Rafael Sirera Pérez, Universitat Politècnica de València, Hiszpania, ES, 20.03.2018. Przegląd pojęcia sprzężenia.
- [Homeostasis: The Negative Feedback Response](https://www.youtube.com/watch?v=dMfu0hzc4DY), Launchpad Learning, EN, Wielka Brytania, 05.06.2019. Materiał pomocniczy dotyczący nazewnictwa kierunków sprzężeń.
- [Homeóstasis: Retroalimentación Positiva y Negativa](https://www.youtube.com/watch?v=TMdYK_1rVqo), ES według opisu, rok około 2020, dokładny autor i region niepotwierdzone; uzupełniający komentarz terminologiczny, nie dowód kliniczny.

Publiczne opisy sprawdzono 27.12.2026; nagrań nie odtwarzano, prawa kopiowania nieustalone. Nie pobrano ani nie odtworzono treści filmów, muzyki, transkryptów czy obrazów. Korzystamy z własnych schematów. Materiały nie uprawniają do stosowania reguł papierowych w biologii lub praktyce terapeutycznej.

# 11.3 – Praktyka formująca: orientacja, wybór i powrót w papierowej makiecie informacji

🎯 **Cel:** odróżniać widoczność wskazanej opcji od rzeczywistej możliwości jej samodzielnego wybrania, odróżniać kolejność wizualną od kolejności dostępu sekwencyjnego oraz sprawdzać, czy można wycofać wybór bez utraty kontroli nad kolejnym krokiem. Powiązanie z tematem dostępności w 11.3. To nowy, odrębny materiał formujący, bez punktów i bez zmiany rozdziału lub istniejącego oceniania.

⚠️ Wszystkie makiety, kartoteki, komunikaty i zdarzenia są wymyślone. Zadania wykonuje się wyłącznie na papierowych symbolach i tabelach. Nie symulujemy niepełnosprawności ani przebiegu choroby; nie testujemy ludzi, rzeczywistych urządzeń, programów lub technologii wspomagających. Nie podejmujemy decyzji dotyczących zdrowia, diagnoz, leczenia, badania, rehabilitacji czy kwalifikacji klinicznej. Wnioski dotyczą wyłącznie dostępności fikcyjnej informacji i nie stanowią certyfikacji dostępności rzeczywistego rozwiązania.

## 1. Orientacja teoretyczna

Informacja zapisana w katalogu może być poprawna i kompletna, a mimo to struktura dotarcia do niej może utrudniać samodzielne korzystanie z materiału. Wyobraźmy sobie kartkę, na której widnieją cztery przyciski-symboliczne: opis, wybór, cofnięcie i zapis. Jeżeli autor makiety umieści wszystkie cztery symbole na jednym ekranie, nie oznacza to jeszcze, że w zdefiniowanej kolejności dostępu każdy symbol jest osiągalny i że można wykorzystać jego funkcję we właściwym momencie.

Wytyczne dostępności treści internetowych WCAG 2.2 W3C stanowią źródło rozróżnienia kolejności dostępu, możliwości operowania interfejsem i unikania niezamierzonego zatrzymania w jego części. W tym ćwiczeniu nie sprawdzamy zgodności rzeczywistej witryny z WCAG. Stosujemy jedynie idee logicznej sekwencji, rozpoznawalnego położenia i możliwości powrotu do poprzedniego kontekstu do papierowych makiet. W szczególności nie wystarczy zapewnić tylko sekwencyjnego przejścia przez wszystkie pola, jeśli ich znaczenie zależy od kontekstu, który nie jest przedstawiony.

Kolejność graficzna określa to, w jakim układzie zostały pokazane symbole. Kolejność sekwencyjna mówi, jak rozumiemy ich następstwo w makiecie przejścia z jednego pola do drugiego. W niektórych układach obie kolejności mogą być inne, ale nadal spójne. Nie oceniamy więc wyłącznie, czy obie odpowiadają sobie położeniem. Pytamy, czy kontekst pola jest jasny, czy można rozpoznać aktualną czynność, czy wybór nie następuje przypadkiem oraz czy opcje umożliwiają samodzielne wycofanie decyzji w granicach modelu.

Przykładowo „B – opis” oraz „B – potwierdź” to dwie różne funkcje związane z tym samym obiektem B. Sam symbol B nie rozstrzyga, czy ktoś poznaje informację o obiekcie, czy też go wybiera. Przy dobrej organizacji papierowej można oddzielić te funkcje, nadać im jednoznaczne podpisy, a także zachować roboczą decyzję odrębnie od decyzji zapisanej. Pokazanie pola „anuluj” nie oznacza, że w każdej fazie da się do niego dotrzeć. Sprawdzamy to za pomocą jawnych, fikcyjnych reguł przejścia, na papierze.

| Warstwa | Pytanie | Nie utożsamiaj z |
|---|---|---|
| Widoczność | Czy opcję przedstawiono? | samodzielną osiągalnością |
| Orientacja | Czy wiadomo, którego obiektu i funkcji dotyczy pole? | samą obecnością litery |
| Wybór | Czy można wskazać wartość roboczą? | automatycznym zapisaniem wyniku |
| Wycofanie | Czy możliwe jest anulowanie albo poprawienie wyboru? | samą nazwą „wróć” |
| Potwierdzenie | Czy zapisano dokładnie wybraną opcję? | przejściem przez pole |

![Cztery pola papierowej makiety informacji](11_3_praktyka_orientacja_wybor_powrot.svg)

Alternatywa: najpierw karta opisowa, następnie czytelne pole wyboru, następnie oddzielne pole korekty, a na końcu odrębne potwierdzenie. Strzałka powrotu nie jest dowodem, dopóki model nie określi miejsca i efektu powrotu.

```mermaid
flowchart TD
 A[Opis obiektu] --> B[Wybór roboczy]
 B --> C[Podsumowanie wyboru]
 C --> D{Decyzja}
 D -->|Potwierdź| E[Zapis]
 D -->|Popraw| B
 D -->|Anuluj| A
```

🧩 [H5P: mapa orientacji, wyboru i powrotu](../h5p/11_3_praktyka_orientacja_wybor_powrot.h5p) przedstawia cztery odkrywane pola, cztery fazy, autorską animację bez dźwięku i trzy pytania z feedbackiem. Pełny odpowiednik tekstowy znajduje się w ćwiczeniach. Pakiet sprawdzony statycznie, nie zaimportowano go ani nie uruchamiano w Moodle.

## 2. Rozwiązany przykład

Makieta papierowa dotyczy galerii rysunków, nie urządzenia. Wybieramy spośród kart Biblioteka (B) i Czytelnia (C). Są to fikcyjne nazwy działów. Karta stanu wskazuje aktualne pole. Przejście „dalej” jest zwykłą strzałką na papierze. Karta zapisu końcowego jest odrębna od roboczego wyboru.

Model P ma następującą sekwencję: opis B → wybierz B → opis C → wybierz C → podsumowanie → zapisz. Opcja „popraw” jest narysowana obok podsumowania, lecz jej nie uwzględniono w regule dostępu. Model Q podaje obie opcje wprost w podsumowaniu i dopuszcza powrót do wyboru. Na karcie zapisu Q pojawia się tylko wcześniej wybrana wartość, jeżeli na podsumowaniu zaznaczono „zapisz”. 

Analizujemy model P. Obydwa działy są opisane i przedstawiono pola wyboru. W granicach podanej sekwencji można przejść do podsumowania. Jednak papierowa reguła nie dopuszcza przejścia do poprawy. Nie wolno uznać samego narysowania pola za dowód dostępności. Nie wiemy również, czy przedstawiona strzałka opisu „dalej” oznacza wybór, czy tylko przejście. W założeniach przykładów wybór i przejście są różnymi działaniami. Z tego powodu użyjemy dwóch znaczników: aktualne położenie zaznacza pełna ramka, a roboczy wybór kropka w wyraźnie podpisanej rubryce. Oba znaczniki mają tekstową interpretację.

W Q zaznaczono B, a następnie na podsumowaniu użyto „popraw”. Kartę roboczą zmieniono na C. Dopiero po wybraniu „zapisz” podsumowanie przekazało C do odrębnej karty zapisu. Nie jest to opis działania rzeczywistego programu. To jednoznacznie zdefiniowany przebieg papierowy, w którym wybór roboczy B nie jest końcowym rezultatem. Możliwość poprawki oznacza zachowanie kontrolowanego przejścia, a nie obowiązek korzystania z poprawki. 

## 3. 📝 Sześć stacji samodzielnych

Wykorzystuj tylko opisane reguły. Możesz zapisać wynik w tabeli lub za pomocą podpisanych kartoników. Nie odgrywaj ról osób z niepełnosprawnością. Nie mierz zdolności, czasu reakcji ani wysiłku człowieka. 

### A. Pole widoczne, lecz bez reguły dostępu

Na kartce A są opcje „Opis M”, „Wybierz M”, „Opis N”, „Wybierz N” i „Wróć”. Model sekwencyjny jest zapisany jako: Opis M → Wybierz M → Opis N → Wybierz N → Zakończenie. Wróć jest narysowane w bocznym narożniku. Nie określono żadnego przejścia do tego pola. Dla kartki B w sekwencji między wyborem N a zakończeniem znajdują się pola „Wróć do opisu” i „Zapisz wybór”. Wyjaśnij różnicę między zakresem przedstawionej treści a regułą dostępu. Zaproponuj dodatkową strzałkę dla A oraz podpis dokładnie określający, dokąd prowadzi. Co nadal trzeba określić w modelu, aby wyjaśnić działanie powrotu?

### B. Kolejność i kontekst

Kartka ma dwa odrębne bloki: Wystawa R i Wystawa S. Każdy blok zawiera nazwę, opis, opcję „wybierz” i „szczegóły”. Sekwencja pierwszego modelu: nazwa R → wybierz → szczegóły → nazwa S → opis R → wybierz → opis S → szczegóły. Drugiego: nazwa R → opis R → wybierz R → szczegóły R → nazwa S → opis S → wybierz S → szczegóły S. Przedstaw, w których momentach pierwszy model może pozostawić niejasność, do którego bloku odnoszą się pola. Zaproponuj podpisy, które jednoznacznie identyfikują powiązany dział. Wyjaśnij, dlaczego samo przestawienie elementów nie zawsze usuwa niejasność.

### C. Orientacja nie jest wyborem

Dwa fikcyjne kartoniki P i Q. Ramka oznacza aktualne położenie; osobne pole „roboczo” przechowuje wybór, a „wynik” istnieje dopiero po osobnej decyzji. Zapis zdarzeń: ramka na P, wybór P; ramka na Q bez wyboru; następnie podsumowanie. Napisz stan trzech pól w każdym momencie. W drugim przebiegu wybór Q zostaje zaznaczony dopiero na jego kartoniku. Jak różni się podsumowanie? Czy położenie na Q samo zmienia roboczy wybór P? Zaproponuj tekstową formę przekazania różnicy.

### D. Powrót a anulowanie

Makieta katalogu z trzema explicitnymi działaniami: „Wstecz” wraca do poprzedniego opisu z zachowaniem wyboru W; „Zmień wybór” otwiera ponowny wybór z zachowaniem go jako wartości roboczej; „Anuluj” usuwa W i wraca do opisu bez dokonania zapisu. Fikcyjne historie: D1 wybór K → wstecz; D2 wybór K → zmień na L; D3 wybór K → anuluj; D4 wybór K → zapisz. Uzupełnij stany roboczy i końcowy. Narysuj tabelę trzech odmiennych funkcji i wyjaśnij, dlaczego zastąpienie ich identycznym podpisem „Wróć” usuwa ważną informację.

### E. Przejście przez dodatkowe informacje

Kartka X zawiera wstęp H, trzy dodatkowe opisy D1–D3, główną część G oraz wybór W i podsumowanie P. Sekwencja jest ściśle liniowa. Kartka Y zawiera to samo, ale H dopuszcza wybór „do G” albo „czytaj dodatki”. Opracuj dwa pełne przebiegi Y, z pominięciem dodatków i bez pominięcia. Zaznacz, gdzie w każdym z nich można przeczytać kontekst głównego wyboru. Czy pominięcie dodatków powinno automatycznie zaznaczyć wybór? Co się stanie, jeżeli istotna dla wyboru reguła została umieszczona wyłącznie w pomijanym D2?

### F. Weryfikacja przed potwierdzeniem

Dwa papierowe wybory: „Zestaw A” oraz „Zestaw B”. Na karcie roboczej wskazano B. W modelu F1 następny krok potwierdza napis „wybór przyjęty” bez nazwania zestawu. W F2 pojawia się podsumowanie „roboczo B” i trzy pola „zapisz B”, „zmień”, „anuluj”. W F3 podsumowanie błędnie pokazuje A. Rozpisz, jaką informację daje każda wersja. Zaproponuj poprawkę do F1, nie wprowadzając automatycznego zapisu. W F3 wypisz różnicę między wartością roboczą, błędnie pokazanym podsumowaniem i końcowym wynikiem, który pozostaje nieznany. Zakończ raportem o zakresie tego, co wykazano na papierze, a czego nie sprawdzano.

## Źródła i multimedia

- [W3C: WCAG 2.2, Focus Order](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html), EN, oficjalne wyjaśnienie 2.4.3. Koncepcyjny punkt odniesienia do organizacji kolejności.
- [W3C: Bypass Blocks](https://www.w3.org/WAI/WCAG22/Understanding/bypass-blocks.html?trk=article-ssr-frontend-pulse_little-text-block), EN, oficjalne wyjaśnienie 2.4.1.
- [W3C: Error Prevention](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-all.html), EN, wyjaśnienie 3.3.6. Odnosi się do mechanizmów korekty lub potwierdzenia, nie do opisanego fikcyjnego katalogu.
- [Keyboard Accessibility](https://www.youtube.com/watch?v=fCKm6RP5J2w), UC Berkeley Digital Accessibility Program, USA, EN, 30.11.2023, przegląd kolejności i orientacji.
- [Keyboard Accessibility – How and what to audit](https://www.youtube.com/watch?v=-uQWvtlaIiM), Exploring Accessibility, EN, 25.01.2024, region niepotwierdzony; komentarz o różnicach między przejściem a użytecznością.
- [Accesibilidad web: guía para noobies](https://www.youtube.com/watch?v=gKBTMnxLGvc), Mia Salazar, T3chFest, Hiszpania, ES, 05.04.2024, szersze wprowadzenie do dostępności.

Publiczne opisy i daty sprawdzono 27.12.2026; nagrań nie odtwarzano, prawa kopiowania nieustalone. Filmy są odsyłaczami edukacyjnymi, nie potwierdzeniem zgodności ani poleceniem testowania realnych systemów. Nie skopiowano cudzych nagrań, muzyki, grafik lub transkryptów. Przegląd rzeczywistych materiałów edukacyjnych przez kompetentne osoby pozostaje osobnym zadaniem.

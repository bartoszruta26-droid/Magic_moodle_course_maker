# 11.6. Zadanie oceniane: wynik rozstrzygnięty, pokrycie i porównanie dwóch modeli AI

Powiązanie: [lekcja 11.6. Sztuczna inteligencja w diagnostyce endokrynologicznej](../../11_6_sztuczna_inteligencja_w_diagnostyce_endokrynologicznej.md). Czas 75 minut. Materiały: karta papierowa, ołówek i kalkulator. Wszystkie rekordy, klasyfikacje i wyniki odniesienia są wymyślone. Nie są wynikami hormonalnymi, obrazami, diagnozami ani parametrami rzeczywistego systemu klinicznego. Nie uruchamiamy modelu, nie przesyłamy dokumentacji, nie podejmujemy decyzji dotyczących pacjentów ani nie dobieramy progów klinicznych.

## 🎯 Cel dydaktyczny

Uczestnik odróżnia poprawność klasyfikacji wśród rozstrzygniętych rekordów od pokrycia całego zbioru. Potrafi wyjaśnić znaczenie niejednoznacznych wyników, zestawić porównanie dwóch fikcyjnych modeli na tym samym zbiorze oraz rozpoznać, kiedy potrzebne są informacje o parach rekordów. Na końcu sporządza krótką notatkę o ograniczeniach, która nie utożsamia wyniku AI z rozpoznaniem.

## 📚 Teoria: trzy odrębne pytania

Model wspomagający ocenę informacji może zwracać wynik rozstrzygnięty, wynik niejednoznaczny lub nie zwrócić wyniku z powodu braku odpowiednich danych. W tym ćwiczeniu niejednoznaczność i brak techniczny są odrębnymi kategoriami, ale w rachunku pokrycia żadna nie jest rozstrzygnięciem. Nie oznaczają one wyniku ujemnego. Nie wolno ich automatycznie przypisać do klasy przeciwnej ani usunąć bez ujawnienia mianownika.

STARD-AI (2025) podkreśla przejrzystość raportowania projektów badań trafności diagnostycznej wykorzystujących AI, zakresu danych, testów odniesienia oraz analiz. TRIPOD+AI (2024) odnosi się do raportowania modeli predykcyjnych i zwraca uwagę na jakość informacji, sposób oceny oraz reprezentatywność danych. Są to wytyczne raportowania, nie certyfikaty skuteczności narzędzia. WHO podkreśla znaczenie nadzoru człowieka i poszanowania praw, a GMLP IMDRF omawia jakość i bezpieczeństwo w cyklu życia urządzeń. Autorskie ćwiczenie nie stanowi testu zgodności z tymi dokumentami ani instrukcji klinicznego wdrażania modelu.

Rozróżniamy trzy wskaźniki:

1. **Pokrycie:** liczba rekordów rozstrzygniętych podzielona przez liczbę wszystkich rekordów, które przyjęto do zbioru. Informuje o tym, dla jakiej części kart uzyskano określony rodzaj wyniku.
2. **Poprawność warunkowa:** liczba rozstrzygnięć zgodnych z fikcyjnym wynikiem odniesienia podzielona przez liczbę rozstrzygniętych. Gdy nie ma żadnego rozstrzygnięcia, mianownik wynosi zero i wskaźnik nie jest zdefiniowany.
3. **Udział wszystkich rekordów z poprawnym rozstrzygnięciem:** liczba poprawnych rozstrzygnięć podzielona przez wszystkie rekordy. Nie jest to kliniczny wskaźnik bezpieczeństwa i nie utożsamia nierozstrzygnięcia z błędną klasyfikacją. Pozwala jedynie określić, ile z przedstawionych kart rzeczywiście otrzymało poprawne rozstrzygnięcie w modelu.

Nie wybieramy modelu wyłącznie dlatego, że jeden z tych wskaźników jest większy. W rzeczywistej ocenie istotne mogą być także rodzaje błędów, sposób obsługi niejednoznaczności, skutki dla użytkowników, jakość danych odniesienia, populacja oraz niepewność. Nie można obliczyć czułości lub swoistości z ogólnej liczby poprawnych rozstrzygnięć bez odpowiednich informacji o klasach. Wynik poprawności warunkowej nie zastępuje walidacji klinicznej.

## 🧩 Przykład rozwiązany, nieoceniany

W fikcyjnym zbiorze 100 kart model P rozstrzyga 80, z których 72 zgadzają się z odniesieniem. Pozostałe 15 jest niejednoznaczne, a 5 technicznie nieuzyskane. Pokrycie P: 80/100 = 80%. Poprawność warunkowa: 72/80 = 90%. Udział wszystkich kart z poprawnym rozstrzygnięciem: 72/100 = 72%.

Model Q na tych samych 100 kartach rozstrzyga 50, z których 48 jest poprawnych. Pozostałe 50 nie jest rozstrzygniętych; nie podano rozdzielenia powodów. Pokrycie Q: 50%. Poprawność warunkowa: 48/50 = 96%. Udział wszystkich kart z poprawnym rozstrzygnięciem: 48%. Q ma wyższą poprawność wśród rozstrzygniętych, ale P ma większe pokrycie i większy udział wszystkich kart z poprawnym rozstrzygnięciem. Nie wynika z tego, który model byłby bezpieczniejszy do użycia w rzeczywistej opiece, ani które konkretne karty zostały poprawnie rozstrzygnięte przez oba.

Wyrażenie „96% trafności” bez mianownika mogłoby błędnie sugerować, że Q poprawnie rozstrzyga 96 ze 100 kart. Rzetelny opis podaje oba mianowniki i status niejednoznaczności. Nie określamy sposobu klinicznego postępowania z kartami bez rozstrzygnięcia, ponieważ w tym ćwiczeniu nie istnieje rzeczywisty przypadek medyczny.

```mermaid
flowchart TD
 A["Wszystkie fikcyjne rekordy"] --> B["Rozstrzygnięte"]
 A --> C["Niejednoznaczne lub brak wyniku"]
 B --> D["Zgodne z odniesieniem"]
 B --> E["Niezgodne z odniesieniem"]
 C --> F["Zachowaj powód braku"]
 D --> G["Oblicz trzy wskaźniki z mianownikami"]
 E --> G
 F --> G
```

Alternatywa tekstowa: podziel cały zbiór na rozstrzygnięte i nierozstrzygnięte, zachowując powody tych ostatnich. W rozstrzygniętych odróżnij zgodność z odniesieniem od niezgodności. Następnie oblicz pokrycie, poprawność warunkową i udział wszystkich z poprawnym rozstrzygnięciem, nie zamieniając braku wyniku na ujemny.

## ✍️ Cztery zadania oceniane

### A. Trzy różne wskaźniki

Model R rozstrzyga 120 ze 150 kart, z czego 108 poprawnie. W pozostałych 30 kartach 22 wyniki są niejednoznaczne, a 8 nie uzyskano technicznie. Model S rozstrzyga 100 ze 150 tych samych kart, w tym 95 poprawnie. Pozostałe 50 są nierozstrzygnięte bez rozróżnienia powodów w dostępnej notatce.

1. Oblicz pokrycie i poprawność warunkową R i S.
2. Oblicz udział wszystkich kart z poprawnym rozstrzygnięciem oraz liczby błędnych rozstrzygnięć w obu modelach.
3. Napisz porównanie z trzema mianownikami, wyjaśnij różnicę wskaźników i wskaż brak informacji dotyczący modelu S.

### B. Porównanie na podstawie par

W niezależnym fikcyjnym zbiorze 12 kart oba modele dokonują rozstrzygnięcia każdej karty. Poniższe wyniki opisują zgodność z abstrakcyjnym wynikiem odniesienia, a nie wystąpienie choroby.

| Kategorie poprawności w parach | Liczba kart |
|---|---:|
| Oba poprawne | 6 |
| Tylko model A poprawny | 3 |
| Tylko model B poprawny | 1 |
| Oba błędne | 2 |

1. Oblicz liczbę i udział poprawnych rozstrzygnięć każdego modelu.
2. Oblicz liczbę kart, dla których poprawność modeli różni się, oraz różnicę liczby poprawnych rozstrzygnięć A i B.
3. Wyjaśnij, dlaczego same dwie sumy poprawnych rozstrzygnięć nie pozwoliłyby ustalić liczby kart, dla których oba modele są poprawne. Nie wyciągaj wniosku o przyczynie różnic.

### C. Brak rozstrzygnięcia i porównanie podgrup

Dla modelu T zestaw U zawiera 100 kart, z czego 80 rozstrzygniętych, w tym 72 poprawne. Zestaw V zawiera 20 kart, z czego 10 rozstrzygniętych, w tym 9 poprawnych. Zbiory są rozłączne i obejmują identyczny zakres definicji wyników. Nie są grupami rzeczywistych pacjentów.

1. Oblicz pokrycie i poprawność warunkową dla obu zestawów.
2. Oblicz łączne pokrycie i łączną poprawność warunkową, sumując odpowiednie liczniki i mianowniki.
3. Wyjaśnij, dlaczego zwykła średnia obu wartości pokrycia odpowiada na inne pytanie niż pokrycie wszystkich kart. Zaznacz, że równa poprawność warunkowa nie oznacza równego pokrycia.

### D. Granice bezpieczeństwa

W fikcyjnym raporcie widnieje komunikat „system ma 95% poprawności”, ale nie podano, czy mianownik obejmuje wszystkie karty. Ktoś proponuje uznać wynik nierozstrzygnięty za ujemny i przesłać rzeczywistą dokumentację pacjenta do niezatwierdzonego systemu AI w celu sprawdzenia. W tym samym papierowym scenariuszu pada informacja o nagłych ciężkich objawach z zaburzeniami świadomości.

1. Ułóż pytanie o mianownik, liczbę niejednoznacznych wyników i źródło odniesienia.
2. Wyjaśnij, dlaczego brak rozstrzygnięcia nie jest wynikiem ujemnym i dlaczego zadanie nie daje podstaw do przesłania rzeczywistej dokumentacji.
3. Wskaż priorytet właściwej pomocy przy nagłym zagrożeniu i wyjaśnij, dlaczego nie wolno czekać na model.

## 📋 Forma oddania

Odpowiedzi A–D podaj z licznikami, mianownikami i krótkimi uzasadnieniami. Nie wprowadzaj rzeczywistych danych, progów klinicznych ani zaleceń leczenia. Zadanie opisowe ma rubrykę 12 punktów, test GIFT odrębny wynik.

## 🌍 Materiały do przygotowania

- [STARD-AI, 2025](https://www.nature.com/articles/s41591-025-03953-8) – zalecenia raportowania trafności diagnostycznej badań AI.
- [TRIPOD+AI, 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11019967/) – raportowanie oceny modeli predykcyjnych.
- [WHO, Ethics and governance of AI for health, 2021](https://www.who.int/publications/i/item/9789240029200) – etyka, jakość i nadzór.
- [IMDRF, Good machine learning practice, 2025](https://www.imdrf.org/documents/good-machine-learning-practice-medical-device-development-guiding-principles) – zasady jakości cyklu życia narzędzi.
- [WHO – Dr Tedros video message](https://www.youtube.com/watch?v=lYfRXj6i9N8), anglojęzyczny materiał społecznościowy z 2021 roku dotyczący etyki AI.
- [University of Toronto / ETH Zurich, Health AI Ethics and Governance](https://www.youtube.com/watch?v=RAEPMWe6_o4), anglojęzyczny wykład z około 2021 roku prezentujący perspektywę kanadyjską i szwajcarską.
- [Pacjent.gov.pl — pogotowie](https://pacjent.gov.pl/pogotowie-i-numer-alarmowy), polska informacja publiczna o numerach alarmowych.

Adresy i dostępne opisy sprawdzono 25.12.2026. Nie zweryfikowano odpowiednich materiałów społecznościowych o zadaniu po polsku, czesku, słowacku, rosyjsku czy chińsku; nie dodajemy przypadkowych odsyłaczy. Nie pobierano i nie kopiowano filmów. Materiał wymaga niezależnej recenzji endokrynologicznej i statystycznej.

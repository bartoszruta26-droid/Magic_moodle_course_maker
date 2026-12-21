# 1.6. Dwa końce przedziału nie wyznaczają pola przepływu

**Cel:** Podasz granice objętości ze znanych końcowych odczytów i założenia monotoniczności, bez zgadywania pośrednich wartości.

## Teoria

Objętość przetłoczonego powietrza to pole pod wykresem dodatniego przepływu w czasie. Jeśli wiemy, że przepływ na odcinku tylko rośnie albo tylko maleje, to pozostaje między wartościami końcowymi. Najprostsze granice objętości dają więc dwa prostokąty: czas odcinka razy niższy odczyt oraz czas razy wyższy odczyt. Trapez daje wartość pomiędzy nimi. Jest dokładny przy zmianie liniowej, ale same końcowe punkty nie dowodzą, że taka zmiana zaszła.

## Rozwiązany przykład

W fikcyjnej aparaturze przepływ rośnie od 1 do 3 L/s przez 2 s. Dolna granica to **1 × 2 = 2 L**, górna to **3 × 2 = 6 L**. Przy liniowej zmianie wynik wyniósłby **(1 + 3)/2 × 2 = 4 L**. Jeśli większość wzrostu nastąpiła pod koniec, wynik może być bliższy 2 L, mimo tych samych końcowych odczytów.

## Zadanie samodzielne

Na wykresie są trzy odczyty: 1 L/s w chwili 0 s, 3 L/s po 1 s oraz 2 L/s po 3 s. Wiadomo, że pierwszy odcinek jest rosnący, a drugi malejący. Oblicz dolną i górną granicę łącznej objętości oraz wynik przy założeniu liniowej zmiany na obu odcinkach. Czy z podanych informacji można wybrać ten wynik jako jedyny możliwy?

### Odpowiedź i uzasadnienie

Pierwszy odcinek daje **1–3 L**, drugi **4–6 L**, a łącznie **5–9 L**. Model liniowy daje **2 + 5 = 7 L**. To dopuszczalny wynik modelu, lecz nie jedyny wynik zgodny z próbkami. Bez uzasadnionej monotoniczności nawet te granice nie muszą obowiązywać, bo między odczytami może się pojawić wyższy lub niższy przepływ.

Przykład dotyczy fikcyjnej aparatury, nie interpretacji badania u człowieka.

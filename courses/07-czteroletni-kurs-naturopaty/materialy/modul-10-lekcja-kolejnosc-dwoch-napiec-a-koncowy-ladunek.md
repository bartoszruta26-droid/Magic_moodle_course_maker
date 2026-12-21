# Moduł 10. Te same dwa napięcia, inny wynik po zamianie kolejności

**Cel:** obliczyć napięcie kondensatora po dwóch etapach i ustalić, dlaczego średnie napięcie źródła nie wystarcza do wyznaczenia wyniku końcowego.

## Teoria

W prostym obwodzie RC kondensator zbliża się do stałego napięcia źródła U. Jeśli każdy etap trwa tyle, że zostaje połowa początkowej różnicy, to z wartości V na starcie po etapie otrzymujemy V' = (V + U)/2. Dwa takie etapy z napięciami U₁ i U₂ dają V'' = V/4 + U₁/4 + U₂/2. Późniejsze napięcie ma większą wagę, choć oba etapy są równie długie. W idealnym modelu taki etap trwa RC × ln(2).

## Rozwiązany przykład

Kondensator startuje od 0 V. Dla źródła 8 V, a następnie 0 V, napięcie po etapach to 4 i 2 V. Przy kolejności 0, potem 8 V, otrzymujemy 0 i 4 V. Średnie napięcie źródła w obu próbach wynosi 4 V, ale nie określa końcowego odczytu.

## Zadanie samodzielne

Zacznij od 2 V. Oblicz odczyty po każdym etapie dla kolejności 4 → 12 V oraz 12 → 4 V. Oblicz też, co otrzymasz na końcu, jeśli oba etapy odbędą się przy stałym 8 V.

## Odpowiedź i uzasadnienie

Dla 4 → 12 V odczyty to 3 i 7,5 V. Dla 12 → 4 V to 7 i 5,5 V. Przy stałym 8 V: 5 i 6,5 V. 8 V jest średnią obu różnych napięć, ale stałe napięcie daje w tym modelu trzeci wynik. To zadanie z symulacji obwodu, nie instrukcja pracy z urządzeniem medycznym.

# Lekcja 12.7. Urządzenie pomiarowe a urządzenie przekazujące wynik

**Cel:** W fikcyjnym dzienniku zdalnego monitorowania wskażesz urządzenie, które wytworzyło odczyt, i odróżnisz je od urządzenia, które jedynie przesłało dane.

Uzupełnienie [modułu 12.7](../course.md). Używamy kart z pracowni dydaktycznej i odczytów w jednostkach umownych. Nie oceniamy stanu zdrowia ani nie stawiamy rozpoznań.

## Teoria

Urządzenie pomiarowe wytwarza odczyt. Telefon lub bramka może odebrać gotową liczbę i przekazać ją dalej, nie tworząc nowego pomiaru. Etykieta „wysłano przez” mówi o drodze danych, niekoniecznie o ich źródle.

W HL7 FHIR R5 pole `Observation.device` wskazuje urządzenie, które generuje pomiar, lub jego ustawienia zapisane jako odpowiedni zasób. Standard nie przeznacza tego pola dla samej bramki przekazującej dane. Gdy ma to znaczenie, udział bramki można odnotować w śladzie pochodzenia danych (`Provenance`).

## Przykład rozwiązany

Czujnik S1 wytworzył odczyt 42. Telefon T1 odebrał liczbę i przesłał ją bez zmiany. Wskazujemy S1 jako źródło pomiaru, a T1 jako element drogi przesyłu. Jeśli telefon ponownie wyśle tę samą, jednoznacznie oznaczoną obserwację, drugi zapis przesyłu nie będzie dowodem na drugi pomiar.

## Zrób samodzielnie

| Karta | Co wiadomo? |
| --- | --- |
| A | Czujnik S2 wytworzył odczyt. Pierwszą kopię wysłał T1, a tę samą obserwację przesłała później bramka B1. |
| B | W identyfikowalnym zapisie jest tylko „przesłano przez B2”. Brak nazwy czujnika i innych danych o źródle. |
| C | Telefon T3 sam wytworzył odczyt na podstawie własnego wbudowanego czujnika i wysłał go do dziennika. |

1. Dla każdej karty wskaż źródło odczytu albo zapisz „nieustalone”.
2. Czy w A są dwa pomiary? Czy B1 i B2 powinny trafić do pola urządzenia pomiarowego tylko dlatego, że wysłały dane?

## Odpowiedź i uzasadnienie

1. **A:** S2. **B:** źródło nieustalone; znamy tylko bramkę. **C:** T3, bo w tym przypadku telefon sam mierzył, a nie tylko przekazał cudzy wynik.
2. W A opisano jedną obserwację i dwa przesłania. B1 ani B2 nie przypisujemy roli urządzenia pomiarowego na podstawie samego udziału w transmisji. O roli decyduje wykonana czynność, a nie rodzaj urządzenia.

**Źródło:** [HL7 FHIR R5, Observation.device](https://hl7.org/fhir/R5/observation-definitions.html#Observation.device).

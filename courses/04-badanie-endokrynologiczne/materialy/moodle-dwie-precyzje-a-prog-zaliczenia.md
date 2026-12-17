# Ocenianie w Moodle — dwa zrzuty, różna precyzja

**Ćwiczenie z fikcyjną rubryką.** To reguła zadania, nie domyślna konfiguracja Moodle.

Wartość źródłowa jest wielokrotnością 0,0001 pkt, a zaliczenie wymaga co najmniej **17,5000 pkt**. Pierwszy zrzut dla próby T pokazuje **17,50**. Drugi może pokazać większą precyzję. Oba widoki zaokrąglają bezpośrednio wartości źródłowe, z połową w górę. Nie zaokrąglają jednego zrzutu na podstawie drugiego.

## Zadanie

Wskaż zakres i decyzję dla każdego wiersza. Zakresy podaj w krokach 0,0001 pkt.

| Potwierdzony drugi zapis | Dopuszczalny wynik dla próby T | Decyzja |
|---|---|---|
| 17,500, ten sam identyfikator próby | 17,4995–17,5004 | Nierozstrzygnięta: zakres zawiera wartości poniżej progu i od progu wzwyż. |
| 17,501, ten sam identyfikator próby | 17,5005–17,5014 | Zaliczenie: cały zakres jest powyżej progu. |
| 17,499, ten sam identyfikator próby | 17,4985–17,4994 | Niezaliczenie: cały zakres jest poniżej progu. |
| 17,501, inny identyfikator próby | 17,4950–17,5049 na podstawie pierwszego zrzutu | Nierozstrzygnięta: drugi zapis nie zawęża T. |

**Klucz:** dla tej samej próby przetnij zbiory zgodne z obiema etykietami. Dodatkowe miejsce po przecinku zawęża zakres, ale nie zawsze daje decyzję. Innego identyfikatora nie wolno użyć jako drugiego pomiaru tej samej próby.

**Ocena odpowiedzi:** wskaż co najmniej jeden wynik po obu stronach progu dla wiersza 1 oraz wyjaśnij różnicę między większą dokładnością wyświetlania a dokładną wartością źródłową.

Zobacz też: [Zaokrąglona etykieta a granica zaliczenia](moodle-etykieta-a-prog-na-koncu-zakresu.md).

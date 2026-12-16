# Ocenianie w Moodle — zaokrąglenie i obcięcie tej samej oceny

**Ćwiczenie na fikcyjnej rubryce.** Reguły wyświetlania są podane w zadaniu; nie opisują domyślnego zachowania Moodle.

Surowy wynik jest nieujemny i zapisany co 0,0001 pkt. Próg zaliczenia to **17,5000 pkt**. Widok A pokazuje **17,50** po zaokrągleniu bezpośrednio z wartości surowej do dwóch miejsc z połową w górę. Widok B wyświetla dwa miejsca po przecinku przez odrzucenie dalszych cyfr, również bezpośrednio z wartości surowej. Oba widoki dotyczą tej samej pozycji oceny, próby i wersji zapisu.

## Zadanie

Dla każdego wskazania widoku B ustal, czy zaliczenie jest pewne, wykluczone lub czy zapisy są sprzeczne. Wskaż przedział wartości zgodnych z oboma widokami.

## Klucz

Sam widok A dopuszcza **17,4950–17,5049 pkt**: 100 wartości w krokach 0,0001 pkt.

| Widok B | Zakres według samego B | Wspólny zakres z A | Wniosek |
|---|---|---|---|
| 17,50 | 17,5000–17,5099 | 17,5000–17,5049 | Zaliczenie: nawet dolna granica spełnia próg. |
| 17,49 | 17,4900–17,4999 | 17,4950–17,4999 | Brak zaliczenia: żadna wspólna wartość nie sięga progu. |
| 17,51 | 17,5100–17,5199 | Brak | Sprzeczność: zweryfikuj źródło, reguły i wersję zapisu. Nie przypisuj wyniku. |

**Pytanie kontrolne:** Widok B pokazuje 17,50, ale pochodzi sprzed aktualizacji oceny. Czy wolno zawęzić obecny wynik do 17,5000–17,5049? **Nie.** Identyfikator próby nie wystarcza: bez potwierdzenia tej samej wersji wyniku obecny widok A sam nie rozstrzyga zaliczenia.

**Ocenianie odpowiedzi:** 1 pkt za zakres A, po 1 pkt za każdy poprawny wspólny zakres i wniosek oraz 1 pkt za wyjaśnienie, dlaczego starsza wersja nie jest dodatkowym ograniczeniem. Maksymalnie 5 pkt.

Zobacz też: [Dwa zrzuty, różna precyzja](moodle-dwie-precyzje-a-prog-zaliczenia.md).

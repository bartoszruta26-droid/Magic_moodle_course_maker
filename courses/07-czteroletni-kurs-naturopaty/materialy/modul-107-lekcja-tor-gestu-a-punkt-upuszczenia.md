# Moduł 107. Tor gestu a punkt upuszczenia

**Cel:** rozpoznasz dwie różne bariery ruchowe w ćwiczeniu przeglądarkowym i zaproponujesz sposób wykonania tej samej czynności zwykłym kliknięciem lub stuknięciem.

## Teoria

Nie każdy ruch palca po ekranie jest takim samym gestem. W geście zależnym od toru liczy się kierunek, kształt ścieżki lub tempo ruchu. Przykładem jest polecenie „przesuń szybko poziomo, aby przejść dalej”. W przeciąganiu bez wymaganego toru zwykle wystarczy chwycić element i puścić go nad właściwym celem; droga pomiędzy nimi nie ma znaczenia.

WCAG 2.2 omawia te przypadki osobno. Kryterium 2.5.1 dotyczy funkcji treści wymagających gestu zależnego od toru lub użycia kilku punktów dotyku, a 2.5.7 dotyczy przeciągania. Jeśli gest lub przeciąganie nie jest istotą czynności, użytkownik powinien móc osiągnąć ten sam wynik prostą obsługą wskaźnikiem. Skrót klawiaturowy może pomóc, ale sam nie daje alternatywy osobie, która korzysta wyłącznie ze wskaźnika.

## Rozwiązany przykład

W fikcyjnej karcie projektu uczeń musi przesunąć szybko palcem w lewo, by zobaczyć następny przykład. Ruch po łuku nie działa. Liczy się tor, więc sprawdzamy 2.5.1. Widoczny przycisk „Następny przykład” powinien uruchomić tę samą zmianę po jednym kliknięciu lub stuknięciu. Podczas próby porównaj nagłówek następnego przykładu po geście i po przycisku, zaczynając w obu przypadkach od tej samej karty.

## Zadanie

Ćwiczenie ma dwa elementy:
1. Planszę przybliża się wyłącznie przez rozsunięcie dwóch palców.
2. Kartę „Cel projektu” przeciąga się do kolumny „Gotowe”. Można iść dowolną drogą, pod warunkiem że na końcu karta znajdzie się w kolumnie.

Dopasuj kryterium do każdej sytuacji. Zaproponuj alternatywy dla osoby sterującej jednym wskaźnikiem i podaj, co sprawdzić po ich użyciu.

## Odpowiedź i uzasadnienie

1. **2.5.1:** potrzebne są dwa punkty dotyku. Przyciski „Powiększ” i „Pomniejsz” powinny pozwolić uzyskać te same dostępne poziomy przybliżenia. Sprawdź każdy poziom, nie tylko pierwsze powiększenie.
2. **2.5.7:** trzeba chwycić i przeciągnąć kartę, ale sam tor nie ma znaczenia. Można dać przycisk „Przenieś do Gotowe” przy karcie. Sprawdź, czy karta trafia do tej samej kolumny, zachowuje treść i nie pozostawia kopii w poprzedniej kolumnie. To nie jest pełny audyt dostępności, lecz próba równoważności sposobów wykonania dwóch czynności.

Źródła: W3C WAI, [2.5.1 Gesty wskaźnikiem](https://www.w3.org/WAI/WCAG22/Understanding/pointer-gestures.html) i [2.5.7 Przeciąganie](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html).

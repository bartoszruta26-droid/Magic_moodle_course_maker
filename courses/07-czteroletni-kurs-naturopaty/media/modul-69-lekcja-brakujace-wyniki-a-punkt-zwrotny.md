# Moduł 69. Brakujące wyniki a punkt zmiany wniosku

**Cel:** znajdziesz założenie o brakujących wynikach, przy którym odwraca się porównanie średnich dwóch fikcyjnych grup.

## Teoria

Gdy niektórych pomiarów brakuje, porównanie samych dostępnych wyników może zmienić się po uwzględnieniu osób bez pomiaru. W analizie wrażliwości sprawdzamy kilka rozsądnych założeń o tych brakach, nie uznając ich za obserwacje. **Punkt zmiany wniosku** (tipping point) to granica, przy której zmienia się wybrane rozstrzygnięcie. W tej lekcji rozstrzygamy tylko, która średnia jest wyższa. W badaniach analizuje się też niepewność oszacowania i można wybrać inną granicę, np. próg znaczenia praktycznego.

## Rozwiązany przykład

W dwóch fikcyjnych grupach jest po 10 osób. Po zajęciach zmierzono umowny wynik na skali 0–10. W A dostępnych jest 8 wyników o sumie 56; w B wszystkie 10 o sumie 60. Średnie dostępne to **7 w A i 6 w B**. Niech x oznacza zakładaną średnią dwóch brakujących wyników A. Średnia dla całej A w takim scenariuszu to (56 + 2x)/10. Warunek remisu to **56 + 2x = 60**, czyli **x = 2**.

- Dla x = 1: średnia A to **5,8**, poniżej 6 w B.
- Dla x = 3: średnia A to **6,2**, powyżej 6 w B.

Granica 2 nie mówi, jakie były brakujące wyniki. Mówi, gdzie zmienia się kierunek porównania.

## Zrób samodzielnie

W drugim przykładzie grupy również liczą po 10 osób. A ma 8 odczytów o sumie 48, a B komplet 10 odczytów o sumie 50. Na tej samej fikcyjnej skali wyznacz średnią brakujących wyników A, która daje remis. Oblicz średnią A dla założeń x = 0 i x = 3. Czy którekolwiek z tych obliczeń dowodzi skuteczności ćwiczeń?

### Odpowiedź i uzasadnienie

B ma średnią **5**. Remis: **48 + 2x = 50**, czyli **x = 1**. Przy x = 0 średnia A wynosi **4,8**, a przy x = 3 **5,4**. Różne założenia zmieniają kierunek porównania. Nie wiemy, które jest trafne, a samo policzenie różnicy średnich nie uwzględnia niepewności ani jakości projektu badania, więc nie dowodzi skuteczności.

Źródło metodologiczne: [ICH E9(R1), wersja końcowa FDA, sekcja B.1–2 o analizie wrażliwości](https://www.fda.gov/media/148473/download#page=20). Przykłady nie zawierają danych medycznych i nie opisują skuteczności rzeczywistej interwencji.

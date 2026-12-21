# 3.11. Jak wykonano pomiar, a jakiego urządzenia użyto?

**Cel:** przypiszesz metodę i urządzenie do dwóch odrębnych pól fikcyjnej obserwacji w HL7 FHIR R5.

## Teoria

`Observation.method` opisuje, jak wykonano obserwację. `Observation.device` wskazuje użyte urządzenie lub właściwy wskaźnik urządzenia przez odsyłacz do zasobu `Device` albo `DeviceMetric`. Metoda może być taka sama przy dwóch różnych egzemplarzach urządzenia. Jedno urządzenie może też obsługiwać więcej niż jeden sposób pomiaru. Nie dopisuj metody na podstawie samego identyfikatora sprzętu, jeśli nie wiadomo, w jakim trybie go użyto. Ta sama wartość i jednostka nie uzupełniają brakujących pól.

## Rozwiązany przykład

W symulacji P i Q to dwa fizycznie odrębne przyrządy edukacyjne. Oba wykorzystano do ręcznego odczytu położenia na wzorcu w tej samej jednostce. W obu rekordach metoda jest taka sama. Pierwszy rekord wskazuje `Device/przyrzad-p`, a drugi `Device/przyrzad-q`. Nazwa urządzenia nie zastępuje informacji o metodzie, a różne identyfikatory nie dowodzą różnicy w metodzie.

## Zadanie

W fikcyjnym formularzu jest jedna stacja pomiarowa `Device/stacja-a`. W pierwszej próbie zapisano „odczyt ręczny” i 12 mm. W drugiej zapisano „odczyt optyczny” i też 12 mm. W trzeciej wiadomo tylko, że użyto tej samej stacji i zapisano 12 mm.
1. Podaj dla trzech wpisów informację o metodzie i urządzeniu.
2. Czy w trzecim można automatycznie skopiować „odczyt optyczny” dlatego, że wynik i urządzenie są takie same?

## Odpowiedź i uzasadnienie

1. Metody: ręczna, optyczna, nieustalona. Wszystkie trzy wpisy mogą wskazywać `Device/stacja-a`, jeśli to urządzenie faktycznie zapisano. W trzecim nie wypełniaj pola metody domysłem; dołóż informację o braku tylko zgodnie z przyjętym sposobem dokumentowania.
2. Nie. Ten sam odsyłacz do stacji odpowiada na pytanie o sprzęt, a 12 mm podaje wynik. Żadna z tych informacji nie mówi, którego trybu użyto. W razie potrzeby sprawdź zapis wykonania próby.

Źródło: [HL7 FHIR R5, Observation.method i Observation.device](https://hl7.org/fhir/R5/observation-definitions.html#Observation.method). Przykłady są fikcyjne i nie oceniają porównywalności rzeczywistych badań.

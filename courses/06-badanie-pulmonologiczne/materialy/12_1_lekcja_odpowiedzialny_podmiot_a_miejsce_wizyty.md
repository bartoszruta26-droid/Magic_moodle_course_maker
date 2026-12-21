# 12.1. Podmiot odpowiedzialny a miejsce wizyty

**Cel:** w fikcyjnym zapisie kontaktu odróżnisz organizację odpowiedzialną od miejsca oraz ustalisz, czy wpis o sali oznacza, że uczestnik w niej był.

## Teoria

W HL7 FHIR R5 pole `Encounter.serviceProvider` odnosi się do organizacji przede wszystkim odpowiedzialnej za świadczenia podczas danego kontaktu. Wpisy `Encounter.location` opisują miejsca związane z kontaktem, a każdy wskazuje miejsce przez `location.location`. Wpis może zawierać stan obecności i okres. Miejsce oznaczone jako `planned` oznacza plan, nie potwierdzony pobyt. Wpis z `completed` może dokumentować zakończony pobyt w konkretnym miejscu, niezależnie od stanu całego kontaktu. Adres organizacji nie zastępuje udokumentowanej lokalizacji uczestnika.

## Rozwiązany przykład

W ćwiczeniu organizacja „Zespół Północ” odpowiada za kontakt. Rozmowa odbyła się gościnnie w sali A od 09:10 do 09:25, a z planowanej sali B nie skorzystano. „Zespół Północ” to `serviceProvider`. Sala A ma wpis `completed` z okresem 09:10–09:25, czyli 15 minut. Sali B nie liczymy jako zajętej przez uczestnika, nawet jeśli widnieje w danych planu. Sama obecność w sali A nie informuje, kto jest właścicielem sali ani jaka procedura miała w niej miejsce.

## Zadanie

Organizacja „Ośrodek Zielony” odpowiada za jeden fikcyjny kontakt. Rejestr wskazuje trzy miejsca: salę C (`completed`, 10:00–10:12), salę D (`planned`, bez potwierdzonego pobytu) oraz salę E (`completed`, 10:17–10:23). 
1. Podaj organizację odpowiedzialną i liczbę miejsc z potwierdzonym zakończonym pobytem.
2. Ile minut udokumentowano łącznie w C i E? Czy brak zapisu miejsca w przerwie potwierdza pobyt w D?

## Odpowiedź i uzasadnienie

1. Organizacja odpowiedzialna to „Ośrodek Zielony”. Potwierdzono dwa miejsca: C i E.
2. W C udokumentowano 12 minut, w E 6 minut, razem 18. Pięć minut między wpisami nie wskazuje samo w sobie żadnej lokalizacji, a w D potwierdzono tylko plan. Nie dopisuj miejsca na podstawie założenia i nie traktuj 18 minut jako pełnego czasu kontaktu.

Źródło: [HL7 FHIR R5, Encounter: serviceProvider i location](https://hl7.org/fhir/R5/encounter-definitions.html#Encounter.location). Przykłady uczą dokumentacji, nie interpretacji klinicznej.

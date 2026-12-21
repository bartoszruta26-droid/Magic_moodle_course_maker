# 12.7. Kiedy skalibrowano kanał, a kiedy powstał wynik?

**Cel:** w fikcyjnym przebiegu zdalnego monitorowania odróżnisz czas kalibracji, czas pomiaru i czas udostępnienia wyniku.

## Teoria

FHIR R5 pozwala opisać kanał pomiarowy urządzenia jako `DeviceMetric`. Pole `DeviceMetric.calibration.time` określa czas ostatniej wykonanej kalibracji danego rodzaju. Sam odczyt zapisujemy w `Observation`: `effective[x]` określa czas lub przedział, którego dotyczy wynik, a `issued` wskazuje, kiedy dana wersja została udostępniona. W `Observation.device` można wskazać urządzenie lub kanał, który wygenerował pomiar. Sam telefon przekazujący wynik nie staje się z tego powodu urządzeniem pomiarowym. Aktualny opis kanału nie dowodzi, jaka kalibracja obowiązywała przy każdym dawnym wyniku.

## Przykład rozwiązany

Fikcyjny kanał przepływu skalibrowano o 08:00, pomiar z makiety opisano godziną 08:12, a wynik udostępniono o 08:40. Od kalibracji do pomiaru upłynęło 12 minut, od pomiaru do udostępnienia 28. Podanie 40 minut jako wieku kalibracji przy pomiarze byłoby pomyleniem dwóch zdarzeń. Te odstępy nie informują same w sobie, czy pomiar był wystarczająco dokładny.

## Ćwiczenie samodzielne

Zapis A ma czas pomiaru 09:14 i udostępnienia 09:28. Archiwalny opis kanału sprzed pomiaru wskazuje kalibrację o 08:54; nowszy opis, odczytany o 09:31, pokazuje kalibrację o 09:19. Oblicz dwa odstępy: od kalibracji zapisanej przed A do pomiaru oraz od pomiaru do udostępnienia. Co zrobisz, jeśli zachował się tylko nowszy opis?

## Odpowiedź i uzasadnienie

Od 08:54 do 09:14 upłynęło **20 minut**, a od 09:14 do 09:28 **14 minut**. Kalibracja o 09:19 jest późniejsza niż pomiar, więc nie przypisujemy jej do A. Jeżeli pozostał wyłącznie nowszy opis, wiek kalibracji przy A jest **nieustalony**; można podać odstęp między pomiarem i udostępnieniem, lecz nie trzeba zgadywać wcześniejszej kalibracji. To ćwiczenie o dokumentacji na fikcyjnych danych, a nie próg ważności kalibracji.

Źródła: [HL7 FHIR R5, DeviceMetric](https://hl7.org/fhir/R5/devicemetric-definitions.html#DeviceMetric.calibration.time) oraz [Observation](https://hl7.org/fhir/R5/observation-definitions.html).

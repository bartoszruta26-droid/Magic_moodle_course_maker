# 12.1. Realizacja prośby a odpowiedź na wcześniejszą wiadomość

**Cel:** w zapisie przekazania informacji odróżnisz prośbę, którą wiadomość wykonuje, od wcześniejszej wiadomości, na którą odpowiada. Przykłady dotyczą wyłącznie fikcyjnej organizacji zajęć.

## Teoria

Jedna wiadomość może jednocześnie wykonywać wcześniej zapisaną prośbę i odpowiadać na pytanie w korespondencji. To dwie różne relacje. W standardzie HL7 FHIR R5:
 
- `Communication.basedOn` wskazuje prośbę, zlecenie lub plan, który ta wiadomość realizuje w całości lub części, np. rekord `CommunicationRequest`.
- `Communication.inResponseTo` wskazuje wcześniejszy rekord `Communication`, na który ta wiadomość jest odpowiedzią.

Nie dobieraj odnośnika tylko dlatego, że rekord pojawił się wcześniej lub dotyczy tego samego tematu. Te pola nie potwierdzają, że odbiorca przeczytał wiadomość albo wykonał dalszą pracę.

## Rozwiązany przykład

W fikcyjnej poradni ćwiczeniowej rekord **P1** prosi o przekazanie numeru sali koordynatorowi. Wiadomość **W1** pyta: „W której sali odbędzie się spotkanie?”. Wiadomość **W2** podaje „Sala 7” i została wysłana jako odpowiedź na W1, spełniając prośbę P1.

Dla **W2** zapisz `basedOn → P1` i `inResponseTo → W1`. Pierwszy odnośnik mówi, po co przekazano informację; drugi wiąże odpowiedź z pytaniem. Nie wynika z nich, że koordynator zapoznał się z wiadomością.

## Samodzielna praktyka

- **P2** prosi o wysłanie mapki dojścia. **W3** to pierwsza wysłana wiadomość z mapką; nie odpowiada na żadną wcześniejszą wiadomość.
- **W4** pyta o numer wejścia. **W5** bezpośrednio odpowiada na W4, ale nie realizuje żadnej odrębnie zapisanej prośby lub planu.
- **W6** ma taki sam temat co W4, ale nie wiadomo, czy jest odpowiedzią ani czy realizuje jakąkolwiek prośbę.

Wskaż uzasadnione odnośniki dla W3, W5 i W6.

### Odpowiedź i uzasadnienie

- **W3:** `basedOn → P2`. Nie ma wcześniejszej wiadomości, na którą W3 odpowiada.
- **W5:** `inResponseTo → W4`. Samo pytanie w udokumentowanej wiadomości nie jest tu odrębnym zleceniem.
- **W6:** nie uzupełniaj żadnego z tych odnośników na podstawie wspólnego tematu. Zapisz, że relacja nie została potwierdzona, zamiast uznawać ją za nieistniejącą.

Źródło: [HL7 FHIR R5, szczegółowe definicje pól Communication](https://hl7.org/fhir/R5/communication-definitions.html#Communication.basedOn).

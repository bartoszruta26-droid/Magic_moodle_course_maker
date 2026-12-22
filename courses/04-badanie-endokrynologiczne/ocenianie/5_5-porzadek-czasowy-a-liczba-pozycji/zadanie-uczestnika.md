# 5.5. Pozycja, plan i odstęp w metadanych MR (8 pkt)

**Cel:** posortuj fikcyjne rekordy czasowo, rozróżnij liczbę zapisanych obrazów od liczby planowanych pozycji i nie wyprowadzaj czasu z indeksu.

**Teoria.** W klasycznym module MR Image Temporal Position Identifier (0020,0100) opisuje kolejność czasową obrazu, Number of Temporal Positions (0020,0105) liczbę przewidzianych pozycji, a Temporal Resolution (0020,0110) odstęp między obrazami zbioru dynamicznego lub czynnościowego. Są to pola typu 3: mogą nie występować. [DICOM PS3.3, tabela C.8-4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html).

**Przykład rozwiązany.** W szkicu eksportu są dwa obrazy z pozycji 1 i dwa z pozycji 2, po jednym dla każdej z dwóch warstw. To cztery obrazy, lecz dwie różne pozycje w szkicu. Jeśli plan przewidywał trzy pozycje, z braku trzeciej w tym szkicu nie wynika, że jej nie zarejestrowano.

**Ćwiczenie.** To cały fikcyjny wyciąg metadanych, nie pełna akwizycja. Nazwy plików nie kodują czasu. Każdy rekord podaje liczbę przewidzianych pozycji równą 4. Pole Temporal Resolution nie występuje w żadnym rekordzie.

| Plik | Warstwa | Temporal Position Identifier |
|---|---|---:|
| A | górna | 3 |
| B | dolna | 1 |
| C | górna | 1 |
| D | dolna | 3 |

1. Uporządkuj pliki według pozycji i pogrupuj te z równą pozycją. Podaj liczbę obrazów i osobno liczbę reprezentowanych pozycji. (3 pkt)
2. Podaj, co mówi plan i których pozycji brakuje w wyciągu przy założonej numeracji 1–4. Czy wyciąg rozstrzyga, że ich nie uzyskano? (3 pkt)
3. Oceń zdania „A powstał w trzeciej sekundzie” i „pomiędzy C i A upłynęły 2 sekundy”. Zapisz krótki poprawny opis do protokołu. (2 pkt)

Nie interpretuj obrazu, stanu pacjenta ani przyczyny braku rekordów.

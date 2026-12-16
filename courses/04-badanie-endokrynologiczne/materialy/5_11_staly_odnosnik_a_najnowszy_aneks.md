# 5.11. Odnośnik do stałej wersji a odnośnik do najnowszego aneksu

**Cel:** w fikcyjnej dokumentacji badania obrazowego sprawdzić, czy późniejsze otwarcie odnośnika odtwarza wersję dokumentu, której dotyczył wcześniejszy wpis. Rano dostępna była wersja A9 v3, a po południu dodano v4. W tym modelu odnośnik „A9 / najnowsza” zawsze pokazuje aktualną wersję.

| Ślad w rejestrze | Co można odtworzyć |
| --- | --- |
| Poranny wpis wskazuje bezpośrednio A9 v3. Po południu otwieramy ten sam odnośnik. | Odnośnik nadal wskazuje v3, o ile archiwum tej wersji jest dostępne. Nie zamieniaj go na v4. |
| Poranny wpis zawiera „A9 / najnowsza”, ale nie zachowano numeru wersji ani potwierdzenia otwarcia. Po południu odnośnik pokazuje v4. | Potwierdzono aktualną zawartość odnośnika, nie wersję przeczytaną rano. Dzisiejszy odczyt nie jest dowodem wcześniejszego odczytu. |
| Odnośnik jest dynamiczny, ale poranny dziennik osobno odnotował „otwarto A9 v3 o 08:40”. | Można przypisać poranne otwarcie do v3, a obecny podgląd do v4. Sam wpis o otwarciu nie potwierdza weryfikacji treści. |

**Klucz (3 punkty):** po 1 punkcie za odróżnienie stałego odsyłacza, bieżącej zawartości i udokumentowanego wcześniejszego otwarcia. Jeżeli treść starej wersji jest potrzebna, odszukaj właściwą pozycję historii, zamiast uznawać wersję bieżącą za identyczną.

Odniesienie techniczne: [HL7 FHIR R4: odwołania do wersji](https://hl7.org/fhir/R4/references.html). A9 i zachowanie odnośnika „najnowsza” to założenia fikcyjnego systemu, nie instrukcja dla rzeczywistej dokumentacji.

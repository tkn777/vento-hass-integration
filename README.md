# vento-hass-integration

Integration for Blauberg Ventos

Lokale Python-Integration für den ursprünglichen VENTO Expert W mit
`mobile`-Anfragen und `master`-Antworten auf UDP-Port 4000.
Ein Eintrag in Home Assistant entspricht einer Master-Anlage und ihrer Gruppe.
Drei einzeln ansprechbare Master lassen sich als drei Einträge konfigurieren.
Bei einem Master mit zwei gekoppelten Anlagen wird nur der Master eingetragen.
Er steuert den Verbund. Den Online-Status der gekoppelten Anlagen stellt die
Integration anhand der vom Master gemeldeten Plätze dar.

## Installation im Container

1. Den Ordner `custom_components/blauberg_vento_expert` aus diesem Paket in
   das Home-Assistant-Volume nach `/config/custom_components/` kopieren. Der
   Container muss anschließend `/config/custom_components/blauberg_vento_expert/manifest.json`
   sehen.
2. Home Assistant mit `docker restart homeassistant` neu starten.
3. Unter **Einstellungen → Geräte & Dienste → Integration hinzufügen** nach
   **Blauberg VENTO Expert** suchen. Namen und aktuelle IPv4-Adresse eines
   Masters eintragen. Im Menü des Eintrags kannst du die Adresse später
   unter **Neu konfigurieren** ändern. Die registrierten Entitäts-IDs
   bleiben beim Adresswechsel erhalten.
4. Bei mehreren Mastern den Vorgang für jede weitere Adresse wiederholen.
   Home Assistant muss die jeweiligen IP-Adressen über UDP-Port 4000
   erreichen. Bei einer VLAN-Firewall erlaubst du Verbindungen vom
   Home-Assistant-Host zu diesen Adressen, einschließlich der Antworten.

Für drei Master mit den Namen `VENTO 1`, `VENTO 2` und `VENTO 3`
enthält `dashboard-vento.yaml` ein vollständiges separates Dashboard mit
einem Abschnitt pro Master. Lege dafür ein leeres Dashboard an und füge die
Datei im Rohkonfigurationseditor ein. Bei anderen Namen, schon belegten
Entitäts-IDs oder weniger als drei unabhängigen Mastern passe die Zeilen mit
den Entitäts-IDs und die Abschnitte entsprechend an. Du kannst einen Abschnitt
auch in ein bestehendes Dashboard kopieren.

## Funktionen

| Bereich | Anzeigen und einstellen |
| --- | --- |
| Betrieb | Ein/Aus, drei Stufen, manueller Wert 22–255, Lüftung, Wärmerückgewinnung und Zuluft |
| Timer | Normal-, Nacht- und Partybetrieb, Restzeit, Nacht- und Partydauer sowie Boost-Nachlauf |
| Sensoren | Luftfeuchtigkeit, Feuchteschwelle, Relais- und 0–10-V-Eingang, 0–10-V-Signal und seine Schwelle |
| Status | Boost, Sensor-Auslösung, Störung, Filterwartung und Filteranzeige zurücksetzen |
| Anlagenverbund | Vom Master gemeldete IP, Anzahl und Plätze online gemeldeter Verbundgeräte |
| Cloud | Freigabe am Gerät anzeigen und ändern. Home Assistant kommuniziert lokal. |

Die Integration zeigt Werte als nicht verfügbar an, wenn das Gerät sie nicht
meldet. WLAN-Einrichtung, Kopplung der Anlagen und Firmwarepflege fallen
außerhalb der dokumentierten UDP-Kommandos dieser Gerätegeneration.
Die V.2-Spezifikation mit binärem Paketkopf ist ein anderes Protokoll und wird
von dieser Integration nicht verwendet.

## Timer-Format

Die Herstellerbeispiele kodieren die Dauer in drei Bytes, höchstwertiges
Byte zuerst. Der bereitgestellte C++-Logger liest mehrbyteige Zahlen in der
umgekehrten Reihenfolge. Die Integration erkennt im Modus **Auto** die
Reihenfolge, sobald die empfangenen Sekundenwerte nur in einer Reihenfolge
im dokumentierten Bereich liegen. Solange die Antwort keine eindeutige
Wahl erlaubt, bleiben die Timer-Bedienelemente für Dauern gesperrt.
Unter **Neu konfigurieren** lässt sich die Reihenfolge explizit setzen.
Vergleiche angezeigte Zeiten vor dem ersten Schreiben mit der App.

Schaltbefehle lesen den aktuellen Zustand vor dem Umschalten. Sie werden bei
ausbleibender Bestätigung nicht automatisch wiederholt. Nach einer Änderung
fragt die Integration den Zustand erneut ab und meldet eine Abweichung.

[Blauberg Smart-Home-Spezifikation für den älteren VENTO Expert W](https://www.nrjbox.se/document/blauberg/smart.home.pdf)

[Changelog](CHANGELOG.md) · [Beiträge](CONTRIBUTION.md) · [Sicherheit](SECURITY.md)

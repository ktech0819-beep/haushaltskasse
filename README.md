# Haushaltskasse

Eine eigenständige Web-App zur Erfassung monatlicher Einnahmen und Ausgaben – eine einzige HTML-Datei, kein Server, keine Installation, keine externen Abhängigkeiten.

## Starten

Die Datei `index.html` einfach im Browser öffnen (Doppelklick genügt).

## Funktionen

- **Einträge erfassen**: Datum, Art (Ausgabe/Einnahme), Kategorie, Betrag, optionale Notiz
- **Vordefinierte Haushaltskategorien**: Miete, Strom, Wasser, Internet/Handy, Versicherung, Lebensmittel, Mobilität, Streaming, Sonstiges – sowie Gehalt und Sonstige Einnahmen
- **Jahresübersicht**: Kategorien × 12 Monate mit Summen je Monat, je Kategorie und Saldo
- **Monatlicher Verlauf** als Balkendiagramm (Einnahmen vs. Ausgaben)
- **Kennzahlen**: Jahreseinnahmen, Jahresausgaben, Saldo, Ø monatliche Ausgaben
- **Excel/CSV-Export** der Jahresübersicht und Einträge (Semikolon-getrennt, Excel-kompatibel)
- **Sicherung & Wiederherstellung** als JSON-Datei (umzugsfähig zwischen Geräten/Browsern)
- **Bearbeiten & Löschen** bestehender Einträge

## Datenspeicherung

Alle Daten bleiben lokal im Browser (`localStorage`). Es werden keine Daten an Server übertragen. Für Wechsel auf ein anderes Gerät vorher die JSON-Sicherung exportieren und dort wiederherstellen.

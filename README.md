# Haushaltskasse

Eine eigenständige Web-App zur Erfassung monatlicher Einnahmen und Ausgaben – eine einzige HTML-Datei, kein Server, keine Installation, keine externen Abhängigkeiten.

## Starten

### Per Python (empfohlen)

```bash
python haushaltskasse.py start     # Server im Hintergrund starten + Browser öffnet sich
python haushaltskasse.py stop      # Server beenden
python haushaltskasse.py status    # Status prüfen
python haushaltskasse.py run       # Server im Vordergrund (Strg+C beendet)
```

Optionen:
- `--port PORT` – anderer Port (Standard: 8765)
- `--no-browser` – beim `start` keinen Browser öffnen

Der Server lauscht nur auf `127.0.0.1` (lokal), es wird nur eine Standard-Python-Installation ohne Zusatzpakete benötigt.

### Direkt im Browser

Alternativ genügt ein Doppelklick auf `index.html`.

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

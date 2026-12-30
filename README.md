# EmbyHA – Emby for Home Assistant

Independent Emby-only port of [JellyHA](https://github.com/zupancicmarko/JellyHA),
based on the supplied 1.9.0 snapshot at commit
`c921be9dc652b821e159349ea623761f27259f85`.
Original author: zupancicmarko. MIT license retained in [LICENSE](LICENSE).
This is an unofficial port, not an Emby LLC product and not a release by the upstream author.

## Installation (Deutsch)

1. Die ZIP-Datei entpacken und den gesamten Ordner
   `custom_components/embyha` nach `/config/custom_components/embyha` kopieren.
   Die Ordner `www`, `static`, `translations` und `brand` müssen mitkopiert werden.
2. Home Assistant **neu starten**.
3. **Einstellungen → Geräte & Dienste → Integration hinzufügen → EmbyHA**.
4. Den Emby-Server eintragen, z. B. `http://192.168.1.50:8096`.
   Auch `http://192.168.1.50:8096/emby` oder HTTPS über einen Reverse Proxy wird normalisiert.
5. Mit API-Schlüssel oder Benutzername/Passwort anmelden. Für die vollständigen
   Bibliotheks- und Gerätefunktionen einen eigenen Emby-API-Schlüssel für die Integration verwenden.
6. Benutzer, Bibliotheken und gewünschte Client-Geräte im Einrichtungsdialog auswählen.

API-Schlüssel: im Emby-Server-Dashboard unter **Erweitert → Sicherheit → API-Schlüssel**
einen neuen Schlüssel erstellen. Nicht in YAML oder öffentliche GitHub-Dateien eintragen.
Bei lokalen Verbindungen ohne TLS werden die Anmeldedaten nicht transportverschlüsselt;
für externe Verbindungen HTTPS verwenden.

Die Karten werden von der Integration automatisch registriert. Die YAML-Referenzen
haben einen eigenen Namensraum, sodass die ursprüngliche JellyHA-Installation nicht
überschrieben wird.

### Karten

```yaml
type: custom:embyha-library-card
entity: sensor.embyha_library
title: Emby Bibliothek
```

```yaml
type: custom:embyha-now-playing-card
entity: media_player.embyha_admin
```

Die Entity-IDs sind Beispiele; in HA die tatsächlich erzeugten Entity-IDs auswählen.
Alle Karteneinstellungen, Entitäten, Ereignisse und Service-Schemata basieren auf dem
Original. Die Referenzen sind auf `embyha` umgestellt.

## Funktionsumfang und Status

- Bibliothekskarte (Grid, List, Featured, Carousel), Detaildialog, Wiedergabe- und
  Now-Playing-Karte mit visuellen Editoren.
- Home Assistant Media Browser, Filme, Serien, Musik, Fotos, Playlists, Sammlungen
  und Live TV; native Client-Steuerung, Browser-Streaming und Chromecast.
- Benutzer- und Geräte-Mediaplayer, Sensoren, Aktionen, Automationen und Blueprints.
- API-Key- und Benutzer-Authentifizierung, Emby REST-Prefix, Emby-Bibliotheks-
  und Detailendpunkte, Favoriten, Gesehen-Status, numerische Medien-IDs,
  WebSocket-Session-Updates, Emby-Weblinks und native Intro-/Credits-Marker.
- Sicherheitsmechanismen aus dem Original (signierte Proxy-URLs, Pfadvalidierung,
  keine API-Schlüssel im Dashboard-Kartencode) wurden beibehalten.

**Einschränkungen:** Der Port ist eine erste Testversion. Ein erster Live-Test durch den
Repository-Inhaber war erfolgreich. Eine vollständige, unabhängige Funktionsprüfung
mit allen Emby-Clients und Home-Assistant-Versionen steht noch aus.
Die physischen Speicherplatzsensoren (frei, Prozent und Bibliotheksspeicher) bleiben
vorhanden, können aber ohne entsprechendes Emby-Server-API-Gegenstück keine
Werte liefern. Sie zeigen deshalb unbekannt statt 0 oder falschen Werten.
Intro/Outro/Commercial-Skip setzt passende native Marker bzw. Kapitel voraus.
Wiedergabe, Transcoding, Live TV und weitere Funktionen können Emby Premiere
und kompatible Clients voraussetzen. Bei nicht dokumentierten optionalen
Emby-API-Parametern kann sich das Verhalten vom Original unterscheiden.
Exakte Funktionsgleichheit ist daher **noch nicht bestätigt**.

Ziel ist Emby Server, nicht Jellyfin. Ein explizit anderes Serverprodukt wird bei
der Verbindung abgelehnt; bei älteren öffentlichen Antworten ohne Produktkennung
wird die Emby-typische 4.x-/5.x-Version geprüft.

## Dokumentation

- [Karteneinstellungen](docs/cards.md)
- [Entitäten](docs/entities.md)
- [Dienste](docs/services.md)
- [Blueprints](docs/blueprints.md)
- [Beispiele](examples/README.md)
- [Troubleshooting](docs/troubleshooting.md)

Die langen Funktionsreferenzen und Screenshots wurden aus dem Upstream übernommen
und hinsichtlich des Namensraums angepasst. Sie sind keine Live-Emby-Testbelege.
Die ursprünglichen Release Notes liegen in `UPSTREAM_CHANGELOG.md` und die
ursprüngliche README in `UPSTREAM_README.md`.

## Testen und Entwickeln

- `python tests/test_emby_adapter_offline.py` – 12 isolierte REST-/Marker-/ID-/Session-Tests
  mit simulierten Antworten (keine echten Zugangsdaten).
- `python -m compileall -q custom_components` – Python-Syntax.
- `node --check custom_components/embyha/www/embyha-cards.js` – JavaScript-Syntax.
- Vollständige ursprüngliche Tests: Python-Dependencies wie `voluptuous` installieren,
  dann `python -m unittest discover -s tests -p 'test_*.py'`.
- Frontend neu bauen: `npm ci && npm run build`; Test: `npx vitest run`.

Die mitgelieferte JavaScript-Datei wurde aus dem vorhandenen Build angepasst, da
keine npm-Pakete verfügbar waren. Der TypeScript-Quellcode liegt ebenfalls bei.
Ein frischer Frontend-Build und Live-Abnahmetest werden vor dem ersten stabilen
Release empfohlen.

## GitHub und HACS

Für HACS den Fork [Stefan765/EmbyHA](https://github.com/Stefan765/EmbyHA) als
benutzerdefiniertes Repository der Kategorie **Integration** hinzufügen, sobald
alle Emby-Dateien dort veröffentlicht sind. Anschließend EmbyHA installieren und
Home Assistant neu starten. Die Integration kann auch manuell installiert werden.
Eine offizielle Aufnahme in den HACS-Katalog ist damit nicht verbunden.

## API references

- [Emby REST API](https://dev.emby.media/reference/RestAPI/)
- [API key auth](https://dev.emby.media/doc/restapi/API-Key-Authentication.html)
- [Remote control](https://dev.emby.media/doc/restapi/Remote-Control.html)
- [WebSocket](https://dev.emby.media/doc/restapi/Web-Socket.html)
- [User library endpoints](https://dev.emby.media/reference/RestAPI/UserLibraryService.html)
- [HLS streaming](https://dev.emby.media/doc/restapi/Http-Live-Streaming.html)

# AppDb – Hinweise für Claude

Verzeichnis der startbaren Programme für AmigaOS: ein Commodity, das `.desktop`-Dateien aus
`SYS:S/Applications` liest und die fertige Liste an andere Programme gibt. Dazu `AppDbEditor`
(ReAction), `AppRun` und `AppScan` (Shell). Cross-kompiliert mit bebbos amiga-gcc. Überblick in `README.de.md`.

Gemeinsame Regeln aller Amiga-Projekte kommen aus dem Submodule `amiga-devkit`:

@amiga-devkit/docs/Amiga-Regeln.md

Regeln für Dokumentationskommentare (Doxygen, `make docs`):

@amiga-devkit/docs/Dokumentation.md

Vor Änderungen am Editor `amiga-devkit/docs/ReAction-Styleguide.md` lesen.

## Aufbau

| Datei | Inhalt |
|---|---|
| `include/` | öffentliche Schnittstelle: `applist.h` (Daten, portabel), `appdb.h` (Funktionen und Protokoll), `appdb_rexx.h` (Befehle des ARexx-Ports, nur Beschreibung und Portname) |
| `client/appdb_client.c` | Client-Modul zum Einbinden in andere Programme; `client/example/AppList.c` ist das Beispiel dazu, `AppMenu.rexx` das für den ARexx-Port |
| `docs/guide/AppDb.en.md`, `AppDb.de.md` | Handbuch für Anwender, `make` macht daraus `bin/AppDb.guide` mit Sprachwahl |
| `docs/DesktopEntries.md` | Beschreibung des Formats der Desktop-Dateien (englisch), unabhängig von AppDb. Ändert sich der Parser oder die Art des Starts, auch hier |
| `common/locale.c/.h` | Kataloge, `S()`; je Programm einmal übersetzt (`CATALOG_NAME`, eigenes `messages.h`). BenchBar hat eine eigene Kopie, Fehler darin in beiden beheben |
| `src/desktop.c/.h` | portabel: Parser der Desktop-Dateien, `Exec` → AmigaDOS-Befehlszeile |
| `src/packlist.c/.h` | portabel: Liste sortieren und in einen Speicherblock packen |
| `src/scan.c`, `launch.c`, `main.c` | Verzeichnis lesen, Programme starten (eigener Prozess), Commodity |
| `src/rexx.c/.h` | ARexx-Port `APPDB` |
| `src/quick.c/.h` | Schnellstart ändern (`appdb_quick()`): schreibt die Plätze in die Desktop-Dateien |
| `src/deskfile.c/.h` | portabel: einzelne Schlüssel einer Desktop-Datei ändern, alles andere darin bleibt |
| `src/deskio.c/.h` | Desktop-Datei als Text lesen und sicher schreiben |
| `src/deskprog.c/.h` | Programme, für die Desktop-Dateien entstehen: Art der Datei, vorhandener Eintrag, neuer Dateiname, Schreiben, Schublade (Editor, AppRun und AppScan) |
| `src/progscan.c/.h` | Suche nach bekannten Programmen für AppScan und den Editor (Reihenfolge und Listen im Header) |
| `src/known.c/.h` | portabel: Zeilen der Liste `KnownPrograms` (Format im Header); der Host-Test prüft auch die mitgelieferte Liste |
| `editor/` | `AppDbEditor`: `entries.c` (Liste der Dateien), `editwin.c` (Dialog), `search.c` (Suche nach Programmen), `drops.c` (abgelegte Icons), `ui.c` (Gadgets), `about.c` (Über-Fenster, Zeichencode wie in BenchBarPrefs), `main.c` (Hauptfenster, Menü) |
| `shell/main.c`, `lookup.c/.h` | `AppRun`: Programme auflisten und starten, Einträge anlegen und löschen (`REGISTER`, `UNREGISTER`, ohne AppDb); Suche nach Name und Kategorie (portabel) |
| `appscan/main.c`, `KnownPrograms` | `AppScan`: trägt gefundene Programme ein; mitgelieferte Liste |
| `examples/*.desktop` | Standardumfang: Programme von AmigaOS 3.2 mit eigenem Icon und Fenster, ohne Commodities. `make` kopiert sie nach `bin/Applications/` |
| `package/` | Aminet-Readme und Installer (ISO-8859-1), im Kopf von `Install` die Orte und warum es keine Wahl gibt; `Startup` ist das Projekt für `WBStartup` dazu |
| `tools/icons.py`, `tools/mkdist.py` | Motive der Programm-Icons (`make icons`, dieselben in BenchBar), Aminet-Archiv (`make dist`) |
| `test/*.c` | Host-Tests (ASan/UBSan) der portablen Module |

## Regeln

- **Schnittstelle (`include/`):** Übersetzte Programme müssen mit jedem späteren AppDb laufen. Felder und Befehle
  nie entfernen, verschieben oder umdeuten, neue nur am Ende von `AppEntry`, `AppList`, `AppDbMessage` und
  `enum AppDbCommand`; dabei `APPDB_VERSION` erhöhen und im Kommentar nennen, seit welcher Version es sie gibt.
- AppDb, AppRun und AppScan werden immer nach `C:` installiert, auch von anderen Paketen, und nie über eine neuere
  Version: Programme suchen AppDb zuerst neben sich, mehrere Kopien würden durcheinandergeraten.
- Eine `AppList` wird nie geändert, nur durch eine neue ersetzt; Zähler der Benutzer im Block davor.
- AppDb hängt von keinem anderen Projekt ab, nur vom Devkit. BenchBar benutzt davon nur `include/` und `client/`
  und baut es mit eigenen Pfaden: `B`, `O` und `DEVKIT` müssen von außen setzbar bleiben.
- `desktop.c`, `packlist.c`, `deskfile.c`, `known.c` und `lookup.c` bleiben reines ANSI-C ohne Amiga-Header.
- AppDb soll auch mit AmigaOS 3.9 laufen (Entscheidung des Benutzers, nicht getestet; das wird auch so gesagt):
  keine Funktionen oder Attribute benutzen, die neuer als V45 sind, etwa `SNPrintf()` (stattdessen `ui_format()` im Editor) oder `WINDOW_NewMenu` (beide V47). Die Versionen stehen im NDK in den
  Dateien `SFD/*.sfd` (`==version`) und in den Headern. 3.5 und 3.1 werden nicht unterstützt. Unter 3.1 wäre ClassAct, der
  Vorläufer von ReAction, für den Editor denkbar; dafür müssten die Unterschiede sehr genau geprüft werden.
- Keine Intuition-Funktionen patchen (Entscheidung des Benutzers).
- `UtilityBase` nie selbst definieren (Ausnahme von der Regel „Basen mit `= NULL`“): libnix multipliziert und
  dividiert auf dem 68000 über die utility.library und öffnet sie im Startcode. Eine eigene Basis verdeckt
  das, und das Programm stürzt bei der ersten Multiplikation ab.
- Alles, was ein Programm sucht (andere Programme, Kataloge, Listen), zuerst in seiner eigenen Schublade suchen.
- AppDb verzeichnet, was ein Anwender startet, und wie es in Menüs erscheint. Es ist **kein** Paketmanager und keine Datenbank
  der installierten Software (Vorgabe des Benutzers): in Texten nicht „installierte Programme“ schreiben, keine Einträge für
  Systemkomponenten ohne sichtbares Programm, keine Felder für Versionen, Dateien oder Abhängigkeiten.
- In Texten für Anwender nur „AmigaOS“ schreiben; die Version nennen nur die Anforderungen (Wunsch des Benutzers).
- Kein sichtbarer Text fest im Code (Ausnahme: Beispiele): `catalogs/AppDb.cd`, `editor/catalogs/AppDbEditor.cd`,
  `shell/catalogs/AppRun.cd`, `appscan/catalogs/AppScan.cd`, dazu die `.ct`-Dateien; `messages.h` wird erzeugt.
  Die Kategorien (`MSG_CAT_...`) stehen im Editor in der Reihenfolge von `enum MainCategory`.
- Namen, die der Anwender sieht, mit `natsort.h` aus dem Devkit sortieren.
- Für Anwender sichtbare Änderungen stehen im Handbuch, immer in beiden Sprachen und mit derselben Struktur (`make` prüft
  Struktur und Verweise).
- Die READMEs bleiben kurz und in beiden Sprachen gleich aufgebaut.

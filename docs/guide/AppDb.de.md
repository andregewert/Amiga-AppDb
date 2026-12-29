# AppDb

AppDb ist ein Verzeichnis der startbaren Programme unter AmigaOS 3.2: wie sie heißen, wie man sie startet und wie sie in Menüs erscheinen.

Jedes Programm, das andere startet, braucht eine Liste davon: ein Startmenü, ein Dock, ein Dateimanager. AppDb ist der Versuch, ein **einheitliches** Verzeichnis für alle diese Programme bereitzustellen. Es besteht aus kleinen Textdateien, eine je Programm. Sie können es selbst bearbeiten (mit einem grafischen Programm, mit Shell-Befehlen oder im Texteditor), und Anwendungen können ihre eigenen Einträge anlegen.

Dies ist das Handbuch. Wer AppDb gerade installiert hat, beginnt mit [Erste Schritte](#erste-schritte).

## Überblick

| Programm | Aufgabe |
|---|---|
| AppDb | ein Commodity: liest die Einträge, bemerkt Änderungen und gibt die fertige Liste an andere Programme |
| AppDbEditor | legt Einträge an, ändert und löscht sie, siehe [AppDbEditor](#appdbeditor) |
| AppRun | Shell-Befehl: startet Programme, legt Einträge an und löscht sie, siehe [AppRun](#apprun) |
| AppScan | Shell-Befehl: durchsucht Schubladen nach bekannten Programmen, siehe [AppScan](#appscan) |

AppDb selbst hat kein Fenster und kein Menü. Zu sehen ist die Liste in den Programmen, die es benutzen, zum Beispiel in BenchBar, einer Taskleiste mit Startmenü (https://github.com/andregewert/Amiga-BenchBar). Mit AppRun ist AppDb aber auch allein nützlich: Es startet jedes Programm über seinen Namen, egal wo es liegt.

## Was AppDb nicht ist

AppDb ist **kein Paketmanager** und keine Datenbank der installierten Software. Es ersetzt ein Programm wie Hangar nicht und will das auch nicht:

- Verzeichnet sind nur Programme, die ein Anwender startet. Bibliotheken, Datatypes, Treiber, Schriften und andere Teile des Systems gehören nicht hinein.
- AppDb weiß nicht, welche Dateien und welche Version zu einem Programm gehören oder was es sonst noch braucht.
- Es installiert, aktualisiert und entfernt nichts. Wer einen Eintrag löscht, löscht nicht das Programm, und ein Programm ohne Eintrag kann trotzdem installiert sein.

Beides ergänzt sich aber gut: Ein Paketmanager kann **zusätzlich** zu seiner eigenen Datenbank Einträge für AppDb anlegen, siehe [Für Paketmanager](#für-paketmanager).

## Installation

Voraussetzung ist AmigaOS 3.2. Mit AmigaOS 3.9 sollte AppDb auch laufen, getestet ist das nicht; über Berichte freue ich mich.

Starten Sie das Skript `Install`. Es stellt einige Fragen und zeigt, was wohin kommt, bevor etwas kopiert wird. Am Ende bietet es an, Ihre Schubladen nach bekannten Programmen zu durchsuchen und sie einzutragen.

| Teil | Ort |
|---|---|
| AppDb, AppRun, AppScan | `C:` |
| KnownPrograms | `S:` |
| AppDbEditor | `SYS:Tools` |
| Kataloge | `LOCALE:Catalogs` |
| Dieses Handbuch | `LOCALE:Help` |
| Einträge der Programme | `SYS:S/Applications` |
| Icon für den automatischen Start, auf Wunsch | `SYS:WBStartup` |

Diese Orte sind fest, denn alle Programme sollen dasselbe AppDb benutzen. Auch BenchBar installiert AppDb dorthin. Eine neuere Version wird dabei nie durch eine ältere ersetzt. Bei einer neuen Version bleiben vorhandene Einträge erhalten.

### Starten und beenden

Viele Programme, die AppDb brauchen, starten es selbst, zum Beispiel BenchBar und AppRun. Für ARexx-Skripte und alle anderen läuft es am besten schon ab dem Start der Workbench. Dafür legt der Installer auf Wunsch ein Icon nach `SYS:WBStartup`, dessen Standardprogramm `C:AppDb` ist. Ziehen Sie es heraus, wenn Sie den automatischen Start nicht mehr möchten.

Von Hand startet es in der Shell:

```
Run >NIL: AppDb
```

AppDb läuft nur einmal; ein zweiter Start endet ohne Meldung. Beenden lässt es sich mit Exchange oder mit `AppDb QUIT`. Alle Optionen stehen unter [Der Befehl AppDb](#der-befehl-appdb).

### Erste Schritte

AppDb bringt bereits Einträge für alle relevanten Programme von AmigaOS 3.2 mit.
Mit den folgenden Shell-Befehlen werden weitere Programme hinzugefügt, hier von `Work:`

```
AppScan Work: LIST
AppScan Work:
AppRun LIST
AppRun MultiView
```

- Die erste Zeile zeigt, welche bekannten Programme gefunden werden, die zweite trägt sie ein.
- Die dritte listet alle Programme auf, die vierte startet eines davon.
- Was AppScan nicht kennt, ziehen Sie als Icon in das Fenster von [AppDbEditor](#appdbeditor).

## AppDbEditor

AppDbEditor zeigt alle Einträge als Baum der Kategorien. In den Menüs heißt er „Programme“ und steht bei den Voreinstellungen. So kommt ein Programm dazu:

- Ziehen Sie das Icon eines Programms von der Workbench auf das Fenster, oder wählen Sie „Hinzufügen...“.
- Name und Kategorie angeben, fertig. Alle Programme, die AppDb benutzen, erfahren es sofort.

Auch Icons von Projekten gehen, die Workbench öffnet sie mit ihrem Standardprogramm. Ein Icon, das auf die Zeile „Icon“ des Dialogs gezogen wird, wird zum Bild des Eintrags.

| Feld | Bedeutung |
|---|---|
| Name | der Name in den Menüs |
| Befehl | das Programm mit seinen Argumenten; Pfade mit Leerzeichen in Anführungszeichen |
| Icon | ein anderes Bild als das des Programms: ein Icon oder ein Bild, für das es einen Datatype gibt |
| Kategorie | das Untermenü |
| Start | wie per Icon oder als Befehl; „Automatisch“ ist meistens richtig |
| In einem Konsolenfenster | für Programme, die etwas ausgeben |
| Im Menü zeigen | ohne Häkchen bleibt der Eintrag bekannt, steht aber in keinem Menü |
| Im Schnellstart zeigen | für Programme mit einem Schnellstart, zum Beispiel ein Icon in der Leiste von BenchBar |

In der Spalte „Hinweis“ steht, warum ein Eintrag in keinem Menü erscheint: versteckt, nicht installiert oder fehlerhaft. „Löschen...“ entfernt nur den Eintrag, nicht das Programm.

`AppDbEditor <Pfad>` bearbeitet eine andere Schublade als `SYS:S/Applications`. Die Einträge sind einfache Textdateien, siehe [Desktop-Dateien](#desktop-dateien).

### Programme suchen lassen

„Programme suchen...“ im AppDbEditor durchsucht eine Schublade oder ein Laufwerk samt allen Schubladen darin nach bekannten Programmen, die noch keinen Eintrag haben. Eingetragen wird, was ein Häkchen hat. Dasselbe leistet der Shell-Befehl [AppScan](#appscan); beide benutzen die Liste [KnownPrograms](#knownprograms).

## Befehle für die Shell

AppRun und AppScan melden Rückgabecodes: 0 bei Erfolg, 5 für „nichts getan“, 10 bei einem Fehler.

### AppRun

Startet Programme über ihren Namen und legt Einträge an oder löscht sie. AppDb wird bei Bedarf gestartet, mit `NOSTART` nicht.

| Befehl | Wirkung |
|---|---|
| `AppRun <Name>` | startet ein Programm; der Name ist der der Desktop-Datei ohne `.desktop` oder der angezeigte |
| `AppRun LIST` | listet alle Programme auf: Name der Datei und angezeigter Name |
| `AppRun LIST CATEGORY Graphics` | nur eine Kategorie |
| `AppRun LIST FULL` | mit Programmdatei, Kategorien und Kommentar |
| `AppRun REGISTER <Pfad>` | nimmt ein Programm oder ein Projekt mit Icon in die Liste auf |
| `AppRun REGISTER <Pfad> NAME <Name> CATEGORY <Kategorie>` | dasselbe mit Name und [Kategorie](#kategorien) |
| `AppRun REGISTER <Pfad> REPLACE` | legt einen vorhandenen Eintrag neu an; alles andere in seiner Datei geht verloren |
| `AppRun UNREGISTER <Name>` | löscht einen Eintrag, das Programm selbst bleibt; der Name wie oben oder der Pfad des Programms |
| `AppRun RESCAN` | liest die Desktop-Dateien neu ein |

`REGISTER` ohne `NAME` nimmt den Namen der Datei, ohne `CATEGORY` die Kategorie „Sonstige“. Namen und Pfade mit Leerzeichen stehen in Anführungszeichen.

Der Rückgabecode 5 heißt: Es gibt kein solches Programm oder keinen Eintrag, oder `REGISTER` hat einen Eintrag vorgefunden und nicht angerührt. Passen bei `UNREGISTER` mehrere Einträge, werden sie nur aufgelistet (10).

### AppScan

Durchsucht Schubladen und alle Schubladen darin nach bekannten Programmen mit Icon und trägt die ein, die noch keinen Eintrag haben. Von mehreren Kopien zählt nur die oberste.

| Befehl | Wirkung |
|---|---|
| `AppScan <Schublade> [<Schublade> ...]` | trägt die Programme ein |
| `AppScan <Schublade> LIST` | zeigt nur, was eingetragen würde |
| `AppScan <Schublade> UNKNOWN` | gibt Programme, die weder bekannt noch eingetragen sind, als Zeilen für die Liste aus |
| `AppScan <Schublade> DATABASE <Datei>[,<Datei> ...]` | benutzt diese Listen statt der üblichen |

Der Rückgabecode 5 heißt, dass eine Schublade nicht lesbar war, oder Ctrl-C.

### KnownPrograms

Die Liste der bekannten Programme ist eine Textdatei neben den Programmen oder in `S:`, je Zeile ein Programm: Name der Datei, Kategorie und auf Wunsch ein anderer angezeigter Name.

Eigene Zeilen kommen in `KnownPrograms.user` am selben Ort. Sie haben Vorrang, und Updates rühren sie nicht an.

```
; Kommentar
IBrowse;Internet
PPaint;Graphics;Personal Paint
MUI/MUI;Settings
Demos/#?;-
```

Der Name darf ein AmigaDOS-Muster sein. Schubladen davor müssen ebenfalls passen. `-` steht für Programme, die nie eingetragen werden.

Fehlt ein bekanntes Programm in der mitgelieferten Liste? Schicken Sie mir die Zeile, die `AppScan <Schublade> UNKNOWN` dafür ausgibt, dann kommt es hinein.

### Der Befehl AppDb

Ohne Option startet er das Commodity, die anderen Optionen richten sich an das laufende. `CHECK` geht auch ohne.

| Befehl | Wirkung |
|---|---|
| `Run >NIL: AppDb [DRAWER <Pfad>]` | starten, auf Wunsch mit einer anderen Schublade |
| `AppDb RESCAN` | Dateien neu einlesen, falls das Dateisystem Änderungen nicht meldet |
| `AppDb CHECK` | fehlerhafte Desktop-Dateien auflisten |
| `AppDb QUIT` | beenden |

## Desktop-Dateien

Jeder Eintrag ist eine kleine Textdatei in `SYS:S/Applications` mit der Endung `.desktop`. Das Format ist das des Standards von freedesktop.org, den auch Linux-Desktops benutzen, mit einigen Ergänzungen für den Amiga.

```
[Desktop Entry]
Type=Application
Name=Clock
Name[deutsch]=Uhr
Exec=SYS:Utilities/Clock
Categories=Utility;
```

Die Dateien sind ISO-8859-1, nicht UTF-8. AppDb bemerkt, wenn eine Datei hinzukommt, sich ändert oder gelöscht wird, und meldet es den anderen Programmen sofort. Fehler findet `AppDb CHECK`.

Einträge für die Programme von AmigaOS 3.2 liegen bei. Ist ein Programm nicht installiert, erscheint sein Eintrag nirgends.

### Schlüssel der Desktop-Dateien

`Type`, `Name` und `Exec` sind nötig, alles andere ist freiwillig.

| Schlüssel | Bedeutung |
|---|---|
| `Type` | immer `Application` |
| `Name`, `GenericName`, `Comment` | Name, Art und Beschreibung des Programms; übersetzt mit dem Namen der Sprache wie in Locale: `Name[deutsch]` |
| `Exec` | Programm mit Argumenten; was Leerzeichen enthält, steht in Anführungszeichen |
| `TryExec` | der Eintrag erscheint nur, wenn diese Datei existiert; ohne Anführungszeichen |
| `Icon` | Icon oder Bild, für das es einen Datatype gibt, sonst das Icon des Programms; ohne Laufwerk ab der Schublade der Desktop-Dateien |
| `Categories` | siehe [Kategorien](#kategorien) |
| `MimeType` | Arten von Dateien, die das Programm öffnen kann, etwa `image/png;`; für Dateimanager |
| `Path` | aktuelles Verzeichnis beim Start als Befehl, sonst die Schublade des Programms |
| `Terminal` | `true`: in einem Konsolenfenster starten |
| `NoDisplay` | `true`: nicht in Menüs, aber sonst bekannt |
| `Hidden` | `true`: die Datei ganz übergehen |
| `StartupWMClass` | Name des Prozesses, der die Fenster öffnet, falls er nicht der des Programms ist; damit eine Taskleiste das Icon zum Fenster findet |
| `X-Amiga-WindowTitle` | AmigaDOS-Muster für die Titel der Fenster, wenn der Name nicht hilft |
| `X-Amiga-Launch` | `Workbench`: wie per Doppelklick (Tooltypes, Stack des Icons, ohne Argumente); `Shell`: als Befehl. Ohne Angabe: Workbench, wenn das Programm ein Icon und `Exec` keine Argumente hat |
| `X-Amiga-QuickLaunch` | `true`: im Schnellstart |
| `X-Amiga-QuickLaunchPosition` | Platz dort, ab 1; ohne Angabe hinten |

Alle Einzelheiten stehen in [Desktop entries on AmigaOS](../DesktopEntries.md) (englisch), als AmigaGuide in `DesktopEntries.guide`.

### Kategorien

Eine Datei darf mehrere Kategorien nennen, getrennt durch `;`. Die erste davon, die in dieser Tabelle steht, bestimmt das Untermenü. Ohne eine steht das Programm unter „Sonstige“.

| Kategorie | Untermenü |
|---|---|
| `Utility` | Zubehör |
| `Development` | Entwicklung |
| `Education` | Bildung |
| `Game` | Spiele |
| `Graphics` | Grafik |
| `Network` | Internet |
| `Office` | Büro |
| `Science` | Wissenschaft |
| `AudioVideo` | Multimedia |
| `System` | System |
| `Settings` | Voreinstellungen |

AppRun und die Liste KnownPrograms verstehen auch `Other` und die englischen Namen der Untermenüs, etwa `Internet`.

## ARexx

Der Port von AppDb heißt `APPDB`. `RC` ist 0 bei Erfolg, 5, wenn es das genannte Programm nicht gibt, und 10 bei anderen Fehlern.

| Befehl | Wirkung |
|---|---|
| `LIST` | Namen aller Desktop-Dateien ohne `.desktop` in `RESULT`, je Zeile einer |
| `LIST <Stem>` | setzt `<Stem>COUNT` und ab 0 `ID`, `NAME`, `COMMENT`, `PROGRAM`, `CATEGORIES` und `CATEGORY` (die [Kategorie](#kategorien), die zählt) jedes Programms |
| `LAUNCH <Name>` | startet ein Programm; der Name ist der der Desktop-Datei ohne `.desktop` |
| `RESCAN` | liest die Desktop-Dateien neu ein |
| `VERSION` | Version der Schnittstelle in `RESULT`, zurzeit 1 |
| `QUIT` | beendet AppDb |

```
/* alle Programme */
ADDRESS APPDB
LIST apps.
DO i = 0 TO apps.COUNT - 1
   SAY apps.i.ID '-' apps.i.NAME
END
LAUNCH 'Clock'
```

Ein größeres Beispiel ist `AppMenu.rexx` in der Schublade `Developer/Examples` des Archivs: Es zeigt die Programme einer Kategorie und startet das gewählte.

## Für Entwickler

AppDb ist für andere Programme gemacht. Zwei Dinge sind möglich: Ihr Programm trägt sich bei der Installation ein, oder es benutzt die Liste selbst.

### Das eigene Programm eintragen

In den Menüs steht, was in `SYS:S/Applications` liegt. Ein Programm hat zwei Wege dorthin.

**Die Desktop-Datei selbst schreiben.** Das ist der beste Weg: Sie bestimmen Name, Übersetzungen, Beschreibung und Kategorie, und es klappt auch, wenn AppDb erst später installiert wird. Dieser Teil eines Installer-Skripts erledigt das; `#dest` ist die Schublade Ihres Programms:

```
(if (= (exists "SYS:S/Applications") 0)
    (makedir "SYS:S/Applications"))
(textfile
    (dest "SYS:S/Applications/MyProgram.desktop")
    (append (cat
        "[Desktop Entry]\n"
        "Type=Application\n"
        "Name=MyProgram\n"
        "Comment=Paints pictures\n"
        "Comment[deutsch]=Malt Bilder\n"
        "Exec=\"" (tackon #dest "MyProgram") "\"\n"
        "TryExec=" (tackon #dest "MyProgram") "\n"
        "Categories=Graphics;\n")))
```

**Es AppRun überlassen.** Eine Zeile in einem Skript oder am Ende einer Installation, sofern AppRun vorhanden ist:

```
AppRun REGISTER Work:MyProgram/MyProgram CATEGORY Graphics
```

Ein vorhandener Eintrag bleibt dabei erhalten, denn der Anwender kann ihn geändert haben. Wird Ihr Programm entfernt, löschen Sie auch seine Desktop-Datei, zum Beispiel mit `AppRun UNREGISTER MyProgram`. Alle Schlüssel stehen unter [Schlüssel der Desktop-Dateien](#schlüssel-der-desktop-dateien).

### Für Paketmanager

Ein Paketmanager weiß, was er wohin installiert hat. Es ist eine gute Idee, wenn er neben seiner eigenen Datenbank auch Einträge für AppDb anlegt, gern abschaltbar: Dann steht jedes neue Programm sofort in allen Menüs. AppDb muss dafür nicht installiert sein, es genügt, die Desktop-Dateien zu schreiben.

- **Beim Installieren** bekommt jedes Programm des Pakets, das ein Anwender startet, eine Desktop-Datei. Pakete, die nur Bibliotheken oder andere Teile des Systems enthalten, bekommen keine.
- **Beim Aktualisieren** bleibt eine vorhandene Datei, wie sie ist, denn der Anwender kann sie geändert haben. Nur wenn das Programm jetzt woanders liegt, muss sie angepasst werden.
- **Beim Entfernen** löscht er die Dateien, die er angelegt hat.

Die eigene Datenbank ersetzt das nicht: Versionen, Dateien und Abhängigkeiten gehören nicht in Desktop-Dateien.

### Die Liste benutzen

AppDb gibt jedem Programm die sortierte Liste der startbaren Anwendungen, mit übersetzten Namen, Icons, Kategorien und Befehlszeilen. Es startet sie, auf Wunsch mit Dateien, und meldet, wenn sich etwas geändert hat.

Alles Nötige liegt in der Schublade `Developer` des Archivs. Ihr Programm übersetzt eine weitere Datei mit, `appdb_client.c`, und ruft einige Funktionen auf:

```
const AppList *apps = appdb_get(1UL << sigbit);
if (apps) {
    for (i = 0; i < apps->count; i++)
        Printf("%s\n", (LONG)apps->entry[i]->name);
    appdb_launch("Clock");
    appdb_unsubscribe();
    appdb_release(apps);
}
```

- Die Liste ändert sich nie, während Ihr Programm sie benutzt. Das Signal meldet, dass es eine neue gibt; dann holt `appdb_get()` sie.
- Vor dem Ende ruft jede Task `appdb_unsubscribe()` auf und gibt ihre Listen mit `appdb_release()` zurück.
- Läuft AppDb nicht, gibt `appdb_get()` `NULL` zurück. `appdb_start()` startet es, aus der Schublade Ihres Programms oder aus `C:`. Sie dürfen AppDb also mitliefern. Installieren Sie es am besten nach `C:`, aber nie über eine neuere Version.
- Heute übersetzte Programme laufen auch mit jedem späteren AppDb, denn die Schnittstelle wird nur ergänzt.

Alle Funktionen und die Felder der Liste beschreibt `AppDb-API.guide` (englisch). Ein vollständiges Beispiel ist `AppList.c`: Es zeigt die Liste und wartet auf Wunsch auf Änderungen. Alles steht unter der MIT-Lizenz und darf in eigenen Programmen benutzt werden, auch in kommerziellen.

## Wenn etwas nicht klappt

- **Ein Programm fehlt in den Menüs.** AppDbEditor nennt den Grund in der Spalte „Hinweis“, `AppDb CHECK` in der Shell.
- **Ein Programm auf einer Wechselplatte oder einem Laufwerk im Netz fehlt.** Es war nicht erreichbar, als AppDb die Einträge gelesen hat. `AppDb RESCAN` liest sie neu.
- **Änderungen erscheinen erst nach einem Neustart.** Das Dateisystem meldet sie nicht. Auch hier hilft `AppDb RESCAN`.
- **Umlaute sind falsch.** Die Datei wurde als UTF-8 gespeichert, sie muss ISO-8859-1 sein.
- **„AppDb läuft nicht.“** Es fehlt in `C:`, oder es wurde beendet, und das Programm startet es nicht selbst.

## Autor und Lizenz

André Gewert, Elisenstraße 4, 23554 Lübeck

agewert@ubergeek.de, https://www.ubergeek.de

Wer sich bedanken oder mich unterstützen möchte, schickt mir bitte eine Postkarte an die genannte Adresse.

Der Code wurde weitgehend mit Claude Code (Anthropic) geschrieben. Konzept, Entscheidungen und Tests auf dem Amiga: André Gewert.

AppDb steht unter der MIT-Lizenz, siehe die Datei `LICENSE`. Die Quellen liegen im Archiv und unter https://github.com/andregewert/Amiga-AppDb.

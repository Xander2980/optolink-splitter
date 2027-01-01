# Optolink Switch/Splitter

Language / Sprache: [English](README.en.md) | [Deutsch](README.md)

[![Release](https://img.shields.io/github/v/release/Xander2980/optolink-splitter?logo=github)](https://github.com/Xander2980/optolink-splitter/releases)
[![License GPL-3.0](https://img.shields.io/badge/license-GPL--3.0-blue)](LICENSE)
[![Ask DeepWiki](https://img.shields.io/badge/Ask-DeepWiki-1e90ff)](https://deepwiki.com/Xander2980/optolink-splitter)

Mach deine Viessmann-Heizung lokal per MQTT und TCP/IP verfügbar und behalte dabei Optolink/ViCare-App und mehr!

Fork von [philippoo66/optolink-splitter](https://github.com/philippoo66/optolink-splitter) (Stand 1.11.6.0) mit lokalen Korrekturen (upstream Issues #258–#261). Die Arbeit am Splitter stammt von philippoo66 und den Mitwirkenden. Inoffizielles Projekt, nicht von Viessmann.

![Systemarchitektur](https://github.com/philippoo66/optolink-splitter/assets/122479122/10185cc5-0eed-4bc3-a8d7-b385c4e73aaf)

**Nutzung dieser Software auf eigene Gefahr.**

Die aktuellen Entwicklungen stehen immer im [Version-Log](https://github.com/philippoo66/optolink-splitter/wiki/990-Version-Log).

### 💚 Support mich: ein Kaffee für die Heizung ☕🔥

**Deine Heizung läuft lokal, mein Kaffee wird kalt.** Wenn dir der Fork hilft, spendier mir einen heißen. 💚

[![Unterstütze mich auf Ko-fi](https://img.shields.io/badge/Ko--fi-Unterst%C3%BCtze_mich-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white)](https://ko-fi.com/xander29)

## 🖥️ Weboberfläche: Optolink Control Center

Lokale Weboberfläche, die im Splitter selbst läuft (keine Cloud, keine zusätzlichen Pakete, **nur Lesezugriff**). Bereiche: Übersicht, Verlauf, Datenpunkte, Katalog, System und Ereignisse.

![Optolink Control Center](docs/images/control-center.png)

**Einschalten:** den Block `advanced` aus `settings_ini.py.example` in deine `settings_ini.py` übernehmen (`enabled` und `web_enabled` auf `True`) und den Dienst neu starten.

**Aufrufen:** standardmäßig nur auf dem Pi unter `http://127.0.0.1:8080/`. Von einem anderen Rechner per SSH-Tunnel: `ssh -L 8080:127.0.0.1:8080 pi@<pi-ip>`, dann `http://localhost:8080/`.

**Zugriff im LAN:** `web_host` auf die LAN-Adresse des Pi setzen und die Umgebungsvariable `OPTOLINK_WEB_PASSWORD` (mindestens 12 Zeichen, Benutzer `optolink`) für den Dienst hinterlegen. Mit `web_require_password: False` geht es ohne Passwort, dann sieht jedes Gerät im LAN die Daten. Ohne TLS wird das Passwort unverschlüsselt übertragen; mit `web_ssl_cert` und `web_ssl_key` läuft die Oberfläche über HTTPS. Den Port nie ins Internet freigeben.

Werte für die Brennerstatistik (`heating_names`), Gerätekataloge in `profiles/` und weitere Optionen sind in der [englischen README](README.en.md#%EF%B8%8F-web-interface-optolink-control-center) beschrieben.

## 🎉 Neuigkeiten
- [**Version 1.11.4.0**](https://github.com/philippoo66/optolink-splitter/wiki/990-Version-Log#version-11140) **Schaltzeiten als Klartext über /set:** Schaltzeiten (Heizung, Warmwasser, Zirkulation) lassen sich jetzt als Klartext schreiben,<br>
z. B. Topic `vito/circulation_monday/set`, <br>
Payload `8:00-9:00 *3, 12:00-13:00 *1, 19:30-22:00 *2`
- [**Version 1.11.0.0**](https://github.com/philippoo66/optolink-splitter/wiki/990-Version-Log#version-11100) **Poll-Zyklus-Gruppen** und Änderung der Zyklen zur Laufzeit mit dem Kommando `setpollcycle;<groupkey>;<value>`.<br>
Seit V1.10.1 kann die gesamte Optolink-Kommunikation mitgeschrieben werden. Seit V1.10.5 startet eine globale Neustart-Schleife den Splitter bei Problemen neu.
- [**Version 1.10.0.0**](https://github.com/philippoo66/optolink-splitter/wiki/990-Version-Log#version-11000) **Neu: einfache MQTT-/set-Topics!** Werte in demselben Format schreiben, in dem sie veröffentlicht werden, z. B. `vito/c1_temp_room_setpoint/set` mit Payload `21.5`. Unterstützt ON/OFF, boolesche und numerische Werte mit automatischer Skalierung. Danke @manuboek!
- **VS1-/KW-Protokoll** ist seit V1.8.0.0 im Hauptzweig. Einfach `vs1protocol = True` setzen.<br>
Weiterhin **Tester gesucht** mit KW-Gerät und Vitoconnect!
- Bestätigter minimaler Optolink-Adapter:

![Minimaler Optolink-Adapter](https://github.com/user-attachments/assets/e2566c68-b461-403b-918e-fa5774c71b5d)

## 🚀 Einführung

### Vorteile
- **Lokale Steuerung und Cloud:** voller lokaler Zugriff auf Datenpunkte, Viessmann Cloud und App bleiben nutzbar.
- **Kompatibilität:** Vitodens, Vitocal, Vitocrossal und die meisten anderen Geräte mit Optolink.
- **Smart Home:** **Home Assistant**, **ioBroker**, **Node-RED** oder jedes System mit MQTT.
- Unterstützt **VS2/300 und VS1/KW** in einem Zweig.
  - Mit VS1/KW funktioniert Vitoconnect vermutlich nicht. **Tester gesucht!**
  - Für **VS1/KW mit Vitoconnect** gibt es den [viconn-listener](https://github.com/philippoo66/viconn-listener) (derzeit Beta).

### Videos
🎥 **Einführungsvideo (deutsch):** [auf YouTube ansehen](https://youtu.be/95WIPFBxMsc)

📖 **Ausführliche Anleitung (deutsch):** [Rustimation Blog](https://www.rustimation.eu/index.php/category/iot/viessmann-ohne-api/)

## 📁 Software-Voraussetzungen
- Python ab 3.9:
  - pyserial: `pip install pyserial`
  - MQTT (ab 2.0): `pip install paho-mqtt`
- Virtuelle Umgebung empfohlen ([Anleitung](https://github.com/philippoo66/optolink-splitter/wiki/510-error:-externally%E2%80%90managed%E2%80%90environment-%E2%80%90%E2%80%90-venv)).

## 🖥️ Hardware-Voraussetzungen
- Raspberry Pi oder ein geeignetes System.
- Viessmann-Heizung mit Optolink (Vitodens, Vitocal, Vitocrossal usw.).
- Optolink-Lese-/Schreibkopf:
  - Original von Viessmann oder Selbstbau.
  - Volkszaehler-kompatible Köpfe können funktionieren, wenn der LED-Abstand angepasst wird ([8-€-Variante](https://www.ebay.de/itm/285350331996)).
- Damit die **ViCare-App** weiter funktioniert, einen USB-TTL-Adapter verwenden:
  - Empfohlen: CP2102-Chip ([Beispiel](https://www.google.com/search?q=cp2102+usb+ttl)).
  - Manche neuere Vitoconnect funktionieren mit FTDI-Chips.
  - **UART-Spannung des Raspberry Pi = 3,3 V**, Jumper passend setzen!

## 🔨 Installation
### 1. Repository klonen
```sh
git clone https://github.com/philippoo66/optolink-splitter.git
cd optolink-splitter
```

Für diesen Fork `https://github.com/Xander2980/optolink-splitter.git` klonen. Statt zu klonen (benötigt git) kannst du die Dateien auch als ZIP herunterladen und in einen eigenen Ordner optolink-splitter kopieren.

### 2. Virtuelle Umgebung anlegen und Abhängigkeiten installieren

Eine virtuelle Umgebung hält die Abhängigkeiten getrennt von den Systempaketen. Mehr dazu in [dieser Anleitung](https://github.com/philippoo66/optolink-splitter/wiki/510-error:-externally%E2%80%90managed%E2%80%90environment-%E2%80%90%E2%80%90-venv).

#### 2.1. Anlegen und aktivieren
```sh
python3 -m venv myvenv
source myvenv/bin/activate  # Windows: myvenv\Scripts\activate
```

#### 2.2. Abhängigkeiten installieren
```sh
pip install pyserial
pip install paho-mqtt  # nur bei Nutzung von MQTT
```
*Hinweis:* Vor dem Start des Skripts muss die Umgebung aktiviert sein.

### 3. Einstellungen
Bei der Erstinstallation
- `settings_ini.py.example` nach `settings_ini.py` kopieren und an deine Heizung anpassen.
- `poll_list.py.example` nach `poll_list.py` kopieren und an deine Datenpunkte anpassen.

Mit **Home Assistant** lohnt sich `homeassistant_poll_list.py`, um Datenpunkte und Entitäten gemeinsam zu definieren ([Wiki](https://github.com/philippoo66/optolink-splitter/wiki/211-Alternative-Home-Assistant-Integration)).

Zu den Datenpunkten:
- [Wiki: Parameter-Adressen](https://github.com/philippoo66/optolink-splitter/wiki/310-Parameter-Addresses), [poll_list-Beispiele](https://github.com/philippoo66/optolink-splitter/wiki/350-Poll-Configuration-Samples)
- [Wiki: ViessData21](https://github.com/philippoo66/ViessData21?tab=readme-ov-file#dp_listen_2zip)

### 4. Skript starten
```sh
source myvenv/bin/activate  # Windows: myvenv\Scripts\activate
python3 optolinkvs2_switch.py
```
Für den automatischen Start einen Dienst einrichten, siehe [Wiki](https://github.com/philippoo66/optolink-splitter/wiki/120-optolinkvs2_switch-automatisch-starten).

## Auf eine neue Version aktualisieren
- Sicherungskopie des aktuellen Ordners anlegen.
- **Alle Dateien** der neuen Version in den bisherigen Ordner kopieren (vorhandene ersetzen). Bei einem Klon genügt `git pull`.

Neue Einstellungen musst du nicht nachtragen, jede hat einen Standardwert. `settings_ini.py`, `poll_list.py` und `homeassistant_poll_list.py` werden seit V1.9 nicht mehr überschrieben, weil die Dateien im Repository die Endung `.example` haben.

Danach das Skript bzw. den Dienst neu starten. Nach einem Update lohnt sich ein einmaliger Start in der Konsole (`python optolinkvs2_switch.py`, mit aktivierter Umgebung), dort erscheinen ausführliche Fehlermeldungen, falls etwas fehlt.

## 🔌 Optolink und Vitoconnect anschließen
### Parallelbetrieb mit Vitoconnect / ViCare-App
- **Serielle Schnittstelle** aktivieren und **serielle Konsole** deaktivieren ([Anleitung](https://github.com/philippoo66/optolink-splitter/wiki/050-Prepare:-enable-serial-port,-disable-serial-console)).
- **CP2102:**
  - **RX/TX kreuzen**.
  - Spannungsjumper auf **3,3 V**.
  - Ab Raspberry Pi 3 `ttyAMA0` statt `ttyS0` verwenden ([Details](https://github.com/philippoo66/optolink-splitter/wiki/520-termios.error:-(22,-'Invalid-argument'))).

### Vitoconnect-Schnittstellen
#### **Vitoconnect 100 OPTO1**
Die Einschaltreihenfolge genau einhalten:
1. **Alle Kabel und Stecker** an Raspberry Pi und Vitoconnect anschließen.
2. **Raspberry Pi einschalten**.
3. Skript starten und auf `awaiting VS2...` warten.
4. **Vitoconnect 100 OPTO1 einschalten**.

#### **Vitoconnect OPTO2**
Die Reihenfolge ist unkritisch, das Gerät verbindet sich selbst neu.

## 🧾 Kommandosyntax: MQTT und TCP/IP
Der Splitter kann sich mit einem **MQTT-Broker** verbinden, um Kommandos zu empfangen und Antworten zu senden. Alternativ ist eine direkte **TCP/IP-Verbindung** möglich (z. B. mit PuTTY). Mehr dazu im [Wiki: Kommandosyntax](https://github.com/philippoo66/optolink-splitter/wiki/010-Command-Syntax) bzw. unter [MQTT- und TCP/IP-Anfragen](https://github.com/philippoo66/optolink-splitter/wiki/010-Command-Syntax#command-syntax-for-requests-via-mqtt-and-tcpip).

- Außentemperatur lesen, skaliert mit Vorzeichen:
  - cmnd = read;0x0800;2;0.1;true
  - resp: 1;2048;8.2
- DeviceIdent roh lesen:
  - cmnd = read;0xf8;8
  - resp: 1;248;20CB1FC900000114
- Warmwasser-Sollwert schreiben:
  - cmnd = write;0x6300;1;45
  - resp: 1;25344;45

**Hinweis zu TCP/IP:** Die Sitzung lässt sich mit dem Text `exit` beenden.

## 📌 Einfache MQTT-/set-Topics
Jeden per MQTT veröffentlichten Datenpunkt (z. B. `vito/hk1_normal_temperature`) kannst du mit dem Anhang `/set` schreiben:
```bash
# Lesen (automatisch über poll_list)
Topic: vito/hk1_normal_temperature
Payload: 20.5

# Schreiben
Topic: vito/hk1_normal_temperature/set
Payload: 21.0
```

**Beispiele:**
```bash
# Raumtemperatur setzen (automatische Skalierung)
mosquitto_pub -t "vito/hk1_normal_temperature/set" -m "21.5"

# Zustand ein/aus
mosquitto_pub -t "vito/hk1_partymode/set" -m "ON"
mosquitto_pub -t "vito/hk1_partymode/set" -m "OFF"

# Warmwassertemperatur setzen
mosquitto_pub -t "vito/hotwater_temperature/set" -m "50"

# Zirkulationspumpe
# 8:00-9:00 dauerhaft (Funktionscode 3),
# 12:00-13:00 5 Minuten je halbe Stunde (Funktionscode 1)
# 19:30-22:00 5 Minuten alle 15 Minuten (Funktionscode 2)
mosquitto_pub -h your-broker -t "Vito/dhw_circulation_monday/set" -m "8:00-9:00 *3, 12:00-13:00 *1, 19:30-22:00 *2"
```

Vollständige Dokumentation: **[Wiki zu /set-Topics](https://github.com/philippoo66/optolink-splitter/wiki/012-MQTT--set-Topics-%E2%80%90-User%E2%80%90Friendly-Write-Feature)**.

## 🏠 Smart Home (z. B. Home Assistant)
Über **MQTT** lässt sich die Heizung in **Home Assistant**, **ioBroker** oder **Node-RED** überwachen und steuern: Dashboards, Automationen, Betriebsarten, Solltemperaturen und Pumpen.

Anleitung: [Wiki: Home-Assistant-Integration](https://github.com/philippoo66/optolink-splitter/wiki/210-Home-Assistant-Integration-of-Optolink%E2%80%90Splitter).

### Heizungsübersicht in Home Assistant (Picture-Entity-Karte)
![Heizungsübersicht](https://github.com/user-attachments/assets/28901428-5cec-4135-aada-795302d58811)

[Details](https://github.com/philippoo66/optolink-splitter/discussions/67)

### Weitere Übersicht mit Befehlsknöpfen
![Übersicht mit Befehlsknöpfen](https://github.com/user-attachments/assets/596c2f3d-24c3-406a-854b-4679ce0643d7)

## 🔧 Fehlerhilfe

| Problem | Lösung |
|---|---|
| Skript startet nicht oder Werte fehlen | In der Konsole starten (`python optolinkvs2_switch.py`, virtuelle Umgebung aktiv) und die Meldungen lesen |
| Serielle Schnittstelle nicht nutzbar | Serielle Schnittstelle aktivieren, serielle Konsole deaktivieren |
| Fehler `termios.error (22)` | Ab Raspberry Pi 3 `ttyAMA0` statt `ttyS0` verwenden |
| Vitoconnect 100 verbindet nicht | Einschaltreihenfolge einhalten, Vitoconnect erst bei `awaiting VS2...` einschalten |

## ⁉️ Fragen und Probleme
- Diskussionen und Kontakt: [GitHub Discussions](https://github.com/philippoo66/optolink-splitter/discussions)
- Fehlerberichte zum Original: [GitHub Issues](https://github.com/philippoo66/optolink-splitter/issues)

## 🖨️ 3D-Druck-Gehäuse für Raspberry Pi und USB-TTL-Adapter
Gehäuse für Raspberry Pi 2 und 3 mit Halterung für einen CP2102-Adapter. Danke an [Kristian](https://github.com/kristian)!

[Gehäuse für Raspberry Pi 2/3 mit CP2102-Halter](https://www.printables.com/model/1144565-raspberry-pi-3-b-sleeve-case-w-cp2102-holder-wall)

## 📷 Weitere Bilder
### Datenpunkte in settings_ini.py und MQTT Explorer
![MQTT Explorer](https://github.com/philippoo66/optolink-splitter/assets/122479122/82618777-af8b-492d-8669-e755a1172d80)

### Datenvisualisierung
![Visualisierung](https://github.com/user-attachments/assets/fee2151f-7d99-45a0-a85a-897b54085289)

## 📝 Haftungsausschluss
Diese Software ist in keiner Weise **mit Viessmann verbunden oder von Viessmann unterstützt**. Vitoconnect, Optolink, Vitocal, ViCare usw. bezeichnen Produkte und Technologien von Viessmann. Alle Produkt- und Markennamen gehören ihren Inhabern.<br>
Die Software wird **ohne Gewähr** bereitgestellt. Die Autoren haften nicht für Probleme durch ihre Nutzung.

## Unterstützen

[![Unterstütze mich auf Ko-fi](https://img.shields.io/badge/Ko--fi-Unterst%C3%BCtze_mich-FF5E5B?style=flat-square&logo=ko-fi&logoColor=white)](https://ko-fi.com/xander29)

## Tests

    pip install pyserial paho-mqtt
    python -m unittest discover -s tests

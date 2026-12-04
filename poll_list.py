'''
   Poll-Liste für Vitodens 200-W B2HA – Vitotronic 200 HO1 (Gerätekennung 20CB)
   Haus Rönkhausen, Stand 2026-11-23

   Quellen der Adressen:
   - Viessmann Vitogate-200-Datenpunktliste 20CB (Vitotronic 200 Typ HO1A/B/C)
   - Beispielliste Vitodens 300 B3HB aus optolink-splitter (gleiche HO1-Familie)
   Alle Adressen sind beim ersten Start gegen das Display / ViCare zu prüfen.

   Format: ([PollCycle,] Name, Adresse, Länge [, Skalierung [, Signed]])
   MQTT-Topic = vito/<name>, Schreiben über vito/<name>/set (nur nach Freigabe!)
'''

poll_interval = 0       # 0 = durchgehend (seit 23.11.2026 live, ein Durchlauf ~2 s; vorher 30 s)

poll_groups = {
    "ONCEONLY"  :  0,    # nur beim Start
    "ALWAYS"    :  1,    # jeder Durchlauf (~2 s, live)
    "OFTEN"     :  5,    # jeder 5. Durchlauf (~10 s)
    "SOMETIMES" :  30,   # jeder 30. Durchlauf (~1 min) (Werte, die sich jede Sekunde aendern -> sonst DB-Flut)
    "RARELY"    :  1800, # jede Stunde
    "DEBUG"     :  -1,   # nie
}

poll_items = [
    # --- Gerät -------------------------------------------------------------
    ("ONCEONLY", "device_ident", 0x00F8, 8),                          # erwartet 20cb…
    ("SOMETIMES", "systemzeit", 0x088E, 8),                          # Kesseluhr BCD: YYYY MM DD WT(01=Mo) hh mm ss; stellen: writeraw;0x088E;<16 hex>

    # --- Temperaturen ------------------------------------------------------
    ("ALWAYS", "aussentemperatur", 0x0800, 2, 0.1, True),             # Fühler direkt
    ("ALWAYS", "aussentemperatur_gedaempft", 0x5527, 2, 0.1, True),   # gedaempft (Display: 0 C); 0x5525 = Tiefpass ~ Ist - vorlaeufig
    ("ALWAYS", "kesseltemperatur", 0x0802, 2, 0.1, False),
    ("ALWAYS", "vorlauftemperatur", 0x0810, 2, 0.1, False),
    ("ALWAYS", "kesseltemperatur_soll", 0x555A, 2, 0.1, False),
    ("ALWAYS", "vorlauftemperatur_soll_hk1", 0x2544, 2, 0.1, False),
    ("ALWAYS", "abgastemperatur", 0x0808, 2, 0.1, False),

    # --- Brenner -----------------------------------------------------------
    ("ALWAYS", "brenner_modulation", 0x55D3, 1, 1, False),            # %
    ("ALWAYS", "flammenstatus", 0x55DE, 1, 1, False),             # 0 = aus, 11 (0x0B) = Flamme an (vcontrold 20CB, FLS)
    ("ALWAYS", "brenner_leistung", 0xA38F, 1, 0.5, False),            # %
    ("OFTEN", "brennerstarts", 0x088A, 4, 1, False),
    ("SOMETIMES", "brenner_betriebsstunden", 0x08A7, 4, 2.7777778e-4, False),
    ("ALWAYS", "sammelstoerung", 0x0A82, 1, 1, False),           # meldet EE-Stoerung NICHT (Test 23.11.)
    ("ALWAYS", "letzte_stoerung", 0x7507, 9),                     # Fehlerhistorie Eintrag 1: Code + YYYYMMDD WT hhmmss (hex)

    # --- Hydraulik ---------------------------------------------------------
    ("ALWAYS", "heizkreispumpe_hk1", 0x2906, 1, 1, False),            # 0/1
    ("ALWAYS", "interne_pumpe", 0x7660, 1, 1, False),                 # 0/2 aus, 1 an normal, 3 an reduziert
    ("OFTEN", "interne_pumpe_drehzahl", 0x7660, 2, "b:1:1", 1, False),     # % (Byte 1; Byte 0 = Status) – DP_VScotHO1_72 InternePumpeDrehzahl
    ("OFTEN", "hkp_hk1_drehzahl", 0x7663, 2, "b:1:1", 1, False),          # % (Byte 1) – HKP_A1Drehzahl
    ("ALWAYS", "umschaltventil", 0x0A10, 1, 1, False),           # 1 = Heizen (Display), WW-Wert offen
    ("ALWAYS", "zirkulationspumpe", 0x6515, 1, 1, False),        # 0/1, vorlaeufig

    # --- Einstellungen Heizkreis 1 (lesen + schreiben) ---------------------
    ("ALWAYS", "betriebsart_hk1", 0x2323, 1, 1, False),            # 0 Abschalt, 1 nur WW, 2 Heizen+WW, 3 dauernd red., 4 dauernd normal
    ("ALWAYS", "raumsoll_normal_hk1", 0x2306, 1, 1, False),        # °C
    ("ALWAYS", "raumsoll_reduziert_hk1", 0x2307, 1, 1, False),     # °C
    ("ALWAYS", "sparbetrieb_hk1", 0x2302, 1, 1, False),
    ("ALWAYS", "partybetrieb_hk1", 0x2303, 1, 1, False),
    ("ALWAYS", "neigung_hk1", 0x27D3, 1, 0.1, False),              # 0,2…3,5
    ("ALWAYS", "niveau_hk1", 0x27D4, 1, 1, True),                  # -13…40 K

    # --- Codierung (am Display bestaetigt 23.11.2026; Allgemein 0x77XX, Kessel 0x57XX, Heizkreis 1 0x27XX) ---
    ("ONCEONLY",  "seriennummer", 0xF010, 16),                     # ASCII hex, 7513684317007105
    ("ONCEONLY",  "sachnummer", 0x08E0, 7),                        # ASCII hex, 5464034
    ("ONCEONLY",  "sachnummer_codierstecker", 0x1010, 7),          # ASCII hex (Vitosoft Sachnummer_GWG_Codierstecker)
    ("SOMETIMES", "cod_allg_00", 0x7700, 1, 1, False),             # Anlagenschema
    ("SOMETIMES", "cod_allg_7f", 0x777F, 1, 1, False),             # Einfamilien-/Mehrfamilienhaus
    ("SOMETIMES", "cod_allg_8f", 0x778F, 1, 1, False),             # Bedienung sperren
    ("SOMETIMES", "cod_kessel_21", 0x5721, 1, 1, False),           # Wartung Brenner Betriebsstunden in 100
    ("SOMETIMES", "cod_kessel_22", 0x5722, 1, 1, False),           # (nicht am Display bestaetigt)
    ("SOMETIMES", "cod_kessel_23", 0x5723, 1, 1, False),           # Wartung Zeitintervall Monate
    ("SOMETIMES", "cod_kessel_24", 0x5724, 1, 1, False),           # Status Wartung
    ("SOMETIMES", "cod_kessel_2e", 0x572E, 1, 1, False),           # (nicht am Display bestaetigt)
    ("SOMETIMES", "cod_kessel_2f", 0x572F, 1, 1, False),           # Befuellung/Entlueftung
    ("SOMETIMES", "cod_kessel_30", 0x5730, 1, 1, False),           # Kennung interne Pumpe (Vitosoft K30)
    ("SOMETIMES", "cod_kessel_31", 0x5731, 1, 1, False),           # Drehzahl interne Pumpe % (Vitosoft K31)
    ("SOMETIMES", "cod_hk1_a5", 0x27A5, 1, 1, False),              # Sparfunktion Aussentemperatur
    ("SOMETIMES", "cod_hk1_a6", 0x27A6, 1, 1, False),              # Erweiterte Sparfunktion gedaempfte AT
    ("SOMETIMES", "cod_hk1_a9", 0x27A9, 1, 1, False),              # Pumpenstillstandszeit Uebergang red. Betrieb
    ("SOMETIMES", "cod_hk1_c5", 0x27C5, 1, 1, False),              # Min. Vorlauftemperatur
    ("SOMETIMES", "cod_hk1_c6", 0x27C6, 1, 1, False),              # Max. Vorlauftemperatur
    ("SOMETIMES", "cod_hk1_e6", 0x27E6, 1, 1, False),              # Max. Pumpendrehzahl Normalbetrieb %
    ("SOMETIMES", "cod_hk1_e7", 0x27E7, 1, 1, False),              # Min. Pumpendrehzahl %
    ("SOMETIMES", "cod_hk1_e8", 0x27E8, 1, 1, False),              # 1 = reduziert nach E9, 0 = nach E7
    ("SOMETIMES", "cod_hk1_e9", 0x27E9, 1, 1, False),              # Pumpendrehzahl reduziert % (nicht am Display bestaetigt)
    ("SOMETIMES", "cod_hk1_f1", 0x27F1, 1, 1, False),              # Estrichtrocknung
    ("SOMETIMES", "cod_hk1_f2", 0x27F2, 1, 1, False),              # Partybetrieb Zeitbegrenzung h
    ("SOMETIMES", "cod_hk1_f8", 0x27F8, 1, 1, True),               # Beginn Temperaturanhebung °C
    ("SOMETIMES", "cod_hk1_f9", 0x27F9, 1, 1, True),               # Ende Temperaturanhebung °C
    ("SOMETIMES", "cod_hk1_fa", 0x27FA, 1, 1, False),              # Erhoehung Vorlauftemperatur-Sollwert %
    ("SOMETIMES", "cod_hk1_fb", 0x27FB, 1, 1, False),              # Zeitdauer Erhoehung Vorlauf-Sollwert min

    # --- Diagnose (nur bei Bedarf) ----------------------------------------
    ("ALWAYS", "betriebsstatus_hk1_raw", 0x2500, 22, 'b:0:21::raw'),
    ("DEBUG", "status_raw", 0xA152, 2, 1, False),
]

# --- Katalog: alle übrigen lesbaren Datenpunkte (seit 24.11.2026) -------------
# Quelle: poll_list_katalog.py (erzeugt aus datenpunkte_20CB_geprueft.tsv), nur lesen,
# MQTT vito/kat_<name>, keine HA-Entitäten. Zum Abschalten diesen Block auskommentieren.
import importlib.util as _ilu, os as _os
_spec = _ilu.spec_from_file_location("poll_list_katalog", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "poll_list_katalog.py"))
_kat = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_kat)
poll_groups.update(_kat.katalog_groups)
poll_items.extend(_kat.katalog_items)

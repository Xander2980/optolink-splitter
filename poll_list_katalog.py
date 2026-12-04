'''
   Katalog-Datenpunkte 20CB (automatisch erzeugt aus datenpunkte_20CB_geprueft.tsv)
   Alle am 24.11.2026 als lesbar geprüften Adressen, die nicht schon in poll_list.py stehen.
   Nur lesen. MQTT: vito/kat_<name>. Verteilt auf 20 Gruppen (Primzahl-Zyklen ~10-14 min),
   damit die Live-Werte nie lange blockiert werden.
'''

katalog_groups = {
    "KAT00": 293,
    "KAT01": 307,
    "KAT02": 311,
    "KAT03": 313,
    "KAT04": 317,
    "KAT05": 331,
    "KAT06": 337,
    "KAT07": 347,
    "KAT08": 349,
    "KAT09": 353,
    "KAT10": 359,
    "KAT11": 367,
    "KAT12": 373,
    "KAT13": 379,
    "KAT14": 383,
    "KAT15": 389,
    "KAT16": 397,
    "KAT17": 401,
    "KAT18": 409,
    "KAT19": 419,
}

katalog_items = [
    ("KAT00", "kat_gwgreglerkennung2010", 0x00F9, 1, 1, False),  # auch: gwg_kennung, gwgreglerkennung
    ("KAT01", "kat_software_index_gwg", 0x00FB, 1, 1, False),  # auch: software_index
    ("KAT02", "kat_getvitotempwwist", 0x0804, 2, 0.1, True),  # Warmwasser
    ("KAT03", "kat_temperatur_hydraulische_weiche", 0x080C, 2, 0.1, True),
    ("KAT04", "kat_tiefpasstemperaturwertww1", 0x0812, 2, 0.1, True),
    ("KAT05", "kat_tiefpasstemperaturwerww2", 0x0814, 2, 0.1, True),
    ("KAT06", "kat_tiefpasstemperaturwert_agts", 0x0816, 2, 0.1, True),
    ("KAT07", "kat_tiefpasstemperaturwert_vts", 0x081A, 2, 0.1, True),
    ("KAT08", "kat_temperaturfehler_ats_gwg", 0x083A, 1, 1, False),
    ("KAT09", "kat_temperaturfehler_kts_gwg", 0x083B, 1, 1, False),
    ("KAT10", "kat_temperaturfehler_sts1_gwg", 0x083C, 1, 1, False),
    ("KAT11", "kat_temperaturfehler_sts2", 0x083D, 1, 1, False),
    ("KAT12", "kat_temperaturfehler_agts", 0x083E, 1, 1, False),
    ("KAT13", "kat_temperaturfehler_vlts_gwg", 0x0840, 1, 1, False),
    ("KAT14", "kat_relaisk12", 0x0842, 1, 1, False),
    ("KAT15", "kat_betriebsstundenbrenner1", 0x0886, 4, 0.00027777778, False),
    ("KAT16", "kat_tiefpasstemperatur_rts_a1m1", 0x0896, 2, 0.1, True),
    ("KAT17", "kat_tiefpasstemperaturwert_rts_m2", 0x0898, 2, 0.1, True),  # HK2/HK3 (Mischerkreise)
    ("KAT18", "kat_tiefpasstemperaturwert_rts_m3", 0x089A, 2, 0.1, True),  # HK2/HK3 (Mischerkreise)
    ("KAT19", "kat_ho2b_sensorstatus_rts_m1", 0x089C, 1, 1, False),
    ("KAT00", "kat_ho2b_sensorstatus_rts_m2", 0x089D, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT01", "kat_ho2b_sensorstatus_rts_m3", 0x089E, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT02", "kat_km_error_mischer", 0x0A31, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT03", "kat_km_error_ae", 0x0A32, 1, 1, False),
    ("KAT04", "kat_km_error_pumpea1", 0x0A33, 1, 1, False),
    ("KAT05", "kat_km_error_pumpem2", 0x0A34, 1, 1, False),
    ("KAT06", "kat_km_error_pumpeintern", 0x0A35, 1, 1, False),
    ("KAT07", "kat_km_error_vitocom", 0x0A36, 1, 1, False),
    ("KAT08", "kat_swindex_solar", 0x0A40, 1, 1, False),  # Solarmodul SM1
    ("KAT09", "kat_swindex_extae", 0x0A48, 1, 1, False),
    ("KAT10", "kat_swindex_pumpe1", 0x0A4C, 1, 1, False),
    ("KAT11", "kat_swindex_pumpe2", 0x0A50, 1, 1, False),
    ("KAT12", "kat_swindex_intpumpe", 0x0A54, 1, 1, False),
    ("KAT13", "kat_swindex_vitocom", 0x0A58, 1, 1, False),
    ("KAT14", "kat_swindex_fb1", 0x0A5C, 1, 1, False),
    ("KAT15", "kat_swindex_fb2", 0x0A60, 1, 1, False),
    ("KAT16", "kat_swindex_fb3", 0x0A64, 1, 1, False),
    ("KAT17", "kat_hwindex_sm1", 0x0A68, 1, 1, False),  # auch: swindex_sm1, swindex_solarmodul
    ("KAT18", "kat_swindex_ea1", 0x0A70, 1, 1, False),
    ("KAT19", "kat_swindex_am1", 0x0A74, 1, 1, False),
    ("KAT00", "kat_ae_eingang1", 0x0A80, 1, 1, False),
    ("KAT01", "kat_ae_eingang2", 0x0A81, 1, 1, False),
    ("KAT02", "kat_ae_eingang0_10", 0x0A86, 2, 0.1, True),
    ("KAT03", "kat_ea1_kontakt0", 0x0A90, 1, 1, False),  # Erweiterung EA1
    ("KAT04", "kat_ea1_kontakt1", 0x0A91, 1, 1, False),  # Erweiterung EA1
    ("KAT05", "kat_ea1_kontakt2", 0x0A92, 1, 1, False),  # Erweiterung EA1
    ("KAT06", "kat_ea1_externsollwert0_10v", 0x0A93, 2, 0.1, True),  # Erweiterung EA1
    ("KAT07", "kat_ea1_relais0", 0x0A95, 1, 1, False),  # Erweiterung EA1
    ("KAT08", "kat_am1_relais0", 0x0AA0, 1, 1, False),
    ("KAT09", "kat_am1_relais1", 0x0AA1, 1, 1, False),
    ("KAT10", "kat_swindex_pumpe3", 0x0B02, 1, 1, False),
    ("KAT11", "kat_neptun_temperatur_strs1", 0x0C20, 2, 0.01, True),  # Neptun (Pumpe/Hydraulik)
    ("KAT12", "kat_neptun_strs1_fehler1", 0x0C22, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT13", "kat_neptun_strs1_fehler2", 0x0C23, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT14", "kat_neptun_durchfluss_strs1", 0x0C24, 2, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT15", "kat_neptun_skalierung_durchfluss", 0x0C26, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT16", "kat_rf_teilnehmerinfo_0_pegel", 0x0D00, 1, 1, False),  # Funk (RF); auch: rf_teilnehmerinfo_0_fuer_hk, rf_teilnehmerinfo_0_typ
    ("KAT17", "kat_rf_teilnehmerinfo_1_pegel", 0x0D08, 1, 1, False),  # Funk (RF); auch: rf_teilnehmerinfo_1_fuer_hk, rf_teilnehmerinfo_1_typ
    ("KAT18", "kat_rf_teilnehmerinfo_2_pegel", 0x0D10, 1, 1, False),  # Funk (RF); auch: rf_teilnehmerinfo_2_fuer_hk, rf_teilnehmerinfo_2_typ
    ("KAT19", "kat_rf_teilnehmerinfo_3_pegel", 0x0D18, 1, 1, False),  # Funk (RF); auch: rf_teilnehmerinfo_3_fuer_hk, rf_teilnehmerinfo_3_typ
    ("KAT00", "kat_rf_teilnehmerinfo_4_pegel", 0x0D20, 1, 1, False),  # Funk (RF); auch: rf_teilnehmerinfo_4_fuer_hk, rf_teilnehmerinfo_4_typ
    ("KAT01", "kat_rf_teilnehmerinfo_5_pegel", 0x0D28, 1, 1, False),  # Funk (RF); auch: rf_teilnehmerinfo_5_fuer_hk, rf_teilnehmerinfo_5_typ
    ("KAT02", "kat_rf_allgemeininfo_fehlerbits", 0x0D30, 4, 1, False),  # Funk (RF)
    ("KAT03", "kat_rf_allgemeininfo_kanalbelegung1", 0x0D30, 1, 1, False),  # Funk (RF); auch: rf_allgemeininfo_kanalbelegung2, rf_allgemeininfo_kanalbelegung3, rf_allgemeininfo_kanalbelegungaktuell
    ("KAT04", "kat_gwg_codierstecker_jahr", 0x1020, 1, 1, False),  # auch: gwg_codierstecker_monat, gwg_codierstecker_tag
    ("KAT05", "kat_gwg_codierstecker_uv", 0x1030, 1, 1, False),  # auch: gwg_codierstecker_maxhz_leistung, gwg_codierstecker_maxww_leistung
    ("KAT06", "kat_gwg_codierstecker_kennziffer", 0x1040, 2, "raw", False),
    ("KAT07", "kat_gwg_codierstecker_bauartww", 0x1050, 1, 1, False),  # auch: gwg_codierstecker_bereichktsollmax, gwg_codierstecker_bereichktsollmin, gwg_codierstecker_bereichwwsollmax, gwg_codierst
    ("KAT08", "kat_gwg_codierstecker_ausdiff", 0x1060, 1, 1, False),  # auch: gwg_codierstecker_ausmax, gwg_codierstecker_eindiff, gwg_codierstecker_pause, gwg_codierstecker_pause_abbruch, gwg_codie
    ("KAT09", "kat_gwg_codierstecker_kt_regler", 0x1060, 1, 0.1, True),
    ("KAT10", "kat_gwg_codierstecker_n_kt_regler", 0x1060, 1, 10, False),
    ("KAT11", "kat_gwg_codierstecker_brmin", 0x1070, 1, 1, False),  # auch: gwg_codierstecker_broffset, gwg_codierstecker_drehzmin, gwg_codierstecker_ktmin, gwg_codierstecker_nach, gwg_codiersteck
    ("KAT12", "kat_gwg_codierstecker_bropt", 0x1070, 1, 10, False),
    ("KAT13", "kat_gwg_codierstecker_gwg80", 0x1080, 1, 1, False),  # auch: gwg_codierstecker_gwg81, gwg_codierstecker_gwg82, gwg_codierstecker_gwg83, gwg_codierstecker_gwg87, gwg_codierstecker_gw
    ("KAT14", "kat_gwg_codierstecker_gwg84", 0x1080, 1, 0.1, True),
    ("KAT15", "kat_gwg_codierstecker_gwg85", 0x1080, 1, 10, False),  # auch: gwg_codierstecker_gwg86
    ("KAT16", "kat_gwg_codierstecker_gwg91", 0x1090, 1, 1, False),  # auch: gwg_codierstecker_gwg92, gwg_codierstecker_gwg93, gwg_codierstecker_gwg94, gwg_codierstecker_gwg95, gwg_codierstecker_gw
    ("KAT17", "kat_gwg_codierstecker_gwga0", 0x10A0, 1, 1, False),  # auch: gwg_codierstecker_gwga1, gwg_codierstecker_gwga4, gwg_codierstecker_gwga5, gwg_codierstecker_gwga6, gwg_codierstecker_gw
    ("KAT18", "kat_gwg_codierstecker_gwga2", 0x10A0, 1, 2, False),  # auch: gwg_codierstecker_gwga3
    ("KAT19", "kat_gwg_codierstecker_gwgb0", 0x10B0, 1, 1, False),  # auch: gwg_codierstecker_gwgb1, gwg_codierstecker_gwgb4, gwg_codierstecker_gwgb5, gwg_codierstecker_gwgb6, gwg_codierstecker_gw
    ("KAT00", "kat_gwg_codierstecker_gwgb2", 0x10B0, 1, 2, False),  # auch: gwg_codierstecker_gwgb3
    ("KAT01", "kat_gwg_codierstecker_gwgc0", 0x10C0, 1, 1, False),  # auch: gwg_codierstecker_gwgc1, gwg_codierstecker_gwgc4, gwg_codierstecker_gwgc5, gwg_codierstecker_gwgc6, gwg_codierstecker_gw
    ("KAT02", "kat_gwg_codierstecker_gwgc2", 0x10C0, 1, 2, False),  # auch: gwg_codierstecker_gwgc3
    ("KAT03", "kat_getvitotimermoheizenhk1", 0x2000, 8, "raw", False),
    ("KAT04", "kat_getvitotimerdiheizenhk1", 0x2008, 8, "raw", False),
    ("KAT05", "kat_getvitotimermiheizenhk1", 0x2010, 8, "raw", False),
    ("KAT06", "kat_getvitotimerdoheizenhk1", 0x2018, 8, "raw", False),
    ("KAT07", "kat_getvitotimerfrheizenhk1", 0x2020, 8, "raw", False),
    ("KAT08", "kat_getvitotimersaheizenhk1", 0x2028, 8, "raw", False),
    ("KAT09", "kat_getvitotimersoheizenhk1", 0x2030, 8, "raw", False),
    ("KAT10", "kat_getvitotimermoww", 0x2100, 8, "raw", False),  # Warmwasser
    ("KAT11", "kat_getvitotimerdiww", 0x2108, 8, "raw", False),  # Warmwasser
    ("KAT12", "kat_getvitotimermiww", 0x2110, 8, "raw", False),  # Warmwasser
    ("KAT13", "kat_getvitotimerdoww", 0x2118, 8, "raw", False),  # Warmwasser
    ("KAT14", "kat_getvitotimerfrww", 0x2120, 8, "raw", False),  # Warmwasser
    ("KAT15", "kat_getvitotimersaww", 0x2128, 8, "raw", False),  # Warmwasser
    ("KAT16", "kat_getvitotimersoww", 0x2130, 8, "raw", False),  # Warmwasser
    ("KAT17", "kat_getvitotimermowwpumpezirku", 0x2200, 8, "raw", False),  # Warmwasser
    ("KAT18", "kat_getvitotimerdiwwpumpezirku", 0x2208, 8, "raw", False),  # Warmwasser
    ("KAT19", "kat_getvitotimermiwwpumpezirku", 0x2210, 8, "raw", False),  # Warmwasser
    ("KAT00", "kat_getvitotimerdowwpumpezirku", 0x2218, 8, "raw", False),  # Warmwasser
    ("KAT01", "kat_getvitotimerfrwwpumpezirku", 0x2220, 8, "raw", False),  # Warmwasser
    ("KAT02", "kat_getvitotimersawwpumpezirku", 0x2228, 8, "raw", False),  # Warmwasser
    ("KAT03", "kat_getvitotimersowwpumpezirku", 0x2230, 8, "raw", False),  # Warmwasser
    ("KAT04", "kat_bedienrtsoll_partya1m1", 0x2308, 1, 1, False),
    ("KAT05", "kat_ferienbeginna1m1", 0x2309, 8, "raw", False),
    ("KAT06", "kat_ferienendea1m1", 0x2311, 8, "raw", False),
    ("KAT07", "kat_externrtsolltemperatura1m1", 0x2321, 1, 1, False),
    ("KAT08", "kat_nrx_partybetrieba1m1_d", 0x2330, 1, 1, False),
    ("KAT09", "kat_nrx_sparbetrieba1m1_d", 0x2331, 1, 1, False),
    ("KAT10", "kat_hk1_kennung", 0x2520, 1, 1, False),
    ("KAT11", "kat_hk_reglervariantea1m1", 0x2521, 1, 1, False),
    ("KAT12", "kat_hk_ferienbetrieba1m1", 0x2535, 1, 1, False),
    ("KAT13", "kat_extbetriebsartenumschaltung_a1m1", 0x2549, 1, 1, False),
    ("KAT14", "kat_ka0_kennungfernbedienunga1m1", 0x27A0, 1, 1, False),  # auch: ka0_konfikennungfba1m1
    ("KAT15", "kat_ka1_gwg_sperren_fb_hk1", 0x27A1, 1, 1, False),
    ("KAT16", "kat_ka2_konfispeichervorranga1m1", 0x27A2, 1, 1, False),
    ("KAT17", "kat_ka3_konfifrostgrenzea1m1_gwg_4", 0x27A3, 1, 1, False),
    ("KAT18", "kat_ka4_konfikeinefrostschutzfunktiona1m1", 0x27A4, 1, 1, False),
    ("KAT19", "kat_ka7_konfimischersparfunktionm1", 0x27A7, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT00", "kat_kb0_konfiraumaufschaltunga1m1", 0x27B0, 1, 1, False),
    ("KAT01", "kat_kb2_konfiraumeinflussa1m1", 0x27B2, 1, 1, False),
    ("KAT02", "kat_kb5_konfiraumsommerspar_gwga1m1", 0x27B5, 1, 1, False),
    ("KAT03", "kat_kd5_konfiwirkungextba_umschaltunga1m1", 0x27D5, 1, 1, False),  # auch: kd5_wirkungextba_umschaltunga1m1
    ("KAT04", "kat_kd6_gwg_hkp1_funktion_extsperren", 0x27D6, 1, 1, False),
    ("KAT05", "kat_kd7_gwg_hkp1_funktion_extanforderung", 0x27D7, 1, 1, False),
    ("KAT06", "kat_kd8_gwg_hk1_zuordnung_ba_auf_digeingang", 0x27D8, 1, 1, False),
    ("KAT07", "kat_ke1_konfioffsetrt_solltemperatura1m1", 0x27E1, 1, 1, False),
    ("KAT08", "kat_ke2_konfirt_korrekturfernbedienunga1m1", 0x27E2, 1, 1, False),
    ("KAT09", "kat_ke5_konfikennung_d_pumpea1m1_km", 0x27E5, 1, 1, False),  # auch: ke5_konfikennung_d_pumpea1_gwg
    ("KAT10", "kat_vorlauftemperaturm1", 0x2900, 2, 0.1, True),
    ("KAT11", "kat_vorlauftemperaturstatusa1m1", 0x2904, 1, 1, False),
    ("KAT12", "kat_getvitotimermoheizenhk2", 0x3000, 8, "raw", False),  # HK2/HK3 (Mischerkreise)
    ("KAT13", "kat_getvitotimerdiheizenhk2", 0x3008, 8, "raw", False),  # HK2/HK3 (Mischerkreise)
    ("KAT14", "kat_getvitotimermiheizenhk2", 0x3010, 8, "raw", False),  # HK2/HK3 (Mischerkreise)
    ("KAT15", "kat_getvitotimerdoheizenhk2", 0x3018, 8, "raw", False),  # HK2/HK3 (Mischerkreise)
    ("KAT16", "kat_getvitotimerfrheizenhk2", 0x3020, 8, "raw", False),  # HK2/HK3 (Mischerkreise)
    ("KAT17", "kat_getvitotimersaheizenhk2", 0x3028, 8, "raw", False),  # HK2/HK3 (Mischerkreise)
    ("KAT18", "kat_getvitotimersoheizenhk2", 0x3030, 8, "raw", False),  # HK2/HK3 (Mischerkreise)
    ("KAT19", "kat_bediensparbetriebm2", 0x3302, 1, 1, False),
    ("KAT00", "kat_bedienpartybetriebm2", 0x3303, 1, 1, False),
    ("KAT01", "kat_bedienrtsolltemperaturm2", 0x3306, 1, 1, False),
    ("KAT02", "kat_bedienrtsolltemperaturreduziertm2", 0x3307, 1, 1, False),
    ("KAT03", "kat_bedienrtsoll_partym2", 0x3308, 1, 1, False),
    ("KAT04", "kat_ferienbeginnm2", 0x3309, 8, "raw", False),
    ("KAT05", "kat_ferienendem2", 0x3311, 8, "raw", False),
    ("KAT06", "kat_externrtsolltemperaturm2", 0x3321, 1, 1, False),
    ("KAT07", "kat_bedienteilba_gwgm2", 0x3323, 1, 1, False),
    ("KAT08", "kat_nrx_partybetriebm2_d", 0x3330, 1, 1, False),
    ("KAT09", "kat_nrx_sparbetriebm2_d", 0x3331, 1, 1, False),
    ("KAT10", "kat_hk_aktuellebetriebsartm2", 0x3500, 1, 1, False),  # auch: hk_frostgefahr_aktivm2
    ("KAT11", "kat_hk_raumsolltemperaturaktuellm2", 0x3500, 2, 0.1, True),
    ("KAT12", "kat_hk_reglervariantem2", 0x3521, 1, 1, False),
    ("KAT13", "kat_hk_ferienbetriebm2", 0x3535, 1, 1, False),
    ("KAT14", "kat_vt_solltemperaturm2", 0x3544, 2, 0.1, True),
    ("KAT15", "kat_extbetriebsartenumschaltung_m2", 0x3549, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT16", "kat_ka0_fernbedienungm2", 0x37A0, 1, 1, False),  # auch: ka0_konfikennungfbm2, ka0_konfikennungfernbedienungm2
    ("KAT17", "kat_ka1_gwg_sperren_fb_hk2", 0x37A1, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT18", "kat_ka2_konfispeichervorrangm2", 0x37A2, 1, 1, False),
    ("KAT19", "kat_ka3_konfifrostgrenzem2_gwg_4", 0x37A3, 1, 1, False),
    ("KAT00", "kat_ka4_konfikeinefrostschutzfunktionm2", 0x37A4, 1, 1, False),
    ("KAT01", "kat_ka5_konfsommersparschaltschwellem2", 0x37A5, 1, 1, False),
    ("KAT02", "kat_ka6_konfiabsolutsommersparm2", 0x37A6, 1, 1, False),
    ("KAT03", "kat_ka7_konfimischersparfunktionm2", 0x37A7, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT04", "kat_ka8_konfiwirkung_aufpumpe", 0x37A8, 1, 1, False),
    ("KAT05", "kat_ka9_konfihkpumpebeireduziertm2", 0x37A9, 1, 1, False),
    ("KAT06", "kat_kb0_konfiraumaufschaltungm2", 0x37B0, 1, 1, False),
    ("KAT07", "kat_kb2_konfiraumeinflussm2", 0x37B2, 1, 1, False),
    ("KAT08", "kat_kb5_konfiraumsommerspar_gwgm2", 0x37B5, 1, 1, False),
    ("KAT09", "kat_kc5_konfiminimalbegrenzungm2", 0x37C5, 1, 1, False),
    ("KAT10", "kat_kc6_konfimaxbegrenzung_vt_sollwertm2", 0x37C6, 1, 1, False),
    ("KAT11", "kat_kd3_konfineigungm2d", 0x37D3, 1, 0.1, True),  # auch: kd3_konfineigungm2
    ("KAT12", "kat_kd4_konfiniveaum2d", 0x37D4, 1, 1, False),  # auch: kd4_konfiniveaum2
    ("KAT13", "kat_kd5_konfiwirkungextba_umschaltungm2", 0x37D5, 1, 1, False),  # auch: kd5_wirkungextba_umschaltungm2
    ("KAT14", "kat_kd6_gwg_hkp2_funktion_extsperren", 0x37D6, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT15", "kat_kd7_gwg_hkp2_funktion_extanforderung", 0x37D7, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT16", "kat_kd8_gwg_hk2_zuordnung_ba_auf_digeingang", 0x37D8, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT17", "kat_ke1_konfioffsetrt_solltemperaturm2", 0x37E1, 1, 1, False),
    ("KAT18", "kat_ke2_konfirt_korrekturfernbedienungm2", 0x37E2, 1, 1, False),
    ("KAT19", "kat_ke5_konfikennung_d_pumpem2km", 0x37E5, 1, 1, False),  # auch: ke5_konfikennung_d_pumpem2_gwg
    ("KAT00", "kat_ke6_konfimaxdrehzahlm2_gwg", 0x37E6, 1, 1, False),
    ("KAT01", "kat_ke7_konfimindrehzahlm2_gwg", 0x37E7, 1, 1, False),
    ("KAT02", "kat_ke8_konfinebenbetriebm2_gwg", 0x37E8, 1, 1, False),
    ("KAT03", "kat_ke9_konfidrehzahlreduziertm2_gwg", 0x37E9, 1, 1, False),
    ("KAT04", "kat_kf1_konfitemperaturprogrammm2", 0x37F1, 1, 1, False),
    ("KAT05", "kat_kf2_konfipartyzeitgwgm2", 0x37F2, 1, 1, False),
    ("KAT06", "kat_kf8_konfistartmodtrsollredm2", 0x37F8, 1, 1, False),
    ("KAT07", "kat_kf9_konfiendemodtrsollredm2", 0x37F9, 1, 1, False),
    ("KAT08", "kat_kfa_konfiueberhoehungvtsollm2", 0x37FA, 1, 1, False),
    ("KAT09", "kat_kfb_konfidauerueberhoehungvtsollm2_gwg2010", 0x37FB, 1, 2, False),
    ("KAT10", "kat_vorlauftemperaturm2", 0x3900, 2, 0.1, True),
    ("KAT11", "kat_status_2_m2", 0x3904, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT12", "kat_hk_pumpenzustandm2", 0x3906, 1, 1, False),
    ("KAT13", "kat_vsko_scot_ces_p0", 0x4000, 1, 1, False),  # auch: vsko_scot_p0
    ("KAT14", "kat_vsko_scot_ces_p8", 0x4008, 1, 1, False),  # auch: vsko_scot_p8
    ("KAT15", "kat_vsko_scot_ces_p16", 0x4010, 1, 1, False),  # auch: vsko_scot_p16
    ("KAT16", "kat_getvitotimerdoheizenhk3", 0x4018, 8, "raw", False),  # HK2/HK3 (Mischerkreise)
    ("KAT17", "kat_vsko_scot_nec_p32", 0x4020, 1, 1, False),
    ("KAT18", "kat_getvitotimersaheizenhk3", 0x4028, 8, "raw", False),  # HK2/HK3 (Mischerkreise)
    ("KAT19", "kat_getvitotimersoheizenhk3", 0x4030, 8, "raw", False),  # HK2/HK3 (Mischerkreise)
    ("KAT00", "kat_bediensparbetriebm3", 0x4302, 1, 1, False),
    ("KAT01", "kat_bedienpartybetriebm3", 0x4303, 1, 1, False),
    ("KAT02", "kat_bedienrtsolltemperaturm3", 0x4306, 1, 1, False),
    ("KAT03", "kat_bedienrtsolltemperaturreduziertm3", 0x4307, 1, 1, False),
    ("KAT04", "kat_bedienrtsoll_partym3", 0x4308, 1, 1, False),
    ("KAT05", "kat_ferienbeginnm3", 0x4309, 8, "raw", False),
    ("KAT06", "kat_ferienendem3", 0x4311, 8, "raw", False),
    ("KAT07", "kat_externrtsolltemperaturm3", 0x4321, 1, 1, False),
    ("KAT08", "kat_bedienteilba_gwgm3", 0x4323, 1, 1, False),  # auch: getvitobetriebsarthk3
    ("KAT09", "kat_nrx_partybetriebm3_d", 0x4330, 1, 1, False),
    ("KAT10", "kat_nrx_sparbetriebm3_d", 0x4331, 1, 1, False),
    ("KAT11", "kat_hk_aktuellebetriebsartm3", 0x4500, 1, 1, False),  # auch: hk_frostgefahr_aktivm3
    ("KAT12", "kat_hk_raumsolltemperaturaktuellm3", 0x4500, 2, 0.1, True),
    ("KAT13", "kat_hk_reglervariantem3", 0x4521, 1, 1, False),
    ("KAT14", "kat_hk_ferienbetriebm3", 0x4535, 1, 1, False),
    ("KAT15", "kat_vt_solltemperaturm3", 0x4544, 2, 0.1, True),
    ("KAT16", "kat_extbetriebsartenumschaltung_m3", 0x4549, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT17", "kat_ka0_fernbedienungm3", 0x47A0, 1, 1, False),  # auch: ka0_konfikennungfbm3, ka0_konfikennungfernbedienungm3
    ("KAT18", "kat_ka1_gwg_sperren_fb_hk3", 0x47A1, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT19", "kat_ka2_konfispeichervorrangm3", 0x47A2, 1, 1, False),
    ("KAT00", "kat_ka3_konfifrostgrenzem3", 0x47A3, 1, 1, False),
    ("KAT01", "kat_ka4_konfikeinefrostschutzfunktionm3", 0x47A4, 1, 1, False),
    ("KAT02", "kat_ka5_konfsommersparschaltschwellem3", 0x47A5, 1, 1, False),
    ("KAT03", "kat_ka6_konfiabsolutsommersparm3", 0x47A6, 1, 1, False),
    ("KAT04", "kat_ka7_konfimischersparfunktionm3", 0x47A7, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT05", "kat_ka8_konfiwirkung_aufpumpe_47a8", 0x47A8, 1, 1, False),
    ("KAT06", "kat_ka9_konfihkpumpebeireduziertm3", 0x47A9, 1, 1, False),
    ("KAT07", "kat_kb0_konfiraumaufschaltungm3", 0x47B0, 1, 1, False),
    ("KAT08", "kat_kb2_konfiraumeinflussm3", 0x47B2, 1, 1, False),
    ("KAT09", "kat_kb5_konfiraumsommerspar_gwgm3", 0x47B5, 1, 1, False),
    ("KAT10", "kat_kc5_konfiminimalbegrenzungm3", 0x47C5, 1, 1, False),
    ("KAT11", "kat_kc6_konfimaxbegrenzung_vt_sollwertm3", 0x47C6, 1, 1, False),  # auch: kc6_konfimaximalbegrenzung_vt_sollwertm3
    ("KAT12", "kat_kd3_konfineigungm3d", 0x47D3, 1, 0.1, True),  # auch: kd3_konfineigungm3
    ("KAT13", "kat_kd4_konfiniveaum3d", 0x47D4, 1, 1, False),  # auch: kd4_konfiniveaum3
    ("KAT14", "kat_kd5_konfiwirkungextba_umschaltungm3", 0x47D5, 1, 1, False),  # auch: kd5_wirkungextba_umschaltungm3
    ("KAT15", "kat_kd6_gwg_hkp3_funktion_extsperren", 0x47D6, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT16", "kat_kd7_gwg_hkp3_funktion_extanforderung", 0x47D7, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT17", "kat_kd8_gwg_hk3_zuordnung_ba_auf_digeingang", 0x47D8, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT18", "kat_ke1_konfioffsetrt_solltemperaturm3", 0x47E1, 1, 1, False),
    ("KAT19", "kat_ke2_konfirt_korrekturfernbedienungm3", 0x47E2, 1, 1, False),
    ("KAT00", "kat_ke5_konfikennung_d_pumpem3km", 0x47E5, 1, 1, False),  # auch: ke5_konfikennung_d_pumpem3, ke5_konfikennung_d_pumpem3_gwg
    ("KAT01", "kat_ke6_konfidpumpemaxdrehzahlm3", 0x47E6, 1, 1, False),  # auch: ke6_konfimaxdrehzahlm3_gwg
    ("KAT02", "kat_ke7_konfidpumpemindrehzahlm3", 0x47E7, 1, 1, False),  # auch: ke7_konfimindrehzahlm3_gwg
    ("KAT03", "kat_ke8_konfidpumpedrehzahlnebenbetriebm3", 0x47E8, 1, 1, False),
    ("KAT04", "kat_ke9_konfidpumpemindrehzahlreduziertm3", 0x47E9, 1, 1, False),
    ("KAT05", "kat_kf1_konfitemperaturprogrammm3", 0x47F1, 1, 1, False),
    ("KAT06", "kat_kf2_konfipartyzeitm3", 0x47F2, 1, 1, False),
    ("KAT07", "kat_kf8_konfistartmodtrsollredm3", 0x47F8, 1, 1, False),
    ("KAT08", "kat_kf9_konfiendemodtrsollredm3", 0x47F9, 1, 1, False),
    ("KAT09", "kat_kfa_konfiueberhoehungvtsollm3", 0x47FA, 1, 1, False),
    ("KAT10", "kat_kfb_konfidauerueberhoehungvtsollm3_gwg2010", 0x47FB, 1, 2, False),
    ("KAT11", "kat_vorlauftemperaturm3", 0x4900, 2, 0.1, True),
    ("KAT12", "kat_status_2_m3", 0x4904, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT13", "kat_hk_pumpenzustandm3", 0x4906, 1, 1, False),
    ("KAT14", "kat_tiefpasstemperaturwert_ats", 0x5525, 2, 0.1, True),
    ("KAT15", "kat_gwg_flamme1", 0x55DD, 1, 1, False),
    ("KAT16", "kat_nachheizunterdrueckung", 0x55FE, 1, 1, False),
    ("KAT17", "kat_k06_konfiktmaxgwg", 0x5706, 1, 1, False),
    ("KAT18", "kat_neptun_ueberwachung_minumlauf", 0x571F, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT19", "kat_k28_konfiintervallzuendung", 0x5728, 1, 1, False),
    ("KAT00", "kat_k38_konfifehlerbytegfa", 0x5738, 1, 1, False),
    ("KAT01", "kat_bedien_ww_solltemperatur", 0x6300, 1, 1, False),
    ("KAT02", "kat_ww_solltemperaturaktuell", 0x6500, 2, 0.1, True),
    ("KAT03", "kat_ww_status_nr1", 0x650A, 1, 1, False),
    ("KAT04", "kat_speicherladepumpe", 0x6513, 1, 1, False),
    ("KAT05", "kat_km_error_vitosolic", 0x6550, 1, 1, False),
    ("KAT06", "kat_solarnachlade", 0x6551, 1, 1, False),  # Solarmodul SM1
    ("KAT07", "kat_solarpumpe", 0x6552, 1, 1, False),  # Solarmodul SM1
    ("KAT08", "kat_solarwaerme", 0x6560, 4, 1, False),  # Solarmodul SM1
    ("KAT09", "kat_solarkollektortemperatur", 0x6564, 2, 0.1, True),  # Solarmodul SM1
    ("KAT10", "kat_solarspeichertemperatur", 0x6566, 2, 0.1, True),  # Solarmodul SM1
    ("KAT11", "kat_solarstunden", 0x6568, 2, 1, False),  # Solarmodul SM1
    ("KAT12", "kat_k56_konfiww_solltempbereichgwg", 0x6756, 1, 1, False),
    ("KAT13", "kat_k58_konfiww_solltemperatur2", 0x6758, 1, 1, False),
    ("KAT14", "kat_k59_konfiww_einschaltoffset", 0x6759, 1, 1, False),
    ("KAT15", "kat_k5b_konfianbindungspeicher", 0x675B, 1, 1, False),
    ("KAT16", "kat_k5e_gwg_ext_sperren_slp", 0x675E, 1, 1, False),
    ("KAT17", "kat_k5f_gwg_ext_anfordern_slp", 0x675F, 1, 1, False),
    ("KAT18", "kat_k60_konfiww_gwg_kesseloffset", 0x6760, 1, 1, False),
    ("KAT19", "kat_k62_konfilpumpenachlauf_gwg", 0x6762, 1, 1, False),
    ("KAT00", "kat_k65_konfibauartumschaltventil_d", 0x6765, 1, 1, False),  # auch: k65_konfibauartumschaltventil
    ("KAT01", "kat_k67_konfiww_soll3", 0x6767, 1, 1, False),
    ("KAT02", "kat_k6c_konfidrehzahlww", 0x676C, 1, 1, False),
    ("KAT03", "kat_k6d_konfianzapffunktion", 0x676D, 1, 1, False),
    ("KAT04", "kat_k6f_konfibegrenzungww", 0x676F, 1, 1, False),
    ("KAT05", "kat_k71_konfizpumpebeiww_soll1", 0x6771, 1, 1, False),
    ("KAT06", "kat_k72_konfizpumpebeiww_soll2", 0x6772, 1, 1, False),
    ("KAT07", "kat_k73_konfizpumpeintervallfreigabe", 0x6773, 1, 1, False),
    ("KAT08", "kat_bedienteil_sw_index", 0x7330, 1, 1, False),
    ("KAT09", "kat_relaistestgwg2010", 0x7500, 1, 1, False),
    ("KAT10", "kat_getvitostoerung2", 0x7510, 9, "raw", False),
    ("KAT11", "kat_getvitostoerung3", 0x7519, 9, "raw", False),
    ("KAT12", "kat_getvitostoerung4", 0x7522, 9, "raw", False),
    ("KAT13", "kat_getvitostoerung5", 0x752B, 9, "raw", False),
    ("KAT14", "kat_getvitostoerung6", 0x7534, 9, "raw", False),
    ("KAT15", "kat_getvitostoerung7", 0x753D, 9, "raw", False),
    ("KAT16", "kat_getvitostoerung8", 0x7546, 9, "raw", False),
    ("KAT17", "kat_getvitostoerung9", 0x754F, 9, "raw", False),
    ("KAT18", "kat_getvitostoerung10", 0x7558, 9, "raw", False),
    ("KAT19", "kat_letzteintervallwartung", 0x756C, 4, "raw", False),
    ("KAT00", "kat_letztebrennerwartung", 0x7570, 4, "raw", False),
    ("KAT01", "kat_fehlerhisfa01", 0x7590, 9, "raw", False),
    ("KAT02", "kat_fehlerhisfa02", 0x7599, 9, "raw", False),
    ("KAT03", "kat_fehlerhisfa03", 0x75A2, 9, "raw", False),
    ("KAT04", "kat_fehlerhisfa04", 0x75AB, 9, "raw", False),
    ("KAT05", "kat_fehlerhisfa05", 0x75B4, 9, "raw", False),
    ("KAT06", "kat_fehlerhisfa06", 0x75BD, 9, "raw", False),
    ("KAT07", "kat_fehlerhisfa07", 0x75C6, 9, "raw", False),
    ("KAT08", "kat_fehlerhisfa08", 0x75CF, 9, "raw", False),
    ("KAT09", "kat_fehlerhisfa09", 0x75D8, 9, "raw", False),
    ("KAT10", "kat_fehlerhisfa10", 0x75E1, 9, "raw", False),
    ("KAT11", "kat_fehlerhisfa11", 0x75EA, 9, "raw", False),
    ("KAT12", "kat_fehlerhisfa12", 0x75F3, 9, "raw", False),
    ("KAT13", "kat_fehlerhisfa13", 0x75FC, 9, "raw", False),
    ("KAT14", "kat_fehlerhisfa14", 0x7605, 9, "raw", False),
    ("KAT15", "kat_fehlerhisfa15", 0x760E, 9, "raw", False),
    ("KAT16", "kat_fehlerhisfa16", 0x7617, 9, "raw", False),
    ("KAT17", "kat_fehlerhisfa17", 0x7620, 9, "raw", False),
    ("KAT18", "kat_fehlerhisfa18", 0x7629, 9, "raw", False),
    ("KAT19", "kat_fehlerhisfa19", 0x7632, 9, "raw", False),
    ("KAT00", "kat_fehlerhisfa20", 0x763B, 9, "raw", False),
    ("KAT01", "kat_gfa_kennung", 0x7650, 1, 1, False),
    ("KAT02", "kat_ks_karte_gwg_kennung", 0x7656, 1, 1, False),  # auch: ks_karte_gwg_rev_f, ks_karte_gwg_rev_r, ks_karte_gwg_typ, ks_karte_gwg_typ1
    ("KAT03", "kat_ausgang_hkp_m2", 0x7665, 1, 1, False),  # HK2/HK3 (Mischerkreise); auch: hkp_m2drehzahl
    ("KAT04", "kat_ausgang_hkp_m3", 0x7667, 1, 1, False),  # HK2/HK3 (Mischerkreise); auch: hkp_m3drehzahl
    ("KAT05", "kat_neptun_paramfoerderhoehe", 0x7688, 2, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT06", "kat_k01_konfianlagentypgwg", 0x7701, 1, 1, False),
    ("KAT07", "kat_k2a_konfikennungats1_neptun_2012", 0x772A, 1, 1, False),
    ("KAT08", "kat_k2d_konfikennungstrs1", 0x772D, 1, 1, False),  # auch: neptun_konfi_strs1
    ("KAT09", "kat_k32_gwg_kennung_am1", 0x7732, 1, 1, False),
    ("KAT10", "kat_k33_gwg_funktionausgang1_am1", 0x7733, 1, 1, False),
    ("KAT11", "kat_k34_gwg_funktionausgang2_am1", 0x7734, 1, 1, False),
    ("KAT12", "kat_k35_gwg_kennung_ea1", 0x7735, 1, 1, False),
    ("KAT13", "kat_k36_gwg_funktionausgang1_ea1", 0x7736, 1, 1, False),
    ("KAT14", "kat_neptun_funktionausgang28", 0x7739, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT15", "kat_k3a_gwg_funktioneingang1_ea1", 0x773A, 1, 1, False),
    ("KAT16", "kat_k3b_gwg_funktioneingang2_ea1", 0x773B, 1, 1, False),
    ("KAT17", "kat_k3c_gwg_funktioneingang3_ea1", 0x773C, 1, 1, False),
    ("KAT18", "kat_k3d_gwg_zplaufzeit_kurzzeitbetrieb", 0x773D, 1, 1, False),
    ("KAT19", "kat_k3e_gwg_funktion_intpumpe_extsperren", 0x773E, 1, 1, False),
    ("KAT00", "kat_k3f_gwg_funktion_intpumpe_extanforder", 0x773F, 1, 1, False),
    ("KAT01", "kat_k50_reglervariante", 0x7750, 1, 1, False),
    ("KAT02", "kat_k51_konfihydrweicheintpumpe", 0x7751, 1, 1, False),
    ("KAT03", "kat_k52_konfiweiche", 0x7752, 1, 1, False),
    ("KAT04", "kat_k53_rangierungd", 0x7753, 1, 1, False),  # auch: k53_rangierung
    ("KAT05", "kat_k54_solar_gwg_2010_info", 0x7754, 1, 1, False),  # Solarmodul SM1; auch: k54_solar_gwg_2010
    ("KAT06", "kat_k76_gwgikommunikationsmodul_d", 0x7776, 1, 1, False),  # auch: k76_kommunikationsmodul_gwg
    ("KAT07", "kat_k77_konfivi_teilnehmernummerv100_v300_d", 0x7777, 1, 1, False),  # auch: k77_konfivi_teilnehmernummerv100_v300
    ("KAT08", "kat_k78_konfinvkommunikationlonv100gc1", 0x7778, 1, 1, False),  # LON-Bus
    ("KAT09", "kat_k79_konfifehlermanagerv100_v050_d", 0x7779, 1, 1, False),  # auch: k79_konfifehlermanagerv300_v333
    ("KAT10", "kat_k7b_konfifunktionuhrsenden_3", 0x777B, 1, 1, False),  # auch: k7b_konfi_funktionuhrsenden
    ("KAT11", "kat_k80_konfifehlerdelay", 0x7780, 1, 5, False),
    ("KAT12", "kat_k81_konfifunktionuhr", 0x7781, 1, 1, False),  # auch: k81_konfi_funktionuhr_d
    ("KAT13", "kat_k88_konficelsiusfahrenheit", 0x7788, 1, 1, False),
    ("KAT14", "kat_k8a_konfianzeigebedingungenaktiv", 0x778A, 1, 1, False),
    ("KAT15", "kat_k8b_konfieeprom_status", 0x778B, 1, 1, False),
    ("KAT16", "kat_k8c_konfisw_standnr_msb", 0x778C, 1, 1, False),
    ("KAT17", "kat_k8d_konfisw_standnr_lsb", 0x778D, 1, 1, False),
    ("KAT18", "kat_k8e_i2c_fehlereeprom_gwg", 0x778E, 1, 1, False),
    ("KAT19", "kat_k90_konfizeitkonstaussentemperatur", 0x7790, 1, 1, False),
    ("KAT00", "kat_k93_konfiscotkorrekturabgaslaenge", 0x7793, 1, 1, False),
    ("KAT01", "kat_k95_kennungdekatelm", 0x7795, 1, 1, False),  # auch: k95_kennungvitocom100
    ("KAT02", "kat_k97_konfi_aussentemperatur", 0x7797, 1, 1, False),  # auch: konfiverwendungaussentemperatur
    ("KAT03", "kat_k98_konfivi_anlagennummer_d", 0x7798, 1, 1, False),  # auch: k98_konfivi_anlagennummer
    ("KAT04", "kat_k9b_konfivt_solltemperaturexternv100_v333", 0x779B, 1, 1, False),  # auch: k9b_konfivt_solltemperaturexternv300
    ("KAT05", "kat_k9c_konfireceiveheartbeat", 0x779C, 1, 1, False),
    ("KAT06", "kat_k9f_konfidtkmischerkreise", 0x779F, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT07", "kat_neptun_hydraulischer_abgleich_bytes", 0x7950, 18, "raw", False),  # Neptun (Pumpe/Hydraulik)
    ("KAT08", "kat_neptun_hydraulischer_abgleich", 0x7950, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT09", "kat_neptun_interne_pumpe_drehzahl", 0x7951, 1, 1, False),  # Neptun (Pumpe/Hydraulik); auch: neptun_interne_pumpe
    ("KAT10", "kat_neptun_zp_drehzahl", 0x7953, 1, 1, False),  # Neptun (Pumpe/Hydraulik); auch: neptun_zp
    ("KAT11", "kat_neptun_slp_drehzahl", 0x7955, 1, 1, False),  # Neptun (Pumpe/Hydraulik); auch: neptun_slp
    ("KAT12", "kat_neptun_lp_drehzahl", 0x7957, 1, 1, False),  # Neptun (Pumpe/Hydraulik); auch: neptun_lp
    ("KAT13", "kat_neptun_umschaltventil", 0x7959, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT14", "kat_neptun_hkp1_drehzahl", 0x795A, 1, 1, False),  # Neptun (Pumpe/Hydraulik); auch: neptun_hkp1
    ("KAT15", "kat_neptun_hkp2_drehzahl", 0x795C, 1, 1, False),  # HK2/HK3 (Mischerkreise); auch: neptun_hkp2
    ("KAT16", "kat_neptun_hkp3_drehzahl", 0x795E, 1, 1, False),  # HK2/HK3 (Mischerkreise); auch: neptun_hkp3
    ("KAT17", "kat_neptun_mischer_hk2", 0x7960, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT18", "kat_neptun_mischer_hk3", 0x7961, 1, 1, False),  # HK2/HK3 (Mischerkreise)
    ("KAT19", "kat_bauartwarmwasser", 0x8851, 1, 1, False),
    ("KAT00", "kat_gwg_8853_brennertyp", 0x8853, 1, 1, False),
    ("KAT01", "kat_gwg_absolutbegrmaxwwleistung", 0x885C, 1, 1, False),
    ("KAT02", "kat_gwg_absolutbegrmaxheizleistung", 0x885D, 1, 1, False),
    ("KAT03", "kat_neptun_wwsoll_zweiter_grenzwert", 0x885E, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT04", "kat_neptun_auswertung_pumpenfehler", 0x88DF, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT05", "kat_neptun_komfortfunktion_kwh", 0x88E0, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT06", "kat_neptun_alz_ueberwachung_mindestumlauf", 0x88E1, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT07", "kat_neptun_volumenstromgrenzwert_frost", 0x88E2, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT08", "kat_neptun_brennerlaufzeit_teillast_unten", 0x88E5, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT09", "kat_neptun_brennerstillstandszeit_teillast_unten", 0x88E6, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT10", "kat_neptun_ueberwachung_alz_agts", 0x88E7, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT11", "kat_neptun_flowsensortyp", 0x88E8, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT12", "kat_neptun_vgrenzeredbrleistung", 0x88E9, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT13", "kat_neptun_vgrenzebrennerblockade", 0x88EA, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT14", "kat_neptun_alz_fkt_ausgang28", 0x88EB, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT15", "kat_neptun_verwendung_ausgang28", 0x88EC, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT16", "kat_neptun_paramvgrenzehystbrennerblockade", 0x88ED, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT17", "kat_neptun_paramvgrenzehystredbrleistung", 0x88EE, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT18", "kat_neptun_paramvgrenzefreigabesp", 0x88EF, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT19", "kat_neptun_paramvgrenzehystfreigabesp", 0x88F0, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT00", "kat_neptun_paramktgwtl", 0x88F1, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT01", "kat_neptun_brennerlaufzeitzeit_teillast_oben", 0x88F2, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT02", "kat_neptun_brennerstillstandszeit_teillast_oben", 0x88F3, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT03", "kat_neptun_differenztemperatur1", 0x88F6, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT04", "kat_neptun_differenztemperatur2", 0x88F7, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT05", "kat_neptun_gwgf8", 0x88F8, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT06", "kat_neptun_gwgf9", 0x88F9, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT07", "kat_neptun_gwgfa", 0x88FA, 1, 1, False),  # Neptun (Pumpe/Hydraulik)
    ("KAT08", "kat_node_domain", 0xA000, 6, "raw", False),  # LON-Bus
    ("KAT09", "kat_node_node", 0xA000, 1, 1, False),  # LON-Bus; auch: node_subnet
    ("KAT10", "kat_neuron_id", 0xA009, 6, "raw", False),
    ("KAT11", "kat_sachnummer_lon", 0xA011, 7, "raw", False),  # LON-Bus
    ("KAT12", "kat_sachnummer_87c652", 0xA03D, 7, "raw", False),
    ("KAT13", "kat_ncinetconfig1", 0xA102, 1, 1, False),
    ("KAT14", "kat_nvotimeset_jahr", 0xA12B, 2, 1, False),  # LON-Bus
    ("KAT15", "kat_nvotimeset_minute", 0xA12B, 1, 1, False),  # LON-Bus; auch: nvotimeset_monat, nvotimeset_sekunde, nvotimeset_stunde, nvotimeset_tag
    ("KAT16", "kat_nvoalarm_anlagennummer", 0xA132, 1, 1, False),  # LON-Bus; auch: nvoalarm_fehlercode, nvoalarm_fehlermanager, nvoalarm_fehlermanager_teilnehmerliste, nvoalarm_minute, nvoalarm_monat, nv
    ("KAT17", "kat_nvoalarm_jahr", 0xA132, 2, 1, False),  # LON-Bus
    ("KAT18", "kat_nvooatemp", 0xA14F, 2, 0.01, True),  # LON-Bus
    ("KAT19", "kat_nvoboilerstate_blr_value", 0xA305, 1, 0.5, False),  # LON-Bus
    ("KAT00", "kat_nviprodcmd_cfdm_state", 0xA380, 1, 1, False),  # LON-Bus
    ("KAT01", "kat_nviprodcmd_cfdm_value", 0xA380, 1, 0.5, False),  # LON-Bus
    ("KAT02", "kat_nviapplicmode_cfdm", 0xA382, 1, 1, False),  # LON-Bus
    ("KAT03", "kat_nvisetpoint_cfdm", 0xA383, 2, 0.01, True),  # LON-Bus
    ("KAT04", "kat_nvoeffectsetpt_cfdm", 0xA391, 2, 0.01, True),  # LON-Bus
    ("KAT05", "kat_nvosupplytemp_cfdm", 0xA393, 2, 0.01, True),  # LON-Bus
    ("KAT06", "kat_nvoprodcstate_fehler_cfdm", 0xA395, 1, 1, False),  # LON-Bus; auch: nvoprodcstate_hartesperre_cfdm, nvoprodcstate_sp_cfdm, nvoprodcstate_speicher_cfdm
    ("KAT07", "kat_nvidhwc_setpt", 0xA3C0, 2, 0.01, True),  # LON-Bus
    ("KAT08", "kat_nvidhwc_applicmode", 0xA3C2, 1, 1, False),  # LON-Bus
    ("KAT09", "kat_nvodhwc_acttemp", 0xA3C3, 2, 0.01, True),  # LON-Bus
    ("KAT10", "kat_nvodhwc_effsetpt", 0xA3C5, 2, 0.01, True),  # LON-Bus
    ("KAT11", "kat_nvihcc1_applicmode", 0xA400, 1, 1, False),  # LON-Bus
    ("KAT12", "kat_nvihcc1_spacesetpt", 0xA401, 2, 0.01, True),  # LON-Bus
    ("KAT13", "kat_nvihcc1_flowsetpt", 0xA403, 2, 0.01, True),  # LON-Bus
    ("KAT14", "kat_nvohcc1_unitstate", 0xA405, 1, 1, False),  # LON-Bus
    ("KAT15", "kat_nvohcc1_effroomsetpt", 0xA406, 2, 0.01, True),  # LON-Bus
    ("KAT16", "kat_nvihcc2_applicmode", 0xA440, 1, 1, False),  # LON-Bus
    ("KAT17", "kat_nvihcc2_spacesetpt", 0xA441, 2, 0.01, True),  # LON-Bus
    ("KAT18", "kat_nvihcc2_flowsetpt", 0xA443, 2, 0.01, True),  # LON-Bus
    ("KAT19", "kat_nvohcc2_unitstate", 0xA445, 1, 1, False),  # LON-Bus
    ("KAT00", "kat_nvohcc2_effroomsetpt", 0xA446, 2, 0.01, True),  # LON-Bus
    ("KAT01", "kat_nvihcc3_applicmode", 0xA480, 1, 1, False),  # LON-Bus
    ("KAT02", "kat_nvihcc3_spacesetpt", 0xA481, 2, 0.01, True),  # LON-Bus
    ("KAT03", "kat_nvihcc3_flowsetpt", 0xA483, 2, 0.01, True),  # LON-Bus
    ("KAT04", "kat_nvohcc3_unitstate", 0xA485, 1, 1, False),  # LON-Bus
    ("KAT05", "kat_nvohcc3_effroomsetpt", 0xA486, 2, 0.01, True),  # LON-Bus
    ("KAT06", "kat_gwg_km_sachnr_solarmodul", 0xC000, 7, "utf8", False),  # Solarmodul SM1
    ("KAT07", "kat_gwg_km_sachnr_ea1", 0xC007, 7, "utf8", False),
    ("KAT08", "kat_gwg_km_sachnr_am1", 0xC00E, 7, "utf8", False),
    ("KAT09", "kat_gwg_km_sachnr_dap1", 0xC015, 7, "utf8", False),
    ("KAT10", "kat_gwg_km_sachnr_mischer_hk2", 0xC023, 7, "utf8", False),  # HK2/HK3 (Mischerkreise)
    ("KAT11", "kat_gwg_km_sachnr_mischer_hk3", 0xC02A, 7, "utf8", False),  # HK2/HK3 (Mischerkreise)
    ("KAT12", "kat_gwg_km_zusatzdaten_sm1", 0xC100, 16, "raw", False),
    ("KAT13", "kat_gwg_km_zusatzdaten_ea1", 0xC110, 16, "raw", False),
    ("KAT14", "kat_gwg_km_zusatzdaten_am1", 0xC120, 16, "raw", False),
    ("KAT15", "kat_gwg_km_zusatzdaten_dap1", 0xC130, 16, "raw", False),
    ("KAT16", "kat_gwg_km_zusatzdaten_dap2", 0xC140, 16, "raw", False),
    ("KAT17", "kat_gwg_km_zusatzdaten_mischer_hk2", 0xC150, 16, "raw", False),  # HK2/HK3 (Mischerkreise)
    ("KAT18", "kat_gwg_km_zusatzdaten_mischer_hk3", 0xC160, 16, "raw", False),  # HK2/HK3 (Mischerkreise)
    ("KAT19", "kat_sm1_k00_einschalt_kkpumpe", 0xCF00, 1, 1, False),  # Solarmodul SM1
    ("KAT00", "kat_sm1_k01_ausschalt_kkpumpe", 0xCF01, 1, 1, False),  # Solarmodul SM1
    ("KAT01", "kat_sm1_k02_drehzahlsteuerung", 0xCF02, 1, 1, False),  # Solarmodul SM1
    ("KAT02", "kat_sm1_k03_sollwert_dt_regler", 0xCF03, 1, 1, False),  # Solarmodul SM1
    ("KAT03", "kat_sm1_k04_reglerverst_rkung_dt_regler", 0xCF04, 1, 1, False),  # Solarmodul SM1
    ("KAT04", "kat_sm1_k05_min_pumpendrehzahl", 0xCF05, 1, 1, False),  # Solarmodul SM1
    ("KAT05", "kat_sm1_k06_max_pumpendrehzahl", 0xCF06, 1, 1, False),  # Solarmodul SM1
    ("KAT06", "kat_sm1_k07_intervallfunktion", 0xCF07, 1, 1, False),  # Solarmodul SM1
    ("KAT07", "kat_sm1_k08_speichermaximaltemperatur", 0xCF08, 1, 1, False),  # Solarmodul SM1
    ("KAT08", "kat_sm1_k09_kollektormaximaltemperatur", 0xCF09, 1, 1, False),  # Solarmodul SM1
    ("KAT09", "kat_sm1_k0a_stagnationszeitreduzierung", 0xCF0A, 1, 1, False),  # Solarmodul SM1
    ("KAT10", "kat_sm1_k0b_kollektorfrostschutzfunktion", 0xCF0B, 1, 1, False),  # Solarmodul SM1
    ("KAT11", "kat_sm1_k0c_delta_t_berwachung", 0xCF0C, 1, 1, False),  # Solarmodul SM1
    ("KAT12", "kat_sm1_k0d_nachtzirkulations_berwachung", 0xCF0D, 1, 1, False),  # Solarmodul SM1
    ("KAT13", "kat_sm1_k0e_funktionskontrolle_solarertrag", 0xCF0E, 1, 1, False),  # Solarmodul SM1
    ("KAT14", "kat_sm1_k0f_volumenstrom_max_drehzahl", 0xCF0F, 1, 0.1, True),  # Solarmodul SM1
    ("KAT15", "kat_sm1_k10_zieltemperaturregelung", 0xCF10, 1, 1, False),  # Solarmodul SM1
    ("KAT16", "kat_sm1_k11_speichersolltemperatur", 0xCF11, 1, 1, False),  # Solarmodul SM1
    ("KAT17", "kat_sm1_k12_kollektorminimaltemperatur", 0xCF12, 1, 1, False),  # Solarmodul SM1
    ("KAT18", "kat_sm1_k20_nrx_erweiterte_regelungsfunktion", 0xCF20, 1, 1, False),  # Solarmodul SM1
    ("KAT19", "kat_sm1_k22_nrx_einschaltpunkt_dt2_regler", 0xCF22, 1, 1, False),  # Solarmodul SM1
    ("KAT00", "kat_sm1_k23_ausschaltpunkt_dt2_regler", 0xCF23, 1, 1, False),  # Solarmodul SM1; auch: sm1_k23_nrx_ausschaltpunkt_dt2_regler
    ("KAT01", "kat_sm1_k24_einschalttemp_thermostat", 0xCF24, 1, 1, False),  # Solarmodul SM1; auch: sm1_k24_nrx_einschalttemp_thermostat
    ("KAT02", "kat_sm1_k25_ausschalttemp_thermostat", 0xCF25, 1, 1, False),  # Solarmodul SM1; auch: sm1_k25_nrx_ausschalttemp_thermostat
    ("KAT03", "kat_sm1_k26_nrx_pendelladung", 0xCF26, 1, 1, False),  # Solarmodul SM1; auch: sm1_k26_pendelladung
    ("KAT04", "kat_sm1_k27_nrx_pendelladezeit", 0xCF27, 1, 1, False),  # Solarmodul SM1; auch: sm1_k27_pendelladezeit
    ("KAT05", "kat_sm1_k28_nrx_pendelpausenzeit", 0xCF28, 1, 1, False),  # Solarmodul SM1; auch: sm1_k28_pendelpausenzeit
    ("KAT06", "kat_nrx_solarertrag_0", 0xCF30, 4, 1, False),  # Solarmodul SM1; auch: nrx_solarertrag_1, nrx_solarertrag_2, nrx_solarertrag_3, nrx_solarertrag_4, nrx_solarertrag_5, nrx_solarertrag_6, nrx_so
    ("KAT07", "kat_sm1_digitalausgang_22_gwg_laufzeit", 0xCF90, 4, 0.00027777778, False),  # Solarmodul SM1
    ("KAT08", "kat_sm1_digitalausgang_22_gwg", 0xCF90, 4, 1, False),  # Solarmodul SM1
    ("KAT09", "kat_sm1_digitalausgang_22_status_gwg", 0xCF90, 20, "raw", False),  # Solarmodul SM1; auch: sm1_sensor_10_status_gwg, sm1_sensor_10_status_verwendet_gwg, sm1_sensor_7_status_gwg, sm1_sensor_7_status_verwendet_gwg
    ("KAT10", "kat_sm1_sensor_10_gwg", 0xCF90, 2, 0.1, True),  # Solarmodul SM1; auch: sm1_sensor_7_gwg
    ("KAT11", "kat_hwherstellnrregelung", 0xF000, 16, "raw", False),
]

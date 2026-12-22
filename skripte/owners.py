# owner per topic, (name, sicher?)  sicher = from Patrick's rule directly
P,M,I,L='Patrick','Martin','Iuliia','Luyang'
O={
# Pipeline -> Martin (Patrick)
**{k:(M,1) for k in ['standort','gebaeude','wohnungsmix','grundrisse','moeblierung','tragwerk']},
# Werkzeuge
'design-studio':(M,0),'apartment-mix':(I,1),'furnisher':(I,1),'structure-check':(P,1),'archiv':(M,0),
# Modelle
'layout-generator':(L,1),'structure-surrogate':(P,1),'ki-entwurf':(M,1),'gradientensuche':(P,0),
# Regeln
'raster':(M,0),'kerne-stuetzen':(M,0),'24-kriterien':(L,0),'fassadenregel':(M,0),'regeln-aufteilung':(I,0),
# Kennwerte
'bewertung-optionen':(I,0),'moeblierungsscore':(I,1),'ausnutzung-p99':(P,1),'tageslicht':(L,0),'schaechte':(M,0),'flaecheneffizienz':(L,0),'material':(P,0),
# Daten
'berlin-daten':(M,0),'swiss-dwellings':(I,0),'fe-trainingslayouts':(P,1),'howoge':(I,0),'neufert':(I,1),
# Grenzen
'kein-nachweis':(P,0),'ein-aufbau':(P,0),'groesse-form':(P,0),'nur-berlin':(M,0),'ohne-architekt':(L,0),'modell-nicht-gueltig':(I,0),
# Projekt
'partner-foerderung':(P,0),'personen':(P,0),'papers':(M,1),'lizenzen':(M,0),'verfuegbarkeit':(M,0),
}

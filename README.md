# Temperatur-Widerstand-Rechner

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![GUI](https://img.shields.io/badge/GUI-Tkinter-FF6F00)](https://docs.python.org/3/library/tkinter.html)
[![Lizenz](https://img.shields.io/badge/Lizenz-CC%20BY--NC%204.0-lightgrey)](https://creativecommons.org/licenses/by-nc/4.0/)
[![Plattform](https://img.shields.io/badge/Plattform-Windows%20%7C%20Linux%20%7C%20macOS-blue)]()
[![Status](https://img.shields.io/badge/Status-stabil-success)]()

Interaktiver Rechner zur Temperaturabhaengigkeit ohmscher Widerstaende
nach der linearen Beziehung **R(T) = R₀ · (1 + α · Δϑ)**.

---

## Inhaltsverzeichnis

- [Features](#features)
- [Schaltung](#schaltung)
- [Mathematische Grundlagen](#mathematische-grundlagen)
- [Materialien](#materialien)
- [R(T)-Diagramm](#rt-diagramm)
- [Ordnerstruktur](#ordnerstruktur)
- [Installation](#installation)
- [Verwendung](#verwendung)
- [Lizenz](#lizenz)

---

## Features

- Berechnung **jeder** der sieben Groessen aus den jeweils benoetigten anderen:
  - Temperaturkoeffizient 1. Ordnung **α** in K⁻¹
  - **Temperatur 1**, **Temperatur 2**, **Temperaturdifferenz Δϑ** in °C
  - **R₁**, **R₂**, **Widerstandsaenderung ΔR** in Ω
- Lineares Modell **R(T) = R₀ · (1 + α · Δϑ)** — geeignet fuer reine Metalle
  in einem moderaten Temperaturbereich (typ. -50 °C … +200 °C).
- **Hochpraezise Dezimalarithmetik** ueber `decimal` mit 30 Stellen Praezision —
  keine Rundungsfehler bei Zwischenschritten.
- **Automatische Hilfsberechnungen**: aus zwei Temperaturen wird Δϑ ermittelt,
  aus zwei Widerstaenden ΔR, und umgekehrt.
- **Eingabe von α** mit Mantisse + Zehnerexponent (Auswahl -10 … -1).
- Schaltflaeche **„Erklaeren"**: oeffnet ein Fenster mit Grundformel,
  umgeformter Formel und Zwischenschritten der zuletzt durchgefuehrten Rechnung.
- Schaltflaeche **„Beispiel"**: zeigt einen vollstaendig durchgerechneten
  Loesungsweg mit Beispielwerten.
- Konfigurierbare **signifikante Stellen** fuer die Ergebnisanzeige.
- Saubere, deutsche Benutzeroberflaeche mit **Tkinter** — keine externen
  GUI-Bibliotheken erforderlich.

> **Hinweis zum Modell:** Das Programm verwendet ausschliesslich die
> *lineare* Naeherung 1. Ordnung. Fuer Halbleiter (NTC/PTC) und sehr grosse
> Temperaturhuebe ist zusaetzlich der quadratische Term β · Δϑ²
> erforderlich; dieser ist in dieser Version *nicht* implementiert.

---

## Schaltung

![Schaltung: temperaturabhaengiger Widerstand mit Thermometer](docs/circuit.png)

Ein einzelner Widerstand zwischen den Klemmen **A** und **B**, dessen Wert
sich mit der Temperatur **T** aendert. Der Bezugswert **R₀** wird bei der
Bezugstemperatur **T₀** (typisch 20 °C) gemessen.

---

## Mathematische Grundlagen

### Lineare Form (im Programm implementiert)

```
R(T) = R₀ · (1 + α · Δϑ)
```

mit

| Symbol | Bedeutung                                 | Einheit |
|:------:|-------------------------------------------|:-------:|
| R(T)   | Widerstand bei Temperatur T               | Ω       |
| R₀     | Widerstand bei Bezugstemperatur T₀        | Ω       |
| α      | Temperaturkoeffizient 1. Ordnung          | K⁻¹     |
| Δϑ     | Temperaturdifferenz T − T₀                | K bzw. °C |

Daraus folgen die im Rechner hinterlegten Umstellungen:

| gesuchte Groesse | Formel                                  |
|------------------|-----------------------------------------|
| **R₂**           | `R₂ = R₁ · (1 + α · Δϑ)`                |
| **R₁**           | `R₁ = R₂ / (1 + α · Δϑ)`                |
| **ΔR**           | `ΔR = α · R₁ · Δϑ`                      |
| **α**            | `α  = ΔR / (R₁ · Δϑ)`                   |
| **Δϑ**           | `Δϑ = ΔR / (α · R₁)`                    |
| **T₂**           | `T₂ = T₁ + Δϑ`                          |
| **T₁**           | `T₁ = T₂ − Δϑ`                          |

### Quadratische Form (zur Information)

Fuer hohe Temperaturen oder Halbleiter wird die Naeherung um den
quadratischen Term **β** erweitert:

```
R(T) = R₀ · (1 + α · Δϑ + β · Δϑ²)
```

Diese Form ist in der aktuellen Programmversion **nicht** implementiert.

---

## Materialien

Das Programm enthaelt **keine** fest hinterlegte Materialdatenbank — der
Anwender gibt α frei ein. Zur Orientierung sind hier die typischen
Tabellenwerte fuer α bei einer Bezugstemperatur von **20 °C** aufgefuehrt:

| Material       | α in 10⁻³ K⁻¹ | Bemerkung                                |
|----------------|--------------:|------------------------------------------|
| Silber (Ag)    |       +3.80   | bester elektrischer Leiter               |
| Kupfer (Cu)    |       +3.93   | Standardleiter in Installation und Wicklungen |
| Aluminium (Al) |       +3.77   | Freileitungen, Kuehlkoerper              |
| Wolfram (W)    |       +4.50   | Gluehwendeln                             |
| Eisen (Fe)     |       +5.00   | Magnetkreise, Heizwiderstaende           |
| Konstantan     |       +0.04   | nahezu temperaturunabhaengig (Messwiderstaende) |
| Kohle          |       −0.45   | NTC-Verhalten                            |

> Die Werte stammen aus klassischen Tabellenwerken der Elektrotechnik
> (z. B. *Tabellenbuch Elektrotechnik*, Europa-Lehrmittel) und dienen
> ausschliesslich zur Veranschaulichung im Diagramm `docs/r_vs_t.png`.

---

## R(T)-Diagramm

Relativer Widerstand **R / R₀** als Funktion der Temperaturdifferenz
**Δϑ = T − T₀** (T₀ = 20 °C) fuer die o. g. Materialien.
Die rechte Achse zeigt zusaetzlich den Absolutwert fuer ein Beispiel
mit **R₀ = 100 Ω**.

![R/R0 als Funktion von Delta T](docs/r_vs_t.png)

Reproduzierbar erzeugt durch `python docs/generate_r_vs_t.py`.

---

## Ordnerstruktur

```
Temperatur_Widerstand_Rechner/
├── temperatur_widerstand.py     # Hauptprogramm (Tkinter-GUI)
├── requirements.txt             # Python-Abhaengigkeiten (nur fuer Diagramme)
├── README.md                    # diese Datei
└── docs/
    ├── circuit.png              # Schaltbild (Schemdraw)
    ├── r_vs_t.png               # R(T)-Diagramm (Matplotlib)
    ├── generate_circuit.py      # Skript zur Erzeugung von circuit.png
    └── generate_r_vs_t.py       # Skript zur Erzeugung von r_vs_t.png
```

---

## Installation

### Voraussetzungen

- **Python 3.9** oder neuer
- **Tkinter** — auf Windows und macOS bereits Bestandteil der
  Standardinstallation; unter Debian/Ubuntu ggf. nachzuinstallieren mit
  `sudo apt install python3-tk`.

### Klonen / Herunterladen

```bash
git clone <repository-url>
cd Temperatur_Widerstand_Rechner
```

### (Optional) Abhaengigkeiten fuer die Diagramme

Nur erforderlich, wenn die Bilder im Ordner `docs/` neu erzeugt werden
sollen:

```bash
python -m pip install -r requirements.txt
```

---

## Verwendung

### Programm starten

```bash
python temperatur_widerstand.py
```

### Bedienung in fuenf Schritten

1. **Zu berechnende Groesse waehlen** ueber die Radio-Buttons im oberen
   Bereich (z. B. „R_2").
2. **Bekannte Werte eintragen** in die Eingabefelder. Das Feld der
   gesuchten Groesse ist gesperrt und wird spaeter mit dem Ergebnis
   gefuellt.
3. Bei α: **Mantisse + Zehnerexponent** waehlen
   (Beispiel Kupfer: `3.93` × 10⁻³ K⁻¹).
4. **„Berechnen"** druecken — das Ergebnis erscheint sowohl als
   Beschriftung als auch im zugehoerigen Eingabefeld.
5. Optional **„Erklaeren"** druecken: ein neues Fenster zeigt Grundformel,
   Umstellung und Einsetzen der Zahlenwerte.

### Beispiel: Kupferdraht erwaermt von 20 °C auf 80 °C

| Eingabe                       | Wert                |
|-------------------------------|---------------------|
| α                             | 3.93 × 10⁻³ K⁻¹     |
| R₁ (bei 20 °C)                | 100 Ω               |
| Temperatur 1                  | 20 °C               |
| Temperatur 2                  | 80 °C               |

Auswahl: **R_2** → Δϑ wird automatisch zu 60 °C berechnet, das Ergebnis
betraegt **R₂ ≈ 123.58 Ω**.

### „Beispiel"-Schaltflaeche

Liefert in einem separaten Fenster einen kompletten, erklaerten
Loesungsweg fuer die jeweils gewaehlte Groesse.

### Diagramme neu erzeugen

```bash
python docs/generate_circuit.py
python docs/generate_r_vs_t.py
```

---

## Lizenz

Dieses Projekt steht unter der
**Creative Commons Attribution-NonCommercial 4.0 International License**
(CC BY-NC 4.0).

Sie duerfen das Material teilen und bearbeiten, solange Sie

- den **Urheber nennen**,
- es **nicht kommerziell** nutzen.

Vollstaendiger Lizenztext: <https://creativecommons.org/licenses/by-nc/4.0/deed.de>

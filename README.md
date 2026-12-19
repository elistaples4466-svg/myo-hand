# Myo-Hand

A 3D-printed prosthetic hand and forearm with six independently driven
degrees of freedom, controlled by surface EMG from the residual forearm
muscles. Designed in SolidWorks.

<p>
  <img src="docs/img/hand-three-quarter.png" height="300" alt="Three-quarter view">
  <img src="docs/img/hand-side.png" height="300" alt="Side view">
  <img src="docs/img/hand-palm.png" height="300" alt="Palm view">
  <img src="docs/img/hand-back.png" height="300" alt="Back view">
</p>

## Features

- 6 independently actuated degrees of freedom
- sEMG-based grip pattern recognition (5 patterns)
- ESP32-S3 with BLE for a configuration app
- 3D printed in PETG with TPU fingertip pads
- 2S 18650 Li-ion pack, about 8 hours of runtime
- 420 g including the battery

## Grip patterns

1. Power grasp (cylindrical)
2. Pinch grip (thumb and index)
3. Lateral pinch (key grip)
4. Hook grip
5. Open / relaxed

## Mechanical design

Each finger is a linkage of printed plates: proximal, middle and distal
phalanges on a metacarpophalangeal base plate, driven through a proximal link
and a tendon link so one actuator curls the whole finger. The thumb has its
own carpometacarpal base plate and link set so it can oppose the fingers for
pinch and lateral grips. The palm carries the servo plates.

The forearm shell (`Foreamr_V1.2`) is split into four revolve-cut sections so
each piece fits on a printer bed. It holds the electronics bay: controller,
servo driver, regulator, battery, and a small display. Parts join with M3
heat-set brass inserts, DIN 912 and DIN 7991 screws, and hex standoffs.

## Control software

`software/emg_classifier.py` is the first-pass grip classifier. It reads two
EMG channels (forearm flexor and extensor) at 500 Hz, keeps a 100 ms sliding
window (50 samples), and computes the RMS of each channel:

| Channel 1 (flexor) | Channel 2 (extensor) | Grip |
|---|---|---|
| below threshold | below threshold | open |
| > 0.5 | > 0.5 | power |
| > 0.3 | < 0.2 | pinch |
| < 0.2 | > 0.3 | lateral |
| anything else | | hook |

Mean absolute value and zero-crossing count are implemented alongside RMS as
the feature set for a trained classifier later. Run it on simulated data:

```bash
python software/emg_classifier.py
```

## Repository layout

```
cad/solidworks/   SolidWorks parts and assemblies (top level: Robo Hand Labary.SLDASM)
cad/step/         STEP exports for other CAD tools; files over 10 MB are zipped
cad/stl/          print-ready forearm sections and flanges
software/         EMG grip classifier
hardware/bom.csv  parts list with quantities, unit costs and suppliers
docs/img/         CAD screenshots
```

Keep everything in `cad/solidworks/` together: the assemblies find their
parts by file name in the same folder. The full assembly is also exported as
one STEP file, `cad/step/Robo Hand Lab.STEP.zip`.

Off-the-shelf parts (servos, ESP32 boards, fasteners, connectors) are
modeled from manufacturer and community models for fit checks.

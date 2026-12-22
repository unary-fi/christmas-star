"""Hardware 2.0 LED sheets: 2 x 132 LEDs in one data chain (front = chain A, back = chain B).

Hardware 1.0 had 66 LEDs per face (D201-D266 front, D301-D366 back). Hardware 2.0 keeps
every one of them (same reference, same symbol UUID = same PCB footprint link) and adds one
LED after each in the data chain: D401-D466 on the front, D501-D566 on the back:

    CHAIN-A -> D201 -> D401 -> D202 -> D402 ... D266 -> D466 -> CHAIN-B
    CHAIN-B -> D301 -> D501 -> D302 -> D502 ... D366 -> D566 (end)

Placement rule (the firmware relies on it): D4nn / D5nn sits halfway between D2nn / D3nn
and the next LED along the star's outline or inner ring, so the hardware 1.0 positions are
every other LED of the chain. Each LED has its own 100 nF capacitor (C2nn ... C5nn).

    python gen/led_sheets.py .
"""
import json
import sys
import uuid
from pathlib import Path

import kisch
from kisch import Sheet

P = Path(sys.argv[1])
IDS = json.loads((P / "gen" / "led_uuids.json").read_text(encoding="utf-8"))
ROOT = IDS["root"]
NS = uuid.UUID("6d1b6a52-2f43-4a39-9b39-7c2d39f1e0a1")

kisch.GLOBAL.update({"CHAIN-A", "CHAIN-B"})

LED = "christmas-star-2:TX1812MWCA5-F01"
LED_FP = "christmas-star-2:LED_TCWIN_TX1812MWCA5-F01_1.6x1.5mm"
LED_LCSC = "C27637010"
C0402 = "Capacitor_SMD:C_0402_1005Metric"


def sym_uuid(ref):
    """The hardware 1.0 UUID if the part existed there, otherwise a stable one of our own."""
    return IDS["symbols"].get(ref) or str(uuid.uuid5(NS, f"christmas-star-2/{ref}"))


def sheet(old_file, new_file, title, old_base, new_base, chain_in, chain_out, prefix, ref_base):
    info = IDS["sheets"][old_file]
    s = Sheet("christmas-star-2", f"/{ROOT}/{info['sheet_symbol']}", title, paper="A2", ref_base=ref_base)
    s.uuid = info["file_uuid"]
    s.extra_lib = kisch.parse((P / "christmas-star-2.kicad_sym").read_text(encoding="utf-8"))
    order = []
    for k in range(1, 67):
        order += [old_base + k, new_base + k]
    s.text(f"{title}: 132 x TX1812MWCA5-F01 (5 V only), data in on {chain_in}"
           + (f", out on {chain_out}." if chain_out else ", last DOUT unused.") + "\n"
           f"D{old_base + 1}-D{old_base + 66}: the hardware 1.0 positions. D{new_base + 1}-D{new_base + 66}: "
           f"D{new_base // 100}nn halfway between D{old_base // 100}nn and the next LED along the outline or inner ring.\n"
           "Each LED has its own 100 nF next to its VDD pin. +5V_LED is switched off in standby (power sheet).",
           25, 15)
    cols, w, h, x0, y0 = 11, 50.8, 29.21, 20.32, 40.64
    for i, n in enumerate(order):
        cx, cy = x0 + (i % cols) * w, y0 + (i // cols) * h
        din = chain_in if i == 0 else f"{prefix}_D{i:03d}"
        dout = (chain_out or "NC") if i == len(order) - 1 else f"{prefix}_D{i + 1:03d}"
        s.part(LED, f"D{n}", "TX1812MWCA5-F01", cx + 20.32, cy,
               {"3": din, "1": dout, "4": "+5V_LED", "2": "GND"}, LED_FP, LED_LCSC,
               sym_uuid=sym_uuid(f"D{n}"), hide_value=True)
        s.part("Device:C_Small", f"C{n}", "100nF 16V X7R", cx + 43.18, cy,
               {"1": "+5V_LED", "2": "GND"}, C0402, "C1525",
               sym_uuid=sym_uuid(f"C{n}"), hide_value=True)
    s.write(P / new_file)
    print("wrote", new_file, len(order), "LEDs")


sheet("chain_a_leds_1-66.kicad_sch", "chain_a_leds_1-132.kicad_sch", "CHAIN A LEDS 1-132 (front)",
      200, 400, "CHAIN-A", "CHAIN-B", "A", 2000)
sheet("chain_b_leds_1-66.kicad_sch", "chain_b_leds_1-132.kicad_sch", "CHAIN B LEDS 1-132 (back)",
      300, 500, "CHAIN-B", None, "B", 3000)

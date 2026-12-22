"""TCWIN TX1812MWCA5-F01 addressable RGB LED (LCSC C27637010): project symbol and footprint.

Pin numbers and pads follow JLCPCB's own EasyEDA part (1 DO, 2 GND, 3 DIN, 4 VDD), so the
JLCPCB placement needs no rotation offset. Note: the pinout is mirrored relative to the
DY-S1515065 / SK6805-EC15 LEDs of hardware 1.0, so the old LED_0606 footprint does not fit.

    python gen/led_part.py .
"""
import sys
import uuid
from pathlib import Path

from kisch import parse, dump, q, unq

P = Path(sys.argv[1])
NAME = "TX1812MWCA5-F01"
FP = "LED_TCWIN_TX1812MWCA5-F01_1.6x1.5mm"
DATASHEET = "https://www.lcsc.com/datasheet/C27637010.pdf"


def prop(k, v, x, y, hide=False):
    eff = ["effects", ["font", ["size", "1.27", "1.27"]]]
    if hide:
        eff.append(["hide", "yes"])
    return ["property", q(k), q(v), ["at", str(x), str(y), "0"], eff]


def pin(etype, name, num, x, y, ang):
    return ["pin", etype, "line", ["at", str(x), str(y), str(ang)], ["length", "2.54"],
            ["name", q(name), ["effects", ["font", ["size", "1.27", "1.27"]]]],
            ["number", q(num), ["effects", ["font", ["size", "1.27", "1.27"]]]]]


# Body 10.16 x 10.16 mm; DIN left, DOUT right, VDD up, GND down (pin ends on the 2.54 mm grid).
symbol = ["symbol", q(NAME), ["exclude_from_sim", "no"], ["in_bom", "yes"], ["on_board", "yes"],
          prop("Reference", "D", 0, 10.16), prop("Value", NAME, 0, -10.16),
          prop("Footprint", f"christmas-star-2:{FP}", 0, -11.43, True),
          prop("Datasheet", DATASHEET, 0, -13.97, True),
          prop("Description", "Addressable RGB LED with built-in driver, 800 kbit/s, 1.6 x 1.5 mm", 0, -16.51, True),
          ["symbol", q(f"{NAME}_0_1"),
           ["rectangle", ["start", "-5.08", "5.08"], ["end", "5.08", "-5.08"],
            ["stroke", ["width", "0.254"], ["type", "default"]], ["fill", ["type", "background"]]]],
          ["symbol", q(f"{NAME}_1_1"),
           pin("input", "DIN", "3", -7.62, 0, 0),
           pin("output", "DOUT", "1", 7.62, 0, 180),
           pin("power_in", "VDD", "4", 0, 7.62, 270),
           pin("power_in", "GND", "2", 0, -7.62, 90)]]

lib_path = P / "christmas-star-2.kicad_sym"
lib = parse(lib_path.read_text(encoding="utf-8"))
lib = [x for x in lib if not (isinstance(x, list) and x[0] == "symbol" and unq(x[1]) == NAME)]
lib.append(symbol)
lib_path.write_text(dump(lib) + "\n", encoding="utf-8", newline="\n")


def u():
    return str(uuid.uuid4())


def line(x1, y1, x2, y2, layer, w):
    return (f'\t(fp_line (start {x1} {y1}) (end {x2} {y2}) (stroke (width {w}) (type solid)) '
            f'(layer "{layer}") (uuid "{u()}"))\n')


# Pads from the EasyEDA footprint "LED-SMD_4P-L1.6-W1.5_TX1812MXA5-F01" (0.6 x 0.7 mm, 1.46 x 1.0 mm grid).
pads = [("1", 0.73, 0.5), ("2", 0.73, -0.5), ("3", -0.73, -0.5), ("4", -0.73, 0.5)]
fp = (f'(footprint "{FP}"\n\t(version 20240108)\n\t(generator "christmas-star-2-gen")\n\t(layer "F.Cu")\n'
      f'\t(descr "TCWIN TX1812MWCA5-F01 addressable RGB LED 1.6x1.5mm, LCSC C27637010 (pads from the JLCPCB/EasyEDA footprint). '
      f'Pin 1 DO, 2 GND, 3 DIN, 4 VDD")\n'
      f'\t(tags "LED RGB addressable")\n\t(attr smd)\n'
      f'\t(property "Reference" "REF**" (at 0 -2.2 0) (layer "F.SilkS") (uuid "{u()}")\n'
      f'\t\t(effects (font (size 0.8 0.8) (thickness 0.12))))\n'
      f'\t(property "Value" "{NAME}" (at 0 2.2 0) (layer "F.Fab") (uuid "{u()}")\n'
      f'\t\t(effects (font (size 0.8 0.8) (thickness 0.12))))\n'
      f'\t(fp_text user "${{REFERENCE}}" (at 0 0 0) (layer "F.Fab") (uuid "{u()}")\n'
      f'\t\t(effects (font (size 0.4 0.4) (thickness 0.06))))\n')
# body on Fab, outline on silk clear of the pads, pin-1 (DO) corner mark
for a in ((-0.8, -0.75, 0.8, -0.75), (0.8, -0.75, 0.8, 0.75), (0.8, 0.75, -0.8, 0.75), (-0.8, 0.75, -0.8, -0.75)):
    fp += line(*a, "F.Fab", 0.1)
for a in ((-1.21, -1.02, 1.21, -1.02), (1.21, -1.02, 1.21, 1.02), (1.21, 1.02, -1.21, 1.02), (-1.21, 1.02, -1.21, -1.02),
          (0.64, 1.27, 1.52, 1.27), (1.52, 1.27, 1.52, 0.38)):
    fp += line(*a, "F.SilkS", 0.12)
for a in ((-1.6, -1.35, 1.6, -1.35), (1.6, -1.35, 1.6, 1.45), (1.6, 1.45, -1.6, 1.45), (-1.6, 1.45, -1.6, -1.35)):
    fp += line(*a, "F.CrtYd", 0.05)
for num, x, y in pads:
    fp += (f'\t(pad "{num}" smd rect (at {x} {y} 90) (size 0.7 0.6) '
           f'(layers "F.Cu" "F.Paste" "F.Mask") (uuid "{u()}"))\n')
fp += ")\n"
(P / "christmas-star-2.pretty" / f"{FP}.kicad_mod").write_text(fp, encoding="utf-8")
print("wrote", NAME, "symbol and", FP)

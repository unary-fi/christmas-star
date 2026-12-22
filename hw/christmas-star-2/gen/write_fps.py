"""Project footprints for the JLCPCB parts (pad data from the SamacSys models)."""
import sys, uuid
from pathlib import Path
PRETTY = Path(sys.argv[1])

def u(): return str(uuid.uuid4())

def line(x1, y1, x2, y2, layer, w):
    return (f'\t(fp_line (start {x1} {y1}) (end {x2} {y2}) (stroke (width {w}) (type solid)) '
            f'(layer "{layer}") (uuid "{u()}"))\n')

def rect(x1, y1, x2, y2, layer, w):
    return (line(x1, y1, x2, y1, layer, w) + line(x2, y1, x2, y2, layer, w) +
            line(x2, y2, x1, y2, layer, w) + line(x1, y2, x1, y1, layer, w))

def head(name, descr, tags, ref_y, val_y, smd=True):
    return (f'(footprint "{name}"\n\t(version 20240108)\n\t(generator "christmas-star-2-gen")\n'
            f'\t(layer "F.Cu")\n\t(descr "{descr}")\n\t(tags "{tags}")\n'
            + ('\t(attr smd)\n' if smd else '') +
            f'\t(property "Reference" "REF**" (at 0 {ref_y} 0) (layer "F.SilkS") (uuid "{u()}")\n'
            f'\t\t(effects (font (size 1 1) (thickness 0.15))))\n'
            f'\t(property "Value" "{name}" (at 0 {val_y} 0) (layer "F.Fab") (uuid "{u()}")\n'
            f'\t\t(effects (font (size 1 1) (thickness 0.15))))\n'
            f'\t(fp_text user "${{REFERENCE}}" (at 0 0 0) (layer "F.Fab") (uuid "{u()}")\n'
            f'\t\t(effects (font (size 1 1) (thickness 0.15))))\n')

def smd(num, x, y, w, h, rot=0):
    return (f'\t(pad "{num}" smd rect (at {x} {y} {rot}) (size {w} {h}) '
            f'(layers "F.Cu" "F.Paste" "F.Mask") (uuid "{u()}"))\n')

def npth(x, y, d):
    return (f'\t(pad "" np_thru_hole circle (at {x} {y}) (size {d} {d}) (drill {d}) '
            f'(layers "*.Cu" "*.Mask") (uuid "{u()}"))\n')

# XKB TS-1187A-B-A-B, 5.1 x 5.1 mm tact switch (LCSC C318884). Pads 1 = COM (A1, B1), 2 = NO (C1, D1).
sw = head("SW_XKB_TS-1187A", "XKB TS-1187A tact switch 5.1x5.1mm, LCSC C318884 (pads from SamacSys model; check against the XKB datasheet)",
          "switch tactile SMD", -4.5, 4.5)
sw += rect(-2.55, -2.55, 2.55, 2.55, "F.Fab", 0.1)
sw += line(-2.0, -2.55, 2.0, -2.55, "F.SilkS", 0.12) + line(-2.0, 2.55, 2.0, 2.55, "F.SilkS", 0.12)
sw += line(-2.55, -1.0, -2.55, 1.0, "F.SilkS", 0.12) + line(2.55, -1.0, 2.55, 1.0, "F.SilkS", 0.12)
sw += rect(-3.75, -3.0, 3.75, 3.0, "F.CrtYd", 0.05)
for num, x, y in (("1", -3.0, -1.875), ("1", 3.0, -1.875), ("2", -3.0, 1.875), ("2", 3.0, 1.875)):
    sw += smd(num, x, y, 0.75, 1.0, 90)
sw += ')\n'
(PRETTY / "SW_XKB_TS-1187A.kicad_mod").write_text(sw, encoding="utf-8")

# Lian Xin XDCR-1220-006 CR1220 holder (LCSC C7498147). Pad 1 = +, pad 2 = -.
bt = head("BatteryHolder_XDCR-1220-006", "Lian Xin XDCR-1220-006 CR1220 coin cell holder, LCSC C7498147 (pads from SamacSys model; check against the datasheet)",
          "battery holder CR1220 coin cell", -9.0, 9.0)
bt += line(7.85, -1.5, 7.5, -3.0, "F.SilkS", 0.12) + line(7.5, -3.0, 7.5, -6.3, "F.SilkS", 0.12)
bt += line(7.5, -6.3, 7.0, -6.8, "F.SilkS", 0.12) + line(5.5, -6.8, 4.0, -6.3, "F.SilkS", 0.12)
bt += line(4.0, -6.3, 2.0, -7.1, "F.SilkS", 0.12) + line(2.0, -7.1, -0.3, -7.1, "F.SilkS", 0.12)
bt += line(-0.3, 7.1, 2.0, 7.1, "F.SilkS", 0.12) + line(2.0, 7.1, 4.0, 6.3, "F.SilkS", 0.12)
bt += line(4.0, 6.3, 5.5, 6.9, "F.SilkS", 0.12) + line(7.0, 6.9, 7.5, 6.3, "F.SilkS", 0.12)
bt += line(7.5, 6.3, 7.5, 3.0, "F.SilkS", 0.12) + line(7.5, 3.0, 7.85, 1.5, "F.SilkS", 0.12)
bt += (f'\t(fp_circle (center 0 0) (end 6.25 0) (stroke (width 0.1) (type solid)) (fill none) '
       f'(layer "F.Fab") (uuid "{u()}"))\n')
bt += (f'\t(fp_text user "+" (at 10.6 -2.5 0) (layer "F.SilkS") (uuid "{u()}")\n'
       f'\t\t(effects (font (size 1 1) (thickness 0.15))))\n')
bt += rect(-11.02, -8.11, 11.14, 8.1, "F.CrtYd", 0.05)
bt += smd("1", 7.965, 0, 2.3, 4.35, 90) + smd("2", -8.0, 0, 2.3, 4.04, 90)
bt += npth(-3.6, 0, 1.2) + npth(3.9, 0, 1.2)
bt += ')\n'
(PRETTY / "BatteryHolder_XDCR-1220-006.kicad_mod").write_text(bt, encoding="utf-8")
print("footprints written")

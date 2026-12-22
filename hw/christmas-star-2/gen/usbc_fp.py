"""Vertical USB-C footprint from JLCPCB's EasyEDA footprint (easyeda2kicad, LCSC C3151748)."""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding="utf-8").read()
name = "USB_C_Receptacle_ShouHan_TYPE-C-16PLT-H6.5_Vertical"
t = re.sub(r'\(module [^\s]+', f'(module "{name}"', t, count=1)
t = re.sub(r'\(footprint [^\s]+', f'(footprint "{name}"', t, count=1)
t = re.sub(r'\(descr [^\n]*\)', '(descr "SHOU HAN TYPE-C 16PLT-H6.5 vertical USB-C receptacle, LCSC C3151748 (from the JLCPCB/EasyEDA footprint via easyeda2kicad)")', t, count=1)
t = t.replace("(pad 0 thru_hole", "(pad S1 thru_hole")          # shell legs = shield, symbol pin S1
t = re.sub(r'\(pad "" thru_hole circle (\(at [^)]*\)) (\(size [^)]*\)) (\(drill [^)]*\)) \(layers \*\.Cu \*\.Mask\)\)',
           r'(pad "" np_thru_hole circle \1 \2 \3 (layers *.Cu *.Mask))', t)  # locating pegs
t = re.sub(r'\n\s*\(model "[^"]*"(.|\n)*?\n\s*\)\n', "\n", t)   # 3D model path pointed into a temp folder
t = "\n".join(l.replace("1.58", "2.95") if "F.CrtYd" in l else l for l in t.split("\n"))  # courtyard around the shell legs
assert t.count("(pad S1") == 4 and t.count("np_thru_hole") == 2 and "(model" not in t
open(dst, "w", encoding="utf-8").write(t)
print("ok")

"""Hardware 2.0 power sheet: mains-supply wires and USB-C in, protection, 3.3 V buck, switched LED supply."""
import sys
from pathlib import Path

import kisch
from kisch import Sheet

OUT = Path(sys.argv[1])
ROOT_UUID = sys.argv[2]
SHEET_UUID = sys.argv[3]

kisch.GLOBAL.update({"USB_DP", "USB_DN", "LED_PWR_EN", "V5_SENSE", "VUSB_SENSE"})

R0402 = "Resistor_SMD:R_0402_1005Metric"
C0402 = "Capacitor_SMD:C_0402_1005Metric"
SOT23 = "Package_TO_SOT_SMD:SOT-23"
C0805 = "Capacitor_SMD:C_0805_2012Metric"
SO8 = "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"
PFET = "Transistor_FET:FDS9435A"   # SO-8 P-FET symbol: 1-3 S, 4 G, 5-8 D (the AO4407A pinout)

s = Sheet("christmas-star-2", f"/{ROOT_UUID}/{SHEET_UUID}", "Power")

# ---- USB-C input ---------------------------------------------------------------
s.text("USB-C (DEVELOPMENT)\nConsole and flashing over the ESP32-C6 USB serial/JTAG; can also power\n"
       "the star (5.1k on CC1/CC2 = sink). D601 stops the mains supply feeding the PC.\nVertical socket (6.5 mm high): the star has no free edge for a side-entry one.", 25, 30)
s.part("Connector:USB_C_Receptacle_USB2.0_16P", "J601", "USB-C", 45, 95,
       {"A1": "GND", "A12": "GND", "B1": "GND", "B12": "GND", "S1": "GND",
        "A4": "VBUS_USB", "A9": "VBUS_USB", "B4": "VBUS_USB", "B9": "VBUS_USB",
        "A5": "CC1", "B5": "CC2", "A6": "USB_DP", "B6": "USB_DP", "A7": "USB_DN", "B7": "USB_DN",
        "A8": "NC", "B8": "NC"},
       footprint="christmas-star-2:USB_C_Receptacle_ShouHan_TYPE-C-16PLT-H6.5_Vertical", lcsc="C3151748")
s.part("Device:R_Small", "R601", "5.1k 1%", 90, 80, {"1": "CC1", "2": "GND"}, R0402, "C25905")
s.part("Device:R_Small", "R602", "5.1k 1%", 112, 80, {"1": "CC2", "2": "GND"}, R0402, "C25905")
s.part("Power_Protection:USBLC6-2SC6", "U602", "USBLC6-2SC6", 100, 125,
       {"1": "USB_DP", "6": "USB_DP", "3": "USB_DN", "4": "USB_DN", "5": "VBUS_USB", "2": "GND"},
       "Package_TO_SOT_SMD:SOT-23-6", "C7519", stubs={"5": (-7.62, -2.54)})
s.part("Device:D_Schottky", "D601", "SS34", 125, 100, {"2": "VBUS_USB", "1": "VBUS"},
       "Diode_SMD:D_SMA", "C8678")
s.text("MAINS SUPPLY (5 V, up to 6 A, normal use)\nWires soldered into J602; the star hangs from them, so each wire\n"
       "first goes through its strain-relief holes (1.0 mm2 wire: ~0.4 V drop in 2 m at 6 A).\nH601: hole for a hanging string.", 25, 150)
s.part("Connector:Conn_01x02_Pin", "J602", "5V IN", 40, 172, {"1": "VBUS", "2": "GND"},
       "Connector_Wire:SolderWire-1sqmm_1x02_P5.4mm_D1.4mm_OD2.7mm_Relief2x", in_bom=False,
       stubs={"1": (5.08, -5.08), "2": (5.08, 5.08)})
s.part("Mechanical:MountingHole", "H601", "Hanging hole", 90, 172, {}, "MountingHole:MountingHole_2.2mm_M2", in_bom=False)

# ---- protection ---------------------------------------------------------------
s.text("PROTECTION\nPolyfuse, then a P-MOSFET instead of v1's SS38 diode:\n"
       "~0.05 ohm instead of ~0.4 V drop, so the 3.3 V rail no longer sags\n"
       "with the LED current. Reverse polarity on J602: the FET stays off.\n6 A polyfuse after both inputs; AO4407A ~15 mohm (0.5 W at 6 A).", 140, 30)
s.part("Device:Polyfuse_Small", "F601", "6A hold 12V", 150, 85, {"1": "VBUS", "2": "VIN_F"},
       "Fuse:Fuse_1812_4532Metric", "C2844466")
s.part(PFET, "Q601", "AO4407A", 180, 85, {"1": "+5V", "2": "+5V", "3": "+5V", "4": "Q601_G",
       "5": "VIN_F", "6": "VIN_F", "7": "VIN_F", "8": "VIN_F"}, SO8, "C2841482")
s.part("Device:R_Small", "R603", "10k", 165, 110, {"1": "Q601_G", "2": "GND"}, R0402, "C25744")
s.part("Device:C_Small", "C611", "10uF 25V X5R", 195, 110, {"1": "+5V", "2": "GND"}, C0805, "C15850")
s.part("Device:C_Small", "C613", "47uF 10V X5R", 217, 110, {"1": "+5V", "2": "GND"}, "Capacitor_SMD:C_1206_3216Metric", "C96123")
s.flag("VBUS", 140, 60)
s.flag("VBUS_USB", 75, 60)
s.flag("+5V", 240, 70)
s.flag("GND", 240, 135)

# ---- 3.3 V for the ESP32-C6 ------------------------------------------------------
s.text("3.3 V FOR THE ESP32-C6 (and the sensors)\nTLV62569 2 A buck (TPS62056 of v1 is nearly out of stock at JLCPCB).\n"
       "VOUT = 0.6 V x (1 + R607/R608) = 3.33 V. C614 = feed-forward (TI: 6.8 pF\n"
       "for R1 = 450k, so 33 pF for 100k). L = 2.2 uH, COUT 10..47 uF (datasheet\n"
       "table 4): C612 here + C701 at the module = 44 uF. Wi-Fi TX peaks ~350 mA.", 262, 30)
s.part("Regulator_Switching:TLV62568DBV", "U601", "TLV62569DBVR", 300, 95,
       {"1": "+5V", "4": "+5V", "2": "GND", "3": "SW_3V3", "5": "FB_3V3"},
       "Package_TO_SOT_SMD:SOT-23-5", "C141836")
s.part("Device:C_Small", "C601", "10uF 25V X5R", 262, 130, {"1": "+5V", "2": "GND"}, C0805, "C15850")
s.part("Device:C_Small", "C602", "100nF 16V X7R", 285, 130, {"1": "+5V", "2": "GND"}, C0402, "C1525")
s.part("Device:L_Small", "L601", "2.2uH 2.8A", 340, 85, {"1": "SW_3V3", "2": "+3V3"},
       "Inductor_SMD:L_Changjiang_FNR4020S", "C167825")
s.part("Device:R_Small", "R607", "100k 1%", 330, 110, {"1": "+3V3", "2": "FB_3V3"}, R0402, "C25741")
s.part("Device:R_Small", "R608", "22k 1%", 330, 135, {"1": "FB_3V3", "2": "GND"}, R0402, "C25768")
s.part("Device:C_Small", "C614", "33pF C0G", 350, 110, {"1": "+3V3", "2": "FB_3V3"}, C0402, "C1562")
s.part("Device:C_Small", "C612", "22uF 25V X5R", 370, 130, {"1": "+3V3", "2": "GND"}, C0805, "C45783")
s.part("Device:C_Small", "C604", "100nF 16V X7R", 390, 130, {"1": "+3V3", "2": "GND"}, C0402, "C1525")
s.flag("+3V3", 395, 70)

# ---- switched LED supply -----------------------------------------------------------
s.text("LED SUPPLY SWITCH\n264 LEDs draw ~210 mA even when dark: the ESP32-C6 cuts their\n"
       "supply for standby. LED_PWR_EN high = on; low or floating (boot) = off.\n"
       "R605/C605 slow the turn-on (inrush into the LEDs' 26 uF).", 25, 190)
s.part(PFET, "Q602", "AO4407A", 100, 228, {"1": "+5V", "2": "+5V", "3": "+5V", "4": "LED_G",
       "5": "+5V_LED", "6": "+5V_LED", "7": "+5V_LED", "8": "+5V_LED"}, SO8, "C2841482")
s.part("Device:R_Small", "R604", "100k", 60, 218, {"1": "+5V", "2": "LED_G"}, R0402, "C25741")
s.part("Device:C_Small", "C605", "100nF 16V X7R", 30, 218, {"1": "+5V", "2": "LED_G"}, C0402, "C1525")
s.part("Device:R_Small", "R605", "10k", 60, 248, {"1": "LED_G", "2": "LED_SW"}, R0402, "C25744")
s.part("Transistor_FET:AO3400A", "Q603", "AO3400A", 100, 268, {"3": "LED_SW", "2": "GND", "1": "LED_PWR_EN"},
       SOT23, "C20917")
s.part("Device:R_Small", "R606", "100k", 60, 278, {"1": "LED_PWR_EN", "2": "GND"}, R0402, "C25741")
s.part("Device:C_Small", "C606", "10uF 25V X5R", 135, 245, {"1": "+5V_LED", "2": "GND"}, C0805, "C15850")
s.flag("+5V_LED", 150, 225)

# ---- supply sensing ---------------------------------------------------------------
s.text("SUPPLY SENSING (ESP32-C6 ADC)\nV5_SENSE = +5V / 2 on IO0\nVUSB_SENSE = USB VBUS / 2 on IO1\n"
       "The firmware starts the LEDs at ~500 mA when USB is\npresent and raises the limit (up to 6 A) only while\n"
       "+5V holds up. USB alone: +5V is ~0.4 V\nbelow VBUS (D601).", 315, 165)
s.part("Device:R_Small", "R609", "100k 1%", 325, 215, {"1": "+5V", "2": "V5_SENSE"}, R0402, "C25741", stubs={"2": (-2.54, 0)})
s.part("Device:R_Small", "R610", "100k 1%", 325, 240, {"1": "V5_SENSE", "2": "GND"}, R0402, "C25741", stubs={"1": (-2.54, 0)})
s.part("Device:C_Small", "C615", "100nF 16V X7R", 345, 240, {"1": "V5_SENSE", "2": "GND"}, C0402, "C1525")
s.part("Device:R_Small", "R611", "100k 1%", 370, 215, {"1": "VBUS_USB", "2": "VUSB_SENSE"}, R0402, "C25741", stubs={"2": (-2.54, 0)})
s.part("Device:R_Small", "R612", "100k 1%", 370, 240, {"1": "VUSB_SENSE", "2": "GND"}, R0402, "C25741", stubs={"1": (-2.54, 0)})
s.part("Device:C_Small", "C616", "100nF 16V X7R", 390, 240, {"1": "VUSB_SENSE", "2": "GND"}, C0402, "C1525")

# ---- test points ---------------------------------------------------------------
s.text("TEST POINTS", 200, 190)
for i, net in enumerate(["VBUS", "+5V", "+5V_LED", "+3V3", "GND"]):
    s.part("Connector:TestPoint", f"TP60{i + 1}", net, 205 + 22 * i, 220, {"1": net},
           "TestPoint:TestPoint_Pad_D1.5mm", in_bom=False)

s.write(OUT)
print("wrote", OUT, "with", len([i for i in s.items if i[0] == "symbol"]), "symbols")

# Schematic generators (hardware 2.0)

The first version of the new sheets was written by these scripts, from KiCad's
own symbol libraries, and checked with `kicad-cli sch erc`. Parts connect
through net labels and power symbols placed on the pin ends.

Once a sheet has been edited in KiCad, **KiCad is the master**: running its
script again would overwrite the edits.

```sh
python gen/build_esp.py .                       # ESP32-C6-WROOM-1 symbol + footprint
python gen/write_fps.py christmas-star-2.pretty  # CR1220 holder and button footprints
python gen/usbc_fp.py <easyeda2kicad output> christmas-star-2.pretty/USB_C_Receptacle_ShouHan_TYPE-C-16PLT-H6.5_Vertical.kicad_mod
python gen/led_part.py .                        # TX1812MWCA5-F01 LED symbol + footprint
python gen/led_sheets.py .                      # the two 132-LED sheets (UUIDs of the
                                                # hardware 1.0 LEDs kept, see led_uuids.json)
python gen/power_sheet.py power.kicad_sch <root uuid> <power sheet uuid>
python gen/module_sheet.py module.kicad_sch <root uuid> <module sheet uuid>
kicad-cli sch erc christmas-star-2.kicad_sch
```

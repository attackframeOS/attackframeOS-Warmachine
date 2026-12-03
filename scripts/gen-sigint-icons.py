#!/usr/bin/env python3
"""AttackFrame Warmachine — SDR / SIGINT / wardriving icons for both icon themes.

Adds to the themes made by gen-icon-themes.py (run that first):
  * one icon per radio tool, named af-sig-<tool>
  * the same artwork under the upstream icon names DragonOS's own launchers use
    (gqrx, sdrpp, gnuradio-grc, wsjtx …), so their menu entries pick up the look too
  * hex category badges attackframe-{sdr,wardrive,sigint,hamsat} (64 px theme + 128 px hicolor)
  * a preview sheet: assets/icon-themes/preview-SIGINT-{Neon,Ghost}.svg

Run: python3 scripts/gen-sigint-icons.py
"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("icons", HERE / "gen-icon-themes.py")
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)

ROOT, FONT, HEX, wrap = base.ROOT, base.FONT, base.HEX, base.wrap
VOID, PANEL, CYAN, MAG, YEL, TEXT, DIM, TEAL, VIOLET = (base.VOID, base.PANEL, base.CYAN, base.MAG, base.YEL,
                                                        base.TEXT, base.DIM, base.TEAL, base.VIOLET)
ORANGE = "#ff7a2b"
ICONS128 = HERE.parent / "assets" / "icons"

# ------------------------------------------------------------------ glyphs (24x24 box, stroked)
G = {
    "waterfall": "M3,9 L5.5,8 L7.5,8.5 L9.5,3 L11.5,8.5 L14,7 L16,3.5 L18,8 L21,7.5 M3,12 H21 M3,15 H21 M3,18 H21 M3,21 H21 M9.5,12 V21 M16,12 V21",
    "sdrpp": "M3,17 L5.5,16 L7.5,16.5 L9.5,9 L11.5,16.5 L13,15 L14,16 M3,21 H21 M15.5,6 H21 M18.25,3.25 V8.75 M15.5,13 H21 M18.25,10.25 V15.75",
    "angle": "M3.5,20.5 H20.5 M3.5,20.5 L16.5,6 M10,20.5 A6.5,6.5 0 0 0 8.3,15.6 M18,3 A4,4 0 0 1 21,7 M16,1.8 A7,7 0 0 1 22.2,8.5",
    "cube": "M12,3 L20,7.5 V16.5 L12,21 L4,16.5 V7.5 Z M4,7.5 L12,12 L20,7.5 M12,12 V21",
    "flowgraph": "M2.5,4.5 H9 V10 H2.5 Z M15,4.5 H21.5 V10 H15 Z M8.75,15.5 H15.25 V21 H8.75 Z M9,7.25 H15 M18.25,10 V12.75 H12 V15.5",
    "inspect": "M3.5,10 A6.5,6.5 0 1 1 16.5,10 A6.5,6.5 0 1 1 3.5,10 M15,15 L21,21 M5.5,10.5 L7,8 L8.5,12.5 L10,7 L11.5,12 L13,9.5 L14.5,10.5",
    "bits": "M3,15 H5.5 V8 H9 V15 H11.5 V8 H17 V15 H21 M4,20 H6 M8,20 H10 M12,20 H14 M16,20 H18 M5,4 H19",
    "hexwave": "M12,2.5 L20.5,7.3 V16.7 L12,21.5 L3.5,16.7 V7.3 Z M6.5,12 C8.5,6 10,6 12,12 C14,18 15.5,18 17.5,12",
    "plug": "M9,2.5 V7 M15,2.5 V7 M6.5,7 H17.5 V10.5 A5.5,5.5 0 0 1 6.5,10.5 Z M12,16 V21.5 M17,18 A4,4 0 0 1 21,21.5",
    "vfo": "M3,18 L5.5,16.5 L7.5,17 L9.5,9 L11.5,17 L13.5,15.5 L15.5,17 L17.5,11 L19.5,17 L21,16.5 M9.5,3 V21 M17.5,3 V21 M8,3 H11 M16,3 H19",
    "board": "M6,6 H18 V18 H6 Z M9.5,9.5 H14.5 V14.5 H9.5 Z M9,3 V6 M12,3 V6 M15,3 V6 M9,18 V21 M12,18 V21 M15,18 V21 M3,9 H6 M3,15 H6 M18,9 H21 M18,15 H21",
    "bubbles": "M3.5,9 A4.5,4.5 0 1 1 12.5,9 A4.5,4.5 0 1 1 3.5,9 M13,15 A3.5,3.5 0 1 1 20,15 A3.5,3.5 0 1 1 13,15 M6.5,19 A2,2 0 1 1 10.5,19 A2,2 0 1 1 6.5,19",
    "doctor": "M12,11 V21 M8.5,21 H15.5 M12,11 L7.5,3.5 M12,11 L16.5,3.5 M5,6 A9,9 0 0 0 5,16 M19,6 A9,9 0 0 1 19,16 M14.5,17 L16.5,19 L21,14.5",
    "car": "M3.5,18 V14 L6,10 H18 L20.5,14 V18 Z M3.5,14 H20.5 M6.5,18 V20.5 M17.5,18 V20.5 M7,16 H8.5 M15.5,16 H17 M7.5,5.5 A6.5,6.5 0 0 1 16.5,5.5 M9.8,7.6 A3.3,3.3 0 0 1 14.2,7.6",
    "radar": "M12,3 A9,9 0 1 1 11.99,3 M12,7.5 A4.5,4.5 0 1 1 11.99,7.5 M12,12 L18.4,5.6 M3,12 H5 M19,12 H21 M12,3 V5 M12,19 V21 M16,15.5 H16.01 M8,9 H8.01",
    "pin": "M12,21.5 C7.5,16 6,12.5 6,9.5 A6,6 0 0 1 18,9.5 C18,12.5 16.5,16 12,21.5 Z M12,7 A2.5,2.5 0 1 1 11.99,7 M3,21.5 H21",
    "map": "M3,6 L9,4 L15,6 L21,4 V18 L15,20 L9,18 L3,20 Z M9,4 V18 M15,6 V20 M5.5,13 L8,10 L11,12 L13,8.5 L17,11 L19,9",
    "wifi": "M4,9 A11,11 0 0 1 20,9 M7,12 A7,7 0 0 1 17,12 M10,15 A3,3 0 0 1 14,15 M12,18 H12.01 M3,21.5 H21",
    "bars": "M5,21 V17 M9.5,21 V13 M14,21 V9 M18.5,21 V5 M3,21.5 H21",
    "histogram": "M3.5,3.5 V20.5 H20.5 M7,17 V13 M10.5,17 V7 M14,17 V10 M17.5,17 V5",
    "key": "M3,12 A4,4 0 1 1 11,12 A4,4 0 1 1 3,12 M11,12 H21 M17.5,12 V15.5 M21,12 V15 M7,12 H7.01",
    "bluetooth": "M7,7.5 L17,16.5 L12,21 V3 L17,7.5 L7,16.5",
    "btscan": "M5,8 L12,14 L8.5,17 V5 L12,8 L5,14 M15,7 A5.5,5.5 0 0 1 15,15 M18,4.5 A9,9 0 0 1 18,17.5",
    "track": "M3,19 L7,15 L10,16.5 L13,10 L17,11.5 L21,5 M3,19 A1.2,1.2 0 1 1 2.99,19 M13,10 A1.2,1.2 0 1 1 12.99,10 M21,5 A1.2,1.2 0 1 1 20.99,5 M3,22 H21",
    "thermo": "M8,14.5 V5 A2,2 0 0 1 12,5 V14.5 A4,4 0 1 1 8,14.5 Z M10,11 V17.5 M15.5,7 A4,4 0 0 1 15.5,13 M18.5,4.5 A7.5,7.5 0 0 1 18.5,15.5",
    "plane": "M12,2.5 C13,2.5 13.3,4 13.3,6 V9.5 L21,14 V16 L13.3,13.5 V18 L16,20 V21.5 L12,20.5 L8,21.5 V20 L10.7,18 V13.5 L3,16 V14 L10.7,9.5 V6 C10.7,4 11,2.5 12,2.5 Z",
    "pager": "M3.5,6.5 H20.5 V17.5 H3.5 Z M6.5,9.5 H17.5 V13 H6.5 Z M6.5,15 H8.5 M11,15 H13 M18,3 V6.5",
    "aprs": "M12,2.5 L21.5,12 L12,21.5 L2.5,12 Z M7.5,12 H16.5 M12,7.5 V16.5 M9,9 L15,15",
    "tower": "M12,9 L8,21.5 M12,9 L16,21.5 M9.6,16.5 H14.4 M10.8,12.5 H13.2 M6.5,4 A7.5,7.5 0 0 0 6.5,14 M17.5,4 A7.5,7.5 0 0 1 17.5,14 M9.3,6.5 A3.8,3.8 0 0 0 9.3,11.5 M14.7,6.5 A3.8,3.8 0 0 1 14.7,11.5",
    "lte": "M7,9 L4,21.5 M7,9 L10,21.5 M5.2,16.5 H8.8 M3,4 A5.5,5.5 0 0 0 3,11 M11,4 A5.5,5.5 0 0 1 11,11 M14,21 V17 M17,21 V13 M20,21 V9",
    "handheld": "M7.5,7.5 H16.5 V21.5 H7.5 Z M10,2.5 V7.5 M10,10.5 H14 M10,13.5 H14 M10,16.5 H11 M13,16.5 H14 M10,19 H14",
    "voice": "M2.5,12 H5 L6,8 L8,16 L10,4.5 L12,19.5 L14,8.5 L15.5,14.5 L16.5,12 H21.5",
    "satellite": "M10,7.5 L16.5,14 L14,16.5 L7.5,10 Z M8.8,8.8 L5,5 M2.5,7.5 L7.5,2.5 M15.2,15.2 L19,19 M16.5,21.5 L21.5,16.5 M4.5,14.5 A5,5 0 0 0 9.5,19.5 M2,15 A8,8 0 0 0 9,22",
    "dab": "M3.5,9 H20.5 V20.5 H3.5 Z M7,9 L17,3 M6,14.75 A2.25,2.25 0 1 1 10.5,14.75 A2.25,2.25 0 1 1 6,14.75 M13,12.5 H17.5 M13,15 H17.5 M13,17.5 H15.5",
    "gauge": "M3.5,17 A8.5,8.5 0 1 1 20.5,17 M12,17 L16.5,10 M10.7,17 A1.3,1.3 0 1 1 13.3,17 A1.3,1.3 0 1 1 10.7,17 M5.8,11.5 L7.3,12.3 M12,5.3 V7 M18.2,11.5 L16.7,12.3 M3.5,21 H20.5",
    "ship": "M2.5,15 H21.5 L18.5,20.5 H5.5 Z M7,15 V11 H15.5 V15 M10,11 V7.5 H13.5 V11 M12,7.5 V2.5 M12,2.5 L15.5,4",
    "orbit": "M8,12 A4,4 0 1 1 16,12 A4,4 0 1 1 8,12 M2.5,15.5 A10.5,4.2 -25 1 1 21.5,8.5 A10.5,4.2 -25 1 1 2.5,15.5 M19.5,6 H19.51",
    "tones": "M2.5,17 H5.5 V12.5 H8.5 V14.5 H11.5 V8 H14.5 V11 H17.5 V5.5 H21.5 M2.5,21 H21.5",
    "tones2": "M2.5,18 H5.5 V9 H8.5 V13 H11.5 V5.5 H14.5 V15 H17.5 V10 H21.5 M2.5,21.5 H21.5 M2.5,2.5 H8",
    "chat": "M3.5,4.5 H20.5 V15.5 H11 L7,19.5 V15.5 H3.5 Z M6.5,12 H8.5 V9 H10.5 V11 H12.5 V7.5 H14.5 V10 H17.5",
    "morse": "M3,12 H4.5 M7.5,12 H12.5 M15.5,12 H17 M19.5,12 H21 M3,7 H21 M3,17 H21 M6,20.5 H18 M6,3.5 H18",
    "sstv": "M3,4.5 H21 V19.5 H3 Z M3,8.5 H21 M3,12.5 H21 M3,16.5 H21 M7,19.5 L11,14 L14,17 L16,15 L21,19.5",
    "logbook": "M6,2.5 H18.5 V21.5 H6 Z M9,2.5 V21.5 M11.5,7 H16.5 M11.5,11 H16.5 M11.5,15 H14.5",
    "memory": "M7.5,8 H16.5 V21.5 H7.5 Z M14,2.5 V8 M10,11 H14 V14.5 H10 Z M10,17.5 H11 M13,17.5 H14 M2.5,5 L5,7.5 M2.5,10 L5,7.5",
    "mappin": "M3,6 L9,4 L15,6 L21,4 V18 L15,20 L9,18 L3,20 Z M12,15.5 C10,13 9.5,12 9.5,10.5 A2.5,2.5 0 0 1 14.5,10.5 C14.5,12 14,13 12,15.5 Z",
    "mic": "M9,2.5 H15 V12.5 H9 Z M6,10.5 A6,6 0 0 0 18,10.5 M12,16.5 V21.5 M8.5,21.5 H15.5 M10.5,6 H13.5 M10.5,9 H13.5",
    "crosshair": "M12,2.5 V7.5 M12,16.5 V21.5 M2.5,12 H7.5 M16.5,12 H21.5 M7,12 A5,5 0 1 1 17,12 A5,5 0 1 1 7,12 M12,12 H12.01",
    "spectrum": "M2.5,19 L5,18 L7,18.5 L9,10 L10.5,15 L12,4.5 L13.5,15 L15,11 L17,18 L19,17.5 L21.5,19 M2.5,21.5 H21.5",
    "airodump": "M5,8.5 A10,10 0 0 1 19,8.5 M8,11.5 A6,6 0 0 1 16,11.5 M11,14.5 A2,2 0 0 1 13,14.5 M3.5,18.5 H20.5 M3.5,21.5 H14",
    "export": "M12,3 V14 M7.5,9.5 L12,14 L16.5,9.5 M3.5,13 V20.5 H20.5 V13",
    "board2": "M5,5 H19 V19 H5 Z M8,5 V2.5 M12,5 V2.5 M16,5 V2.5 M8,19 V21.5 M12,19 V21.5 M16,19 V21.5 M9,9 H15 V15 H9 Z M5,8 H2.5 M5,12 H2.5 M5,16 H2.5 M19,10 H21.5 M19,14 H21.5",
    "sigpro": "M3,13 L5.5,12 L7.5,12.5 L9.5,4 L11.5,12.5 L13,11 L14,12 H16 M3,20 H21 M15.5,16 A4,4 0 0 1 20,16 M14,19 A6.5,6.5 0 0 1 21.5,19 M9.5,4 V20",
    "wifiusb": "M8,2.5 H16 V7 H8 Z M6,7 H18 V15 H6 Z M12,10 A9,9 0 0 1 19.5,10 M12,10 A6,6 0 0 1 16.5,10 M12,10 A3,3 0 0 1 14,10 M12,15 V21.5 M9,21.5 H15",
    "pineapple": "M12,8 C8,8 5.5,11 5.5,15 A6.5,6.5 0 0 0 18.5,15 C18.5,11 16,8 12,8 Z M9,8 L7,3.5 M12,8 L12,2.5 M15,8 L17,3.5 M9.5,13 A1.3,1.3 0 1 1 9.49,13 M14.5,13 A1.3,1.3 0 1 1 14.49,13 M9.5,17.5 H14.5",
    "wand": "M4.5,19.5 L15,9 M13,5.5 L18.5,11 L20.5,9 A1.4,1.4 0 0 0 20.5,6.6 L18.9,5 Z M9,3 L9.6,5 L11.6,5.6 L9.6,6.2 L9,8.2 L8.4,6.2 L6.4,5.6 L8.4,5 Z M18,14 L18.5,15.5 L20,16 L18.5,16.5 L18,18 L17.5,16.5 L16,16 L17.5,15.5 Z",
    "flipper": "M3.5,15 C3.5,10 8,7 13,8 C16.5,8.7 19.5,10 21,13 C19.5,13 18,13 17,14 C17,17 14,19 10.5,18.5 C6.5,18 3.5,16.5 3.5,15 Z M7.5,12.5 H7.51 M13,8 C14,5.5 16.5,5 18.5,6 C18,7.5 17,8 15.5,8.3 M5,19.5 H19",
    "ducky": "M5,10 A3.5,3.5 0 1 1 12,10 L12,11 H15.5 L17.5,9 V11.5 H16 C19,11.5 20.5,13.5 20.5,15.5 C20.5,17.5 18,18.5 15,18.5 L9,18.5 C6.5,18.5 5,17 5,14.5 Z M7,8 H7.01 M3.5,21 H20.5",
    "chip2": "M7,7 H17 V17 H7 Z M9.5,9.5 H14.5 V14.5 H9.5 Z M9,3.5 V7 M12,3.5 V7 M15,3.5 V7 M9,17 V20.5 M12,17 V20.5 M15,17 V20.5 M3.5,9 H7 M3.5,12 H7 M3.5,15 H7 M17,9 H20.5 M17,12 H20.5 M17,15 H20.5",
}

# category -> (folder label, hex code, accent, second accent)
CATEGORIES = {
    "sdr": ("11 // SDR", "SD", CYAN, MAG),
    "wardrive": ("12 // WARDRIVE", "WD", TEAL, YEL),
    "sigint": ("13 // SIGINT", "SI", MAG, CYAN),
    "hamsat": ("14 // HAM+SAT", "HS", YEL, MAG),
    "device": ("15 // DEVICES", "DV", VIOLET, YEL),
}

# icon id -> (category, glyph, label, upstream icon names that should get the same art)
TOOLS = {
    # ---- 11 // SDR
    "gqrx": ("sdr", "waterfall", "GQRX", ["gqrx"]),
    "sdrpp": ("sdr", "sdrpp", "SDR++", ["sdrpp", "sdrpp-icon"]),
    "sdrangel": ("sdr", "angle", "ANGEL", ["sdrangel", "sdrangel_icon"]),
    "cubicsdr": ("sdr", "cube", "CUBIC", ["CubicSDR", "cubicsdr"]),
    "gnuradio": ("sdr", "flowgraph", "GRC", ["gnuradio-grc", "gnuradio-companion", "grc"]),
    "inspectrum": ("sdr", "inspect", "INSP", ["inspectrum"]),
    "urh": ("sdr", "bits", "URH", ["urh"]),
    "cyberether": ("sdr", "hexwave", "ETHER", ["cyberether"]),
    "sdrconnect": ("sdr", "plug", "CONN", ["SDRconnect", "sdrconnect"]),
    "sdrreceiver": ("sdr", "vfo", "VFO", ["SDRReceiver", "sdrreceiver"]),
    "hackrf": ("sdr", "board", "HACKRF", ["hackrf"]),
    "soapy": ("sdr", "bubbles", "SOAPY", []),
    "sdr-doctor": ("sdr", "doctor", "DOCTOR", []),
    "spectrum": ("sdr", "spectrum", "SWEEP", []),
    "bladerf": ("sdr", "board2", "BLADERF", []),
    "signalsdr": ("sdr", "sigpro", "SIG PRO", []),
    # ---- 12 // WARDRIVE
    "wardrive": ("wardrive", "car", "DRIVE", []),
    "wifi": ("wardrive", "wifiusb", "ADAPTER", []),
    "pineapple": ("wardrive", "pineapple", "PINEAPL", []),
    "kismet": ("wardrive", "radar", "KISMET", ["kismet"]),
    "gps": ("wardrive", "pin", "GPS", ["gpsd", "xgps"]),
    "wigle": ("wardrive", "export", "WIGLE", []),
    "airodump": ("wardrive", "airodump", "AIRO", []),
    "wavemon": ("wardrive", "bars", "WAVE", ["wavemon"]),
    "horst": ("wardrive", "histogram", "HORST", []),
    "hcxdumptool": ("wardrive", "key", "HCX", []),
    "ubertooth": ("wardrive", "bluetooth", "UBER", ["ubertooth"]),
    "btscanner": ("wardrive", "btscan", "BTSCAN", []),
    "gpsprune": ("wardrive", "track", "PRUNE", ["gpsprune"]),
    "viking": ("wardrive", "map", "VIKING", ["viking"]),
    # ---- 13 // SIGINT
    "rtl433": ("sigint", "thermo", "433", []),
    "adsb": ("sigint", "plane", "ADS-B", ["dump1090"]),
    "pager": ("sigint", "pager", "POCSAG", []),
    "direwolf": ("sigint", "aprs", "APRS", ["direwolf", "dw-icon"]),
    "gsm": ("sigint", "tower", "GSM", []),
    "lte": ("sigint", "lte", "LTE", ["falcon", "falcon-lte", "FalconGUI"]),
    "sdrtrunk": ("sigint", "handheld", "TRUNK", ["sdrtrunk"]),
    "dsd": ("sigint", "voice", "DSD", []),
    "kalibrate": ("sigint", "gauge", "KAL", []),
    "ais": ("sigint", "ship", "AIS", []),
    "dab": ("sigint", "dab", "DAB+", ["welle-io", "io.welle.welle-gui"]),
    "rfcat": ("sigint", "wand", "RFCAT", ["rfcat"]),
    # ---- 14 // HAM+SAT
    "satdump": ("hamsat", "satellite", "SATDUMP", ["satdump"]),
    "gpredict": ("hamsat", "orbit", "PREDICT", ["gpredict"]),
    "gnss": ("hamsat", "crosshair", "GNSS", []),
    "wsjtx": ("hamsat", "tones", "FT8", ["wsjtx_icon", "wsjtx"]),
    "jtdx": ("hamsat", "tones2", "JTDX", ["jtdx"]),
    "js8call": ("hamsat", "chat", "JS8", ["js8call_icon", "js8call"]),
    "fldigi": ("hamsat", "morse", "FLDIGI", ["fldigi", "flarq"]),
    "qsstv": ("hamsat", "sstv", "SSTV", ["qsstv"]),
    "qlog": ("hamsat", "logbook", "QLOG", ["qlog"]),
    "chirp": ("hamsat", "memory", "CHIRP", ["chirp", "chirpw"]),
    "xastir": ("hamsat", "mappin", "XASTIR", ["xastir"]),
    "freedv": ("hamsat", "mic", "FREEDV", ["freedv"]),
    # ---- 15 // DEVICES
    "flipper": ("device", "flipper", "FLIPPER", ["qFlipper", "qflipper"]),
    "ducky": ("device", "ducky", "DUCKY", []),
}


def glyph(name, x, y, size, color, width, glow=False):
    s = size / 24
    return (f'<g transform="translate({x},{y}) scale({s:.4f})"{" filter=\"url(#g)\"" if glow else ""}>'
            f'<path d="{G[name]}" fill="none" stroke="{color}" stroke-width="{width / s:.2f}" '
            f'stroke-linecap="round" stroke-linejoin="round"/></g>')


def label(text, y, color, size, weight=800):
    size = min(size, 46 / max(len(text), 1) * 1.55)   # long labels shrink to fit the tile
    return (f'<text x="32" y="{y}" font-family="{FONT}" font-size="{size:.1f}" font-weight="{weight}" '
            f'fill="{color}" text-anchor="middle" letter-spacing=".4">{text}</text>')


# signal-strength ticks in the top-right corner of every radio tile
def ticks(color):
    return "".join(f'<rect x="{44 + 4 * i}" y="{14 - 2.5 * i}" width="2.4" height="{3 + 2.5 * i}" rx=".6" fill="{color}"/>'
                   for i in range(3))


def neon_tool(cat, g, text):
    _, _, acc, acc2 = CATEGORIES[cat]
    return wrap(f'<rect x="5" y="5" width="54" height="54" rx="13" fill="{PANEL}" stroke="{acc}" stroke-width="2.6" filter="url(#g)"/>'
                f'<path d="M10,10 h7 M10,10 v7" stroke="{acc2}" stroke-width="2" stroke-linecap="round"/>'
                + ticks(acc2)
                + glyph(g, 18, 12, 28, acc, 2.4, True)
                + f'<rect x="12" y="44" width="40" height="0.8" fill="{acc}" opacity=".35"/>'
                + label(text, 53.5, TEXT, 8.6))


def ghost_tool(cat, g, text):
    _, _, acc, _ = CATEGORIES[cat]
    return wrap(f'<polygon points="{HEX}" fill="{TEXT}" fill-opacity=".05" stroke="{TEXT}" stroke-width="2" opacity=".9"/>'
                f'<circle cx="32" cy="7.5" r="2.6" fill="{acc}"/>'
                + glyph(g, 20, 14, 24, TEXT, 2.1)
                + label(text, 47.5, acc, 6.6, 600))


def neon_cat(code, acc, acc2):
    return wrap(f'<polygon points="{HEX}" fill="{PANEL}" stroke="{acc}" stroke-width="3" filter="url(#g)"/>'
                f'<text x="32" y="38.5" font-family="{FONT}" font-size="17" font-weight="800" fill="{acc}" '
                f'text-anchor="middle" filter="url(#g)">{code}</text>'
                f'<rect x="24" y="43" width="16" height="2" fill="{acc2}"/>')


def ghost_cat(code, acc):
    return wrap(f'<polygon points="{HEX}" fill="none" stroke="{TEXT}" stroke-width="2"/>'
                f'<text x="32" y="38" font-family="{FONT}" font-size="16" font-weight="400" fill="{TEXT}" '
                f'text-anchor="middle" letter-spacing="1">{code}</text>'
                f'<circle cx="32" cy="46" r="2.4" fill="{acc}"/>')


def hicolor_cat(code, acc, acc2):
    """128 px badge in the style of assets/icons/attackframe-*.svg (used by the plain hicolor theme)."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128">
<defs>
<filter id="softglow" x="-50%" y="-50%" width="200%" height="200%">
  <feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter></defs>
<polygon points="64,8 112,36 112,92 64,120 16,92 16,36" fill="#0b0f1a" stroke="{acc}" stroke-width="5" stroke-linejoin="round" filter="url(#softglow)"/>
<polygon points="64,20 102,42 102,86 64,108 26,86 26,42" fill="none" stroke="{acc}" stroke-width="1.2" opacity=".35"/>
<text x="64" y="78" text-anchor="middle" font-family="{FONT}" font-weight="800" font-size="34" fill="{acc}" filter="url(#softglow)">{code}</text>
<rect x="44" y="94" width="40" height="3" fill="{acc2}" opacity=".8"/>
</svg>
'''


THEMES = {"AttackFrame-Neon": (neon_tool, lambda c, a, a2: neon_cat(c, a, a2)),
          "AttackFrame-Ghost": (ghost_tool, lambda c, a, a2: ghost_cat(c, a))}


def build():
    sheets = {}
    for slug, (tool, cat) in THEMES.items():
        apps = ROOT / slug / "scalable" / "apps"
        if not apps.is_dir():
            raise SystemExit(f"{apps} missing - run scripts/gen-icon-themes.py first")
        drawn = []
        for key, (folder, code, acc, acc2) in CATEGORIES.items():
            svg = cat(code, acc, acc2)
            (apps / f"attackframe-{key}.svg").write_text(svg)
            drawn.append((f"attackframe-{key}", svg))
        for tid, (c, g, text, aliases) in TOOLS.items():
            svg = tool(c, g, text)
            for name in [f"af-sig-{tid}", *aliases]:
                (apps / f"{name}.svg").write_text(svg)
            drawn.append((tid, svg))
        sheets[slug] = drawn
    ICONS128.mkdir(parents=True, exist_ok=True)
    for key, (_, code, acc, acc2) in CATEGORIES.items():
        (ICONS128 / f"attackframe-{key}.svg").write_text(hicolor_cat(code, acc, acc2))
    return sheets


def preview(sheets):
    for slug, drawn in sheets.items():
        cols, cell = 10, 132
        rows = (len(drawn) + cols - 1) // cols
        w, h = cols * cell + 40, rows * cell + 110
        parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
                 f'<rect width="{w}" height="{h}" fill="{VOID}"/>',
                 f'<text x="24" y="52" font-family="{FONT}" font-size="28" font-weight="800" fill="{TEXT}" letter-spacing="4">'
                 f'{slug.replace("AttackFrame-", "WARMACHINE // SIGINT  ").upper()}</text>']
        for i, (name, data) in enumerate(drawn):
            x, y = 20 + (i % cols) * cell, 80 + (i // cols) * cell
            inner = data.split(">", 1)[1].rsplit("</svg>", 1)[0].replace('id="g"', f'id="g{i}"').replace("url(#g)", f"url(#g{i})")
            parts.append(f'<svg x="{x + 26}" y="{y}" width="80" height="80" viewBox="0 0 64 64">{inner}</svg>')
            parts.append(f'<text x="{x + 66}" y="{y + 102}" font-family="{FONT}" font-size="12" fill="{DIM}" '
                         f'text-anchor="middle">{name.replace("attackframe-", "af-")[:16]}</text>')
        parts.append("</svg>")
        (ROOT / f"preview-SIGINT-{slug.split('-')[1]}.svg").write_text("\n".join(parts))


if __name__ == "__main__":
    s = build()
    preview(s)
    n = sum(1 + len(a) for *_, a in TOOLS.values())
    print(f"sigint icons: {len(TOOLS)} tools + {len(CATEGORIES)} categories, {n} icon names per theme")

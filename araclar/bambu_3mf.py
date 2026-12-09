#!/usr/bin/env python3
"""kora-slicer G-code çıktısını Bambu Studio uyumlu .gcode.3mf paketine dönüştürür."""

import argparse
import hashlib
import json
import zipfile
from pathlib import Path


CONTENT_TYPES_XML = """<?xml version="1.0" encoding="UTF-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>
  <Default Extension="gcode" ContentType="text/plain"/>
  <Default Extension="md5" ContentType="text/plain"/>
  <Default Extension="config" ContentType="text/plain"/>
</Types>
"""

RELS_XML = """<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>
</Relationships>
"""

MODEL_XML = """<?xml version="1.0" encoding="UTF-8"?>
<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">
  <metadata name="Application">kora-slicer</metadata>
  <resources/>
  <build/>
</model>
"""


def _slice_info_xml(printer_id: str, model_name: str, gcode_bytes: bytes) -> str:
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<config>
  <header>
    <header_item key="X-BBL-Client-Type" value="slicer"/>
    <header_item key="X-BBL-Client-Version" value="01.09.00.00"/>
  </header>
  <plate>
    <metadata key="index" value="1"/>
    <metadata key="printer_model_id" value="{printer_id}"/>
    <metadata key="nozzle_diameters" value="0.4"/>
    <metadata key="gcode_file" value="Metadata/plate_1.gcode"/>
    <object identify_id="1" name="{model_name}" skipped="false"/>
    <filament id="1" tray_info_idx="GFL99" type="PLA" color="#00AE42" used_m="1.17" used_g="3.5"/>
  </plate>
</config>
"""


def package_3mf(
    gcode_path: Path,
    out_3mf: Path,
    printer_id: str = "N1",
    printer_name: str = "Bambu Lab A1 mini",
) -> Path:
    gcode_bytes = gcode_path.read_bytes()
    md5_hex = hashlib.md5(gcode_bytes).hexdigest()
    project_settings = {
        "printer_model": printer_name,
        "nozzle_diameter": ["0.4"],
        "filament_type": ["PLA"],
    }

    out_3mf.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_3mf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", CONTENT_TYPES_XML)
        zf.writestr("_rels/.rels", RELS_XML)
        zf.writestr("3D/3dmodel.model", MODEL_XML)
        zf.writestr("Metadata/plate_1.gcode", gcode_bytes)
        zf.writestr("Metadata/plate_1.gcode.md5", md5_hex)
        zf.writestr("Metadata/slice_info.config", _slice_info_xml(printer_id, gcode_path.stem, gcode_bytes))
        zf.writestr("Metadata/project_settings.config", json.dumps(project_settings, indent=2))
    return out_3mf


def main() -> int:
    ap = argparse.ArgumentParser(description="G-code dosyasını Bambu Studio .gcode.3mf paketine çevir")
    ap.add_argument("gcode", type=Path, help="Girdi .gcode dosyası")
    ap.add_argument("-o", "--cikti", type=Path, default=None, help="Çıktı .gcode.3mf dosyası")
    ap.add_argument("--printer-id", default="N1", help="Bambu printer_model_id (A1 Mini için N1)")
    ap.add_argument("--printer-name", default="Bambu Lab A1 mini", help="Yazıcı model adı")
    args = ap.parse_args()

    out = args.cikti or args.gcode.with_suffix(".gcode.3mf")
    res = package_3mf(args.gcode, out, args.printer_id, args.printer_name)
    print(f"Paketledi: {res}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

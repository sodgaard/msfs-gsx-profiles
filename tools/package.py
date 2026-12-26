"""Build reproducible, self-contained GSX gate profile ZIPs using the standard library."""
import argparse
import configparser
import hashlib
import json
import re
import zipfile
from io import BytesIO
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check(condition, message):
    if not condition:
        raise ValueError(message)


def package(path):
    folder = path.parent
    meta = json.loads(path.read_text(encoding="utf-8"))
    icao, variant, version = meta["icao"], meta["variant"], meta["version"]
    check(re.fullmatch(r"[A-Z0-9]{4}", icao) and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", variant), "Invalid airport or variant")
    check(folder == ROOT / "airports" / icao / variant and folder.resolve() == folder, "Unexpected path")
    check(re.fullmatch(r"\d+\.\d+\.\d+", version), "Expected major.minor.patch")
    check(meta["simulator"] == "MSFS 2024", "Check simulator")
    name = meta["file"]
    check(name == f"{icao.lower()}-{variant}-msfs2024.ini", "Unexpected INI name")
    payload = {}
    for member in [name, "README.txt"]:
        src = folder / member
        check(src.is_file() and src.resolve() == src, "Missing or linked input")
        data = src.read_bytes()
        check(0 < len(data) < 1_000_000, "Unexpected input size")
        check(not re.search(rb"(?i)(?:[A-Z]:[\\/]|https?://|\x00|/Users/)", data), "Local path or external link")
        payload[member] = data
    instructions = payload["README.txt"].decode("utf-8")
    check(name in instructions and f"v{version}" in instructions and icao in instructions, "Stale README")
    ini = configparser.ConfigParser(interpolation=None)
    ini.read_string(payload[name].decode("ascii"))
    check(not ini.defaults() and icao in ini["general"]["scenario"], "Unexpected INI header")
    expected = {"general"}
    for group in meta["groups"]:
        check(group["type"] in (2, 3, 4, 8, 9, 10) and 0 < group["span_m"] <= 100, "Invalid GSX stand settings")
        # Keep the original numbered-gate schema. Named gates and walk-in
        # positions must use the exact GSX section, including any suffix.
        check(("gates" in group) != ("stands" in group), "Choose one stand format")
        if "gates" in group:
            check(all(type(n) is int and n >= 0 for n in group["gates"]), "Bad gate number")
            keys = [f"gate {n}" for n in group["gates"]]
        else:
            keys = group["stands"]
        check(isinstance(keys, list) and keys, "Missing stands")
        for key in keys:
            check(re.fullmatch(r"(?:gate(?: [a-z])?|(?:(?:n|ne|e|se|s|sw|w|nw) )?parking) (?:0|[1-9][0-9]*)[a-z]?", key)
                  and key not in expected, f"Bad or repeated stand {key}")
            expected.add(key)
            gate = ini[key]
            check(set(gate) == {"type", "maxwingspan", "usercustomized"}, f"Extra or missing fields on {key}")
            check(gate.getint("type") == group["type"] and gate.getfloat("maxwingspan") == group["span_m"]
                  and gate["usercustomized"] == "1", f"Mismatch at {key}")
    check(len(expected) > 1 and set(ini.sections()) == expected, "Unexpected sections")
    buf = BytesIO()
    with zipfile.ZipFile(buf, "w") as archive:
        for member, data in payload.items():
            info = zipfile.ZipInfo(member, date_time=(2024, 1, 1, 0, 0, 0))
            info.create_system = 0
            info.external_attr = 32
            archive.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    result = buf.getvalue()
    with zipfile.ZipFile(BytesIO(result)) as archive:
        check(archive.testzip() is None and archive.namelist() == list(payload), "Invalid ZIP")
        check(all(archive.read(k) == v for k, v in payload.items()), "Payload mismatch")
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    target = dist / f"{icao}-{variant}-MSFS2024-GSX-v{version}.zip"
    if target.exists():
        check(target.read_bytes() == result, "Existing release differs. Review and increment version.")
    else:
        with target.open("xb") as out:
            out.write(result)
    check(target.read_bytes() == result, "Saved file differs")
    print(target.name, len(expected)-1, "stands", len(result), "bytes", hashlib.sha256(result).hexdigest())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("selection", nargs="*", help="ICAO and scenery variant, or omit both for all")
    args = parser.parse_args()
    files = sorted((ROOT / "airports").glob("*/*/profile.json"))
    if args.selection:
        files = [f for f in files if [f.parent.parent.name, f.parent.name] == args.selection]
    if not files:
        parser.error("No matching profiles. Example: TTPP stock")
    for file in files:
        package(file)

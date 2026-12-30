"""Small changes to the code on the test machine only, so that it can be built for the iPad SIMULATOR.
Never used for the real iPad app.

1. WiFi Aware (a Moblin feature we do not use) is left out, as Moblin itself does on a Mac.
2. Intel machines only: two ready-made libraries (SRT and RIST, not used by us) have no Intel simulator part.
   It is made from their Intel Mac Catalyst part by changing the platform number in every object file.

Usage: simulator_fixes.py <moblin folder> <swift packages folder> <arm64|x86_64>
"""
import plistlib
import re
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

CATALYST, IOS_SIMULATOR = 6, 7
LC_BUILD_VERSION, LC_SYMTAB = 0x32, 0x2


def leave_out_wifi_aware(moblin: Path):
    files = ["Moblin/Media/WiFiAware/WiFiAwareReceiver.swift", "Moblin/Media/WiFiAware/WiFiAwareSender.swift",
             "Moblin/View/Settings/WiFiAware/WiFiAwareSettingsView.swift", "Moblin/Various/Model/ModelWiFiAware.swift",
             "Moblin/View/Settings/Ingests/IngestsSettingsView.swift", "Moblin/Various/Model/Model.swift"]
    old = "#if !targetEnvironment(macCatalyst)"
    new = "#if !targetEnvironment(macCatalyst) && !targetEnvironment(simulator)"
    for name in files:
        path = moblin / name
        if not path.exists():
            print("not there:", name)
            continue
        text = path.read_text()
        if name.endswith("/Model.swift"):
            text, count = re.subn(re.escape(old) + r"(\s+wiFiAwareUpdated\(\))", lambda m: new + m.group(1), text)
        else:
            count = text.count(old + "\n")
            text = text.replace(old + "\n", new + "\n")
        path.write_text(text)
        print(f"WiFi Aware left out in {name}: {count}")


def intel_part(data: bytes) -> bytes:
    assert data[:4] == b"\xca\xfe\xba\xbe", "not a fat library"
    for index in range(struct.unpack(">I", data[4:8])[0]):
        cpu, _, offset, size, _ = struct.unpack(">iiIII", data[8 + 20 * index:28 + 20 * index])
        if cpu == 0x01000007:
            return data[offset:offset + size]
    raise SystemExit("no Intel part")


def for_simulator(library: bytes) -> bytes:
    data = bytearray(library)
    assert data[:8] == b"!<arch>\n"
    position, changed = 8, 0
    while position < len(data):
        header = bytes(data[position:position + 60])
        name, size = header[:16].decode("latin1").strip(), int(header[48:58])
        start = position + 60
        end = start + size
        if name.startswith("#1/"):
            start += int(name[3:])
        if bytes(data[start:start + 4]) == b"\xcf\xfa\xed\xfe":
            command = start + 32
            for _ in range(struct.unpack_from("<I", data, start + 16)[0]):
                kind, length = struct.unpack_from("<II", data, command)
                if kind == LC_BUILD_VERSION and struct.unpack_from("<I", data, command + 8)[0] == CATALYST:
                    struct.pack_into("<I", data, command + 8, IOS_SIMULATOR)
                    changed += 1
                if kind == LC_SYMTAB:
                    strings, strings_size = struct.unpack_from("<II", data, command + 16)
                    strings += start
                    table = bytes(data[strings:strings + strings_size])
                    # The Mac has two kinds of fopen, the simulator only the plain one.
                    fixed = table.replace(b"_fopen$DARWIN_EXTSN\0", b"_fopen" + b"\0" * 14)
                    fixed = re.sub(rb"\$INODE64(?=\0)", b"\0" * 8, fixed)
                    assert len(fixed) == len(table)
                    data[strings:strings + strings_size] = fixed
                command += length
        position = end + (end & 1)
    print("object files changed:", changed)
    assert changed > 0
    return bytes(data)


def add_intel_simulator(framework: Path):
    info_path = framework / "Info.plist"
    info = plistlib.loads(info_path.read_bytes())
    libraries = {library["LibraryIdentifier"]: library for library in info["AvailableLibraries"]}
    simulator = next((l for l in libraries.values() if l.get("SupportedPlatformVariant") == "simulator"), None)
    catalyst = next((l for l in libraries.values() if l.get("SupportedPlatformVariant") == "maccatalyst"), None)
    if simulator is None or catalyst is None:
        print("not a library for iPad and Mac:", framework)
        return
    # The Intel simulator part of libdatachannel is there, but half of it is missing, so it is made again.
    broken = "datachannel" in framework.name
    if "x86_64" in simulator["SupportedArchitectures"] and not broken:
        print("has an Intel simulator part:", framework.name)
        return
    old = framework / simulator["LibraryIdentifier"] / simulator["LibraryPath"]
    mac = framework / catalyst["LibraryIdentifier"] / catalyst["LibraryPath"]
    with tempfile.TemporaryDirectory() as folder:
        intel, both = Path(folder) / "intel.a", Path(folder) / "both.a"
        intel.write_bytes(for_simulator(intel_part(mac.read_bytes())))
        arm = old
        if "x86_64" in simulator["SupportedArchitectures"]:
            arm = Path(folder) / "arm.a"
            subprocess.run(["xcrun", "lipo", str(old), "-thin", "arm64", "-output", str(arm)], check=True)
        subprocess.run(["xcrun", "lipo", "-create", str(arm), str(intel), "-output", str(both)], check=True)
        old.chmod(0o644)
        old.write_bytes(both.read_bytes())
    simulator["SupportedArchitectures"] = ["arm64", "x86_64"]
    info_path.chmod(0o644)
    info_path.write_bytes(plistlib.dumps(info))
    print("Intel simulator part added:", framework.name)


def main():
    moblin, packages, machine = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
    leave_out_wifi_aware(moblin)
    if machine == "x86_64":
        found = list((packages / "artifacts").glob("**/*.xcframework"))
        print("ready-made libraries:", [f.name for f in found])
        for framework in found:
            add_intel_simulator(framework)


if __name__ == "__main__":
    main()

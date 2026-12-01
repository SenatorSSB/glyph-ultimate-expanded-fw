#!/usr/bin/env python3
"""Build a guarded ABI3 package request from a captured package STATUS reply."""
import argparse
import hashlib
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import zlib


ABI3_CAPABILITY = 1 << 11
ROOT = Path(__file__).resolve().parents[1]


def guarded_request(pkg, cfg, package_bytes, status, status_token, config_bytes,
                    mutation_token, *, target_id=0, revision=0):
    """Return an offline CREATE/UPDATE envelope. The caller owns transport."""
    if bool(target_id) != bool(revision):
        raise ValueError("UPDATE requires a positive target ID and expected revision")
    protocol = 4 if target_id else 3
    if not status_token or status.request_token != status_token or status.protocol_version != protocol:
        raise ValueError("STATUS token or protocol does not match the outstanding query")
    if (status.status != cfg.PROFILE_STORE_OK or status.write_fenced or
            status.storage_floor not in (pkg.NO_MANAGED, pkg.SUPPORTED) or
            status.transaction_operation or status.logical != pkg.LOGICAL_NONE):
        raise ValueError("a healthy and unfenced STATUS response is required")
    if not status.capability_bits & ABI3_CAPABILITY:
        raise ValueError("STATUS does not advertise ABI3 capability 0x800")
    if not status.store_incarnation or not status.store_generation:
        raise ValueError("missing store fences")
    if not mutation_token or mutation_token <= status.transaction_token_high_water:
        raise ValueError("new request token must exceed the transaction high-water mark")
    if not config_bytes or zlib.crc32(config_bytes) != status.config_generation:
        raise ValueError("captured Config does not match the STATUS generation")
    body = pkg.PackageBody.FromString(package_bytes)
    native = body.native_body
    if (body.version not in (1, 2) or not body.HasField("row") or body.row.socd_pairs or
            len(native) < 104 or native[:8] != b"GNP5\x03\x00\x03\x00" or
            struct.unpack_from("<H", native, 8)[0] != len(native) or len(native) > 3336):
        raise ValueError("expected an ABI3 managed body with empty Config SOCD pairs")
    return pkg.PackageEnvelope(
        protocol_version=protocol, operation=pkg.UPDATE_PACKAGE if target_id else pkg.CREATE_PACKAGE,
        request_token=mutation_token, expected_store_generation=status.store_generation,
        expected_store_incarnation=status.store_incarnation, expected_config_generation=status.config_generation,
        expected_config_sha256=hashlib.sha256(config_bytes).digest(), target_id=target_id,
        expected_revision=revision, package_body=package_bytes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", required=True, type=Path, help="canonical PackageBody")
    parser.add_argument("--status", required=True, type=Path, help="decoded package STATUS reply bytes")
    parser.add_argument("--status-token", required=True, type=int)
    parser.add_argument("--config", required=True, type=Path, help="matching raw Config protobuf bytes")
    parser.add_argument("--token", required=True, type=int, help="new mutation token")
    parser.add_argument("--target-id", type=int, default=0)
    parser.add_argument("--revision", type=int, default=0)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as generated:
        schema = ROOT / "schema/haybox"
        subprocess.run([sys.executable, "-m", "grpc_tools.protoc", "-I"+str(schema),
                        "--python_out="+generated, str(schema/"config.proto"), str(schema/"package.proto")],
                       check=True)
        sys.path.insert(0, generated)
        import config_pb2 as cfg
        import package_pb2 as pkg
        status = pkg.PackageResponse.FromString(args.status.read_bytes())
        request = guarded_request(pkg, cfg, args.package.read_bytes(), status, args.status_token,
                                  args.config.read_bytes(), args.token, target_id=args.target_id,
                                  revision=args.revision)
        args.out.write_bytes(request.SerializeToString(deterministic=True))


if __name__ == "__main__":
    main()

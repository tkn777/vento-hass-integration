"""Local UDP protocol of the original VENTO Expert A50-1 W."""

import asyncio
from ipaddress import IPv4Address
import socket

PORT = 4000
TIMEOUT = 1.5

CONTROL = 0x01
SETTINGS = 0x02
SLAVES = 0x1B
MASTER_ADDRESS = 0x1C

PARAMETERS = {
    0x03: ("power", 1),
    0x04: ("speed", 1),
    0x05: ("manual_speed", 1),
    0x06: ("airflow", 1),
    0x07: ("", 1),  # Observed in a compatible controller's status reply.
    0x08: ("humidity", 1),
    0x09: ("timer_mode", 1),
    0x0B: ("humidity_threshold", 1),
    0x0C: ("alarm", 1),
    0x0D: ("relay_triggered", 1),
    0x0E: ("countdown", 3),
    0x0F: ("night_duration", 3),
    0x10: ("party_duration", 3),
    0x11: ("boost_delay", 3),
    0x12: ("filter_due", 1),
    0x13: ("humidity_triggered", 1),
    0x14: ("boost", 1),
    0x15: ("humidity_enabled", 1),
    0x16: ("relay_enabled", 1),
    0x17: ("voltage_enabled", 1),
    0x19: ("voltage_threshold", 1),
    0x1A: ("voltage_triggered", 1),
    0x1B: ("slaves", 32),
    0x1C: ("master_address", 4),
    0x1F: ("cloud_enabled", 1),
    0x25: ("analog_input", 1),
}

TIMER_FIELDS = ("countdown", "night_duration", "party_duration", "boost_delay")
WRITE_COMMANDS = {
    "power": 0x03,
    "speed": 0x04,
    "manual_speed": 0x05,
    "airflow": 0x06,
    "timer_mode": 0x09,
    "humidity_threshold": 0x0B,
    "night_duration": 0x0F,
    "party_duration": 0x10,
    "boost_delay": 0x11,
    "humidity_enabled": 0x15,
    "relay_enabled": 0x16,
    "voltage_enabled": 0x17,
    "voltage_threshold": 0x19,
    "reset_filter": 0x1E,
    "cloud_enabled": 0x1F,
}


def packet(command: int, value: bytes = b"") -> bytes:
    """Encode a documented command or page request."""
    return b"mobile" + bytes((command,)) + value + b"\r\n"


def decode_reply(data: bytes) -> dict[str, int | bytes | str]:
    """Decode fields without guessing lengths for unknown parameter IDs."""
    if not data.startswith(b"master") or len(data) <= 6:
        raise ValueError("Invalid VENTO response header")

    fields = {}
    offset = 6
    while offset < len(data):
        if data[offset:] == b"\r\n":
            break
        parameter = data[offset]
        if parameter not in PARAMETERS:
            raise ValueError(f"Unknown VENTO parameter 0x{parameter:02x}")
        name, size = PARAMETERS[parameter]
        offset += 1
        value = data[offset : offset + size]
        if len(value) != size:
            raise ValueError(f"Truncated VENTO parameter 0x{parameter:02x}")
        if size == 1 and name:
            fields[name] = value[0]
        elif name == "slaves":
            fields["slave_count"] = sum(bool(item) for item in value)
            fields["slave_slots"] = ", ".join(
                str(index) for index, item in enumerate(value, 1) if item
            )
        elif name == "master_address":
            fields[name] = str(IPv4Address(value))
        elif size == 3:
            fields[name] = value
        offset += size
    return fields


def detect_timer_order(fields: dict) -> str | None:
    """Only autodetect byte order when the documented range distinguishes it."""
    values = [fields[key] for key in TIMER_FIELDS if key in fields]
    matches = [
        order
        for order in ("big", "little")
        if all(int.from_bytes(value, order) <= 86400 for value in values)
    ]
    return matches[0] if len(matches) == 1 else None


async def exchange(
    host: str, request: bytes, expected: str | None = None
) -> dict[str, int | bytes | str]:
    """Send to a single configured IPv4 address and read a reply when needed."""
    loop = asyncio.get_running_loop()
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.setblocking(False)
        async with asyncio.timeout(TIMEOUT):
            await loop.sock_sendto(sock, request, (host, PORT))
            if expected is None:
                return {}
            while True:
                data, peer = await loop.sock_recvfrom(sock, 4096)
                if peer[0] != host:
                    continue
                fields = decode_reply(data)
                if expected in fields:
                    return fields


async def read_control(host: str) -> dict[str, int | bytes | str]:
    """Read the status page, accepting the two known request encodings."""
    try:
        fields = await exchange(host, packet(CONTROL, b"\x00"), "power")
    except TimeoutError:
        fields = await exchange(host, packet(CONTROL), "power")
    if fields["power"] not in (0, 1) or fields.get("speed") not in (1, 2, 3, 4):
        raise ValueError("Invalid VENTO on/off state or speed")
    return fields

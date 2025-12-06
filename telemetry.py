from dataclasses import dataclass
from datetime import datetime
import struct
import random

@dataclass
class TelemetryPacket:
    timestamp: int # unix time
    battery_voltage: float
    battery_temp: float
    cpu_temp: float
    panel_current: float
    gyro_x: float
    gyro_y: float
    gyro_z: float

    def to_bytes(self) -> bytes:
        # 1 uint32 + 7 floats, little-endian
        fmt = "<I f f f f f f f"
        return struct.pack(
            fmt,
            self.timestamp,
            self.battery_voltage,
            self.battery_temp,
            self.cpu_temp,
            self.panel_current,
            self.gyro_x,
            self.gyro_y,
            self.gyro_z,
        )

    @staticmethod
    def from_bytes(data: bytes):
        fmt = "<I f f f f f f f"
        unpacked = struct.unpack(fmt, data)
        return TelemetryPacket(*unpacked)

def generate_sample_packet() -> TelemetryPacket:
    now = int(datetime.utcnow().timestamp())
    return TelemetryPacket(
        timestamp=now,
        battery_voltage=round(random.uniform(6.5, 8.4), 2),
        battery_temp=round(random.uniform(-10, 40), 1),
        cpu_temp=round(random.uniform(0, 80), 1),
        panel_current=round(random.uniform(0.0, 1.5), 3),
        gyro_x=round(random.uniform(-0.5, 0.5), 3),
        gyro_y=round(random.uniform(-0.5, 0.5), 3),
        gyro_z=round(random.uniform(-0.5, 0.5), 3),
    )

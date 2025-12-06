from telemetry import generate_sample_packet
from pathlib import Path

DATA_DIR = Path("telemetry_raw")
DATA_DIR.mkdir(exist_ok=True)

def save_packet():
    pkt = generate_sample_packet()
    filename = DATA_DIR / f"telemetry_{pkt.timestamp}.bin"
    with open(filename, "wb") as f:
        f.write(pkt.to_bytes())
    print(f"Saved {filename}")

if __name__ == "__main__":
    # generate multiple packets for testing
    for _ in range(20):
        save_packet()
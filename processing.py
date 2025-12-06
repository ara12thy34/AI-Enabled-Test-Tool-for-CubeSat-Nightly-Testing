from telemetry import TelemetryPacket
from pathlib import Path
import numpy as np
from sklearn.ensemble import IsolationForest

DATA_DIR = Path("telemetry_raw")
REPORTS_DIR = Path("reports")
REPORTS_DIR.mkdir(exist_ok=True)

def load_packets():
    packets = []
    for file in DATA_DIR.glob("*.bin"):
        with open(file, "rb") as f:
            data = f.read()
            pkt = TelemetryPacket.from_bytes(data)
            packets.append(pkt)
    return packets

def ai_detect_anomalies(packets):
    # Use battery_voltage & battery_temp for anomaly detection
    X = np.array([[p.battery_voltage, p.battery_temp] for p in packets])

    model = IsolationForest(contamination=0.1, random_state=42)
    model.fit(X)
    preds = model.predict(X) # 1 = normal, -1 = anomaly

    anomalies = [pkt for pkt, label in zip(packets, preds) if label == -1]
    return anomalies

def run_nightly_processing():
    packets = load_packets()
    if not packets:
        print("No telemetry to process")
        return

    anomalies = ai_detect_anomalies(packets)

    report_path = REPORTS_DIR / "latest_report.txt"
    with open(report_path, "w") as f:
        f.write(f"Total packets: {len(packets)}\n")
        f.write(f"Anomalies detected: {len(anomalies)}\n\n")
        for a in anomalies:
            f.write(str(a) + "\n")

    print(f"Report generated: {report_path}")

if __name__ == "__main__":
    run_nightly_processing()

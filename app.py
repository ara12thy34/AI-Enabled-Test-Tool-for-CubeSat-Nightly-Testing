import streamlit as st
from pathlib import Path
from telemetry import TelemetryPacket
import pandas as pd

DATA_DIR = Path("telemetry_raw")
REPORTS_DIR = Path("reports")

def load_packets_to_df():
    rows = []
    for file in DATA_DIR.glob("*.bin"):
        with open(file, "rb") as f:
            pkt = TelemetryPacket.from_bytes(f.read())
        rows.append({
            "timestamp": pkt.timestamp,
            "battery_voltage": pkt.battery_voltage,
            "battery_temp": pkt.battery_temp,
            "cpu_temp": pkt.cpu_temp,
            "panel_current": pkt.panel_current,
            "gyro_x": pkt.gyro_x,
            "gyro_y": pkt.gyro_y,
            "gyro_z": pkt.gyro_z,
        })
    if not rows:
        return pd.DataFrame()
    return pd.DataFrame(rows)

def main():
    st.title("CubeSat Nightly Test Tool")

    tab1, tab2 = st.tabs(["Telemetry Viewer", "Reports / AI"])

    with tab1:
        df = load_packets_to_df()
        if df.empty:
            st.warning("No telemetry data found.")
        else:
            st.subheader("Raw Telemetry")
            st.dataframe(df)
            st.subheader("Battery & Temp Trends")
            st.line_chart(df.set_index("timestamp")[["battery_voltage", "battery_temp"]])

    with tab2:
        latest_report = REPORTS_DIR / "latest_report.txt"
        if latest_report.exists():
            st.subheader("Latest AI Analysis Report")
            st.text(latest_report.read_text())
        else:
            st.info("No report generated yet.")

if __name__ == "__main__":
    main()

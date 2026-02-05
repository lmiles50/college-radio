#!/usr/bin/env python3
"""
College Radio Pi Player (Headless)
- Cycles through predefined college radio streams automatically
- Plays each station for 30 seconds
- Uses USB speaker (hw:2,0)
"""

import subprocess
import time

# --- Station List ---
stations = [
    ("Northeastern", "WRBB", "https://audio-edge-qse4n.yyz.g.radiomast.io/dafd1179-5404-4939-9c1c-a014c6964254"),
    ("UCLA", "UCLA Radio", "https://live.uclaradio.com/listen/ucla_radio/radio.mp3"),
    ("Harvard", "WHRB", "https://stream.whrb.org/whrb-he-aac"),
    ("Wentworth", "WIRE", "https://s3.radio.co/s11e643ed6/listen"),
    ("Rice University", "KTRU", "https://ktru.org/include/metadata.php?t=0.062201743339742155")
]

station_index = 0
player_process = None
play_duration = 30  # seconds per station

# --- ALSA USB Speaker ---
USB_ALSA = "hw:2,0"  # Card 2, device 0 (USB speaker)

# --- Function to play a station ---
def play_station(index):
    global player_process
    name, call, url = stations[index]
    print(f"\nPlaying {name} - {call}")

    # Stop previous player if running
    if player_process:
        player_process.terminate()

    # Start mpv process with USB speaker
    player_process = subprocess.Popen([
        "mpv",
        "--no-video",
        f"--audio-device=alsa/{USB_ALSA}",
        url
    ])

# --- Main loop ---
try:
    while True:
        play_station(station_index)
        time.sleep(play_duration)
        station_index = (station_index + 1) % len(stations)
except KeyboardInterrupt:
    print("\nExiting...")
finally:
    if player_process:
        player_process.terminate()

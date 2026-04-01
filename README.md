# i-harmonium & Web Audio Drumset

A web-based musical instrument suite that utilizes your laptop's physical lid angle to control hardware-level audio modulation! Press keys to play and push your laptop lid down to alter the pitch of the sounds dynamically.

This project contains two distinct instruments:
1. **i-Harmonium**: A traditional Indian harmonium simulation (uses lid angle like air bellows).
2. **Web Audio Drumkit**: A fully synthesized, 808-style drum machine with a built-in mix panel (uses lid angle as a global pitch envelope/wah effect).

## Requirements

- Python 3.7+
- `websockets` library
- `pybooklid` library (for MacBook lid sensor)
- A web browser (Chrome, Firefox, Safari, etc.)
- A MacBook with a working lid angle sensor

## Installation

1. **Set up a virtual environment** (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install required Python packages**:
   ```bash
   pip install websockets pybooklid
   ```

## Running the Instruments

Each instrument uses its own dedicated Python WebSocket server (bridge) to read the laptop lid in real-time. 

### 🎹 1. Playing the i-Harmonium

1. Start the harmonium backend (Port 8765):
   ```bash
   python harmonium.py
   ```
2. Open `harmonium.html` in your web browser. Click the screen to activate audio.
3. Hold the white/black piano keys shown on screen and slowly close your lid to push air into the simulated bellows!

### 🥁 2. Playing the Drum Machine

1. Start the drumset backend (Port 8766):
   ```bash
   python drums.py
   ```
2. Open `drums.html` in your web browser. Click the screen to activate audio.
3. You'll see a visual array of acoustic drums and an 8-channel mixer. Use your keyboard (`Z, X, R, W, E, A, S, D`) to trigger hits.
4. Try closing the laptop lid while hitting the drums—the angle of the lid is mapped directly to a global pitch modulation envelope, allowing you to manually sweep the drums' frequencies!

## Tips

- Both interfaces support multiple browser clients connected simultaneously.
- Use the **Kit Mixer** on the left side of the drum interface to individually adjust the gain of the Kick, Snare, Toms, and Cymbals.
- A built-in Dynamics Compressor protects the drum audio engine from digital clipping when you play multiple loud drums simultaneously.

## Troubleshooting

**No sound?**
- Make sure you clicked on the page once to activate audio.

**WebSocket connection failed?**
- Always ensure you start the `.py` script (e.g. `python drums.py`) before relying on sensor data.
- If you crashed a script, the lid sensor might remain locked. Run `lsof -ti:8765 | xargs kill -9` (or `8766`) to clear the ghost instances.

## License

Feel free to use and modify this project as you wish!

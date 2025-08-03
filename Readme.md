# rt-audio-pilot

**Real-Time Audio Pilot** is a lightweight Python tool for real-time audio augmentation.  
It uses [Silero VAD](https://github.com/snakers4/silero-vad) (Voice Activity Detection) to detect when the user is speaking, and performs audio transformations (like volume adjustment) only during active speech.

This project serves as a base for more advanced real-time audio applications, such as accent correction, voice tuning, and noise suppression.

---

## Features

- Real-time microphone input/output using `sounddevice`
- Voice Activity Detection using Silero VAD
- Audio passthrough with volume attenuation when speaking
- Modular callback design, ready for integrating speech effects

---

## Requirements

Install dependencies via pip:


---

## Usage

1. Clone the repository:
    ```bash
    git clone https://github.com/your-username/rt-audio-pilot.git
    cd rt-audio-pilot
    ```
2. Install dependencies:
    ```bash
    pip install torch sounddevice
    ```
3. Run the script:
    ```bash
    python audio_passthrough.py
    ```

You should see:

When you speak, the terminal logs:

---

## What it does

- **When speech is detected:**  
  The microphone input is passed to your output device with 20% reduced volume.

- **When speech is not detected:**  
  The output is muted completely.


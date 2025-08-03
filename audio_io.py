import sounddevice as sd
import torch

# Settings
samplerate = 16000
channels = 1
blocksize = 512  # Silero VAD expects 512 for 16kHz

# Load Silero VAD model from torch.hub
model, utils = torch.hub.load(
    repo_or_dir='snakers4/silero-vad',
    model='silero_vad',
    trust_repo=True
)
(get_speech_timestamps, save_audio, read_audio, VAD, collect_chunks) = utils

# Initialize VAD object
vad = VAD(model)

# Track speech state
speech_active = [False]  # Use a mutable type for callback scope

def passthrough_callback(indata, outdata, frames, time, status):

    audio_block = torch.from_numpy(indata.flatten())
    vad_result = vad(audio_block)

    # Update speech state based on VAD result
    if vad_result is not None:
        if 'start' in vad_result:
            if not speech_active[0]:  # Only print when transitioning from not speaking to speaking
                print("You started speaking")
            speech_active[0] = True
        elif 'end' in vad_result:
            if speech_active[0]:  # Only print when transitioning from speaking to not speaking
                print("You stopped speaking")
            speech_active[0] = False

    # Relay audio only if speech is active
    if speech_active[0]:
        outdata[:] = indata * 0.8  # Attenuate volume by 20%
    else:
        outdata[:] = 0

#print(sd.query_devices())

with sd.Stream(samplerate=samplerate,
               blocksize=blocksize,
               dtype='float32',
               channels=channels,
               callback=passthrough_callback):
    print("Mic passthrough with VAD running... Press Ctrl+C to stop.")
    try:
        while True:
            sd.sleep(1000)
    except KeyboardInterrupt:
        print("Stopped.")

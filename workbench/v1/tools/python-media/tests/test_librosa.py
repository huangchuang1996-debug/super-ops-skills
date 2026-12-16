import json, numpy as np, librosa
path = "tests/click-120bpm.wav"
y, sr = librosa.load(path, sr=22050, mono=True)
print(f"loaded sr={sr} samples={len(y)} duration={len(y)/sr:.3f}s max_amp={float(abs(y).max()):.3f}")
tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
tempo_f = float(np.asarray(tempo).flat[0])
beats_l = [float(b) for b in np.asarray(beats).flat]
print(f"tempo={tempo_f:.3f} beats={beats_l}")
onsets = librosa.onset.onset_detect(y=y, sr=sr, units="time", backtrack=False)
onsets_l = [float(o) for o in np.asarray(onsets).flat]
print(f"onsets={onsets_l}")
expected_all = [0.0,0.5,1.0,1.5,2.0,2.5,3.0,3.5]
for label, arr in [("beats", beats_l), ("onsets", onsets_l)]:
    print(f"--- {label} vs expected_all {expected_all} ---")
    for e in expected_all:
        nearest = min(arr, key=lambda x: abs(x-e)) if arr else None
        print(f"expected {e:.1f}s nearest {nearest:.3f}s err {nearest-e:+.3f}s within0.05={abs(nearest-e)<=0.05}")
print(json.dumps({"tempo": tempo_f, "beats": beats_l, "onsets": onsets_l}))

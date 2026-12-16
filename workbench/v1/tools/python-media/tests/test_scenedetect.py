import json
from scenedetect import detect, ContentDetector
scenes = detect("tests/sample-cuts.mp4", ContentDetector(threshold=27.0))
print(f"scenes={len(scenes)}")
for i,(s,e) in enumerate(scenes):
    print(f"scene {i}: start={s.get_seconds():.3f}s end={e.get_seconds():.3f}s start_frame={s.get_frames()} end_frame={e.get_frames()}")
cuts=[float(s.get_seconds()) for s,e in scenes[1:]] if len(scenes)>1 else []
print(f"cuts={cuts} expected=[3.0] errors={[round(c-3.0,3) for c in cuts]}")
print(json.dumps({"scenes": [[float(s.get_seconds()), float(e.get_seconds())] for s,e in scenes], "cuts": cuts}))

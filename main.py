import os

ENTRY = """LOCK-THE-LOOK (Pip: round teal fox kit, amber scarf, white left ear-tip)
1) REF SHEET first: front/side/3-4/back + 6 expressions. Paste anchors verbatim every prompt: "round teal fox kit, cream muzzle, amber scarf, white left ear-tip, big amber eyes, 2-head proportions, soft 3D clay".
2) SHOT TEMPLATE: [anchors]+[action]+[locked-off 35mm, eye-level]+[warm window key, soft fill]+negative "no extra limbs/text/outfit change/morphing".
3) CONTINUITY: same seed + character-ref/IP-adapter 0.8 every shot; wardrobe/props locked; start each shot from previous last frame; 3-5s shots, cut on movement.
4) SOUND: one voice profile (pitch/speed fixed); dialogue first, animate to audio; lip-sync pass; ambience -24dB, music -18dB under voice, SFX on cuts only.
5) QC: upscale 2x, 24fps, deflicker; reject frames where ear-tip/scarf/eyes drift; export 1080x1920, -14 LUFS.
FIX: face drifts->ref up, motion down; flicker->shorter shot; voice shifts->same profile, never re-clone."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

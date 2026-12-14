import os

TEXT = """LOCKED LOOK:Pip,copper-fox courier.
1 SHEET:front/side/back/3-4,3 expressions,3 poses,white bg;best=REF.Identity verbatim:"Pip,copper fox,amber eyes,notched L ear,teal scarf,cream muzzle,chibi 3-head,flat2D,thick ink,#E86A2C/#0E7C7B/#FFF3D6".
2 SHOT:[identity]+[1 verb]+[place≤3 props]+[WS/MS/CU,35mm,eye-level]+[warm key L].Neg:"extra fingers,outfit change,new markings,photoreal,text".4-6s,16:9,24fps.
3 LOCK:seed4217;REF weight.8-1;LoRA/adapter trigger pipfox,.7.Wardrobe/props/bg frozen;1 change/retake.End frame N=start N+1;cut on action,match eyeline.
4 SOUND:1 voice:"bright,140wpm,pitch+2" always.Dialogue first,≤12 words,0.3s pauses;lip-sync,check p/b/m framewise.Ambience-28dB,music-18 duck-6 under speech,SFX on contact.
5 QC:edit→upscale2x;interpolate if judder.Reject notch/scarf/eye drift,hand morph,flicker>2f:seed+1,motion-.2,REF+.1.H.264 1080p CRF18,AAC48k,-14LUFS.
6 FIX:drift→REF up,short CU;outfit→identity+neg;flicker→lock bg,denoise;sync→shorten line;voice→never regen/scene."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))

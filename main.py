from pathlib import Path


FORMULA = """ID Mara Vale (verbatim; slots only): long oval/taper jaw/high cheeks; almond amber eyes,gap=1 eye; straight dark brows,L notch; narrow straight nose; thin upper/full lower lip,cupid bow; warm olive,pores+freckles; widow peak,shoulder auburn curls; gold crescent below R eye; 7.5-head,narrow shoulders.
STYLE painted 3D editorial;#17233F/#2B8C87/#E4A64A;canvas grain;50mm;key UL45°/4300K,amber R rim/5600K;fill1:3;med-high contrast,cool shadows.
P=[ID][POSE=3/4][WARDROBE=teal coat][CAM=eye-level][SCENE=indigo];same STYLE. NEG=face/eye drift,wax skin,no crescent,bad hands,warm key,neon,blur.
RUN: seed41726; face/style refs .90/.85; CFG6;1024².
EX ID+STYLE: Kyoto rain walk/teal/full-body eye-level; library seated-read/cream blouse/medium 3/4; moonlit roof reach/charcoal jacket/low wide.
QA/10: eyes shape/gap≥9; hands(5 fingers+joints)≥9; likeness drift≥9; light dir/shadow≥9; ΔE palette≤8; grain/noise≥8. Fix pose/hands→crop→light/style; same seed; ID locked.
REUSE: new ID+marker only."""

assert 1 <= len(FORMULA) <= 1000
output = Path("/output")
output.mkdir(parents=True, exist_ok=True)
(output / "entry.txt").write_text(FORMULA, encoding="utf-8")
print(len(FORMULA))

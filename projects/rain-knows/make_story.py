"""Writes story.json for 'The Rain Knows Who Did It'. Run from the studio folder:
usage: python projects/rain-knows/make_story.py
Adapted helpers from references/long-story-example.py (helpers, not its story)."""
import json, os, math

HERE = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["words"]
fr = lambda i: round(W[i]["t"] * 30)
shots = []

# ---------------------------------------------------------------- scenes
BLUE_SKY = {"top": "#4f86d8", "horizon": "#b4d2f4", "gradientHeight": 0.5, "haze": "#e2edf9", "hazeHeight": 0.06, "cloudLight": "#ffffff", "cloudDark": "#aebcd8", "cloudCover": 0.36, "cloudScale": 1.3, "cloudSeed": 5}
DAY_POST = {"toneMapping": "none", "exposure": 0.92, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.95}, "ao": {"radius": 1.2, "intensity": 1.0},
            "grade": {"saturation": 1.09, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.05, 0.99, 0.92], "gamma": 1, "vignette": 0}}
FOG = {"sky": BLUE_SKY, "fog": {"color": "#d6dcee", "density": 0.0032},
       "lights": {"hemi": {"sky": "#d8e0f4", "ground": "#8f8270", "intensity": 0.82}, "key": {"color": "#ffe2b8", "intensity": 2.8, "from": [0.55, 0.62, 0.6], "shadow": True}},
       "post": DAY_POST}
DUSK = {"sky": {"top": "#7f5f96", "horizon": "#e8a0a0", "gradientHeight": 0.55, "haze": "#eab0a8", "hazeHeight": 0.06, "cloudLight": "#f6c8c0", "cloudDark": "#8f6488", "cloudCover": 0.5, "cloudScale": 1.2, "cloudSeed": 4},
        "lights": {"hemi": {"sky": "#c79ab4", "ground": "#4a2a30", "intensity": 1.0}, "key": {"color": "#ffc4a4", "intensity": 2.2, "from": [0.4, 0.5, 0.8], "shadow": True}}}
LATE_POST = {"toneMapping": "none", "exposure": 0.85, "bloom": {"strength": 0.25, "radius": 0.6, "threshold": 0.95}, "ao": {"radius": 1.2, "intensity": 1.0}, "grade": {"saturation": 1.05, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.03, 0.99, 0.94], "gamma": 1, "vignette": 0}}
LATE = {"lights": {"hemi": {"sky": "#e8cdb8", "ground": "#8a6a58", "intensity": 0.8}, "key": {"color": "#ffe2c0", "intensity": 2.3, "from": [0.5, 0.42, 0.7], "shadow": True}}, "post": LATE_POST}
NIGHT_POST = {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.36, "radius": 0.8, "threshold": 0.92}, "ao": {"radius": 1.5, "intensity": 1}, "grade": {"saturation": 1.05, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.05, 0.97, 0.9], "gamma": 1, "vignette": 0}}
NIGHT_L = {"post": NIGHT_POST, "lights": {"hemi": {"sky": "#9a6a60", "ground": "#3a2018", "intensity": 1.5}, "key": {"color": "#ffe8dc", "intensity": 2.8, "from": [0.35, 0.6, 0.8], "shadow": True}}}
KITCH_L = {"lights": {"hemi": {"sky": "#e6ddd2", "ground": "#8a7a6a", "intensity": 1.55}, "key": {"color": "#ffe6c0", "intensity": 2.5, "from": [-0.55, 0.6, 0.6], "shadow": True}}}
SIGN_AWAY = {"sign": {"x": -9.55, "y": -80, "z": -18, "w": 4, "h": 7, "panel": "#786a92", "trim": "#847690", "glyph": "#8f8068", "yaw": 0}}
SCENES = {
    "street":    dict(set="fireStreet", setParams={"houses": {"lit": 0.15}}, look="DAY_SUN", lookOverrides=FOG, shadow={"focus": [0, 0, -8], "extent": 44}),
    "streetLate":dict(set="fireStreet", setParams={"houses": {"lit": 0.4}}, look="DAY_SUN", lookOverrides=LATE, shadow={"focus": [0, 0, -8], "extent": 44}),
    "dusk":      dict(set="fireStreet", setParams={"houses": {"lit": 0.55}, "flames": False}, look="DUSK_MAGENTA", lookOverrides=DUSK, shadow={"focus": [0, 0, -8], "extent": 44}),
    "night":     dict(set="fireStreet", setParams={"houses": {"lit": 0.75}, "flames": False}, look="NIGHT_EMBER", lookOverrides=NIGHT_L, shadow={"focus": [0, 0, -8], "extent": 44}),
    "plaza":     dict(set="tabletPlaza", setParams=SIGN_AWAY, look="DAY_COOL", lookOverrides={"sky": BLUE_SKY, "lights": {"hemi": {"sky": "#d8e0f4", "ground": "#8f8270", "intensity": 0.9}, "key": {"color": "#ffe2b8", "intensity": 2.6, "from": [0.5, 0.62, 0.62], "shadow": True}}, "post": DAY_POST}, shadow={"focus": [0, 0, -4], "extent": 30}),
    "plazaHot":  dict(set="tabletPlaza", setParams=SIGN_AWAY, look="DAY_SUN", lookOverrides=FOG, shadow={"focus": [0, 0, -4], "extent": 30}),
    "kitchen":   dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_L, shadow={"focus": [-4, 3, -3], "extent": 26}),
    "field":     dict(set="nightField", setParams={"ground": {"dark": "#7a6a4a", "light": "#a8946c"}, "houses": {"lit": 0.08}}, look="DAY_SUN", lookOverrides=FOG, shadow={"focus": [0, 0, -10], "extent": 50}),
    "river":     dict(set="waterStreet", setParams={"ground": {"stone": "#cdb98e", "stoneDark": "#a8946c", "gap": "#8a7858"}}, look="DAY_SUN", lookOverrides=FOG, shadow={"focus": [6, 0, -14], "extent": 50}),
    "riverDusk": dict(set="waterStreet", setParams={"ground": {"stone": "#cdb98e", "stoneDark": "#a8946c", "gap": "#8a7858"}}, look="DUSK_MAGENTA", lookOverrides=DUSK, shadow={"focus": [6, 0, -14], "extent": 50}),
    "riverNight":dict(set="waterStreet", setParams={"ground": {"stone": "#c8b48a", "stoneDark": "#9a8662", "gap": "#6a5838"}}, look="NIGHT_EMBER", lookOverrides=NIGHT_L, shadow={"focus": [6, 0, -14], "extent": 50}),
    "aerial":    dict(set="aerialKingdoms", look="DAY_SUN", lookOverrides={"sky": BLUE_SKY, "fog": {"color": "#cfdcf2", "density": 0.0011}, "lights": {"hemi": {"sky": "#dfe6ff", "ground": "#9a948c", "intensity": 0.95}, "key": {"color": "#fff0d8", "intensity": 3.2, "from": [0.55, 0.62, 0.6], "shadow": True}}}, shadow={"focus": [0, 0, -600], "extent": 700}),
}

# ---------------------------------------------------------------- helpers
def A(ch, x, z, yaw=0, face="neutralTalk", faces=(), clips=(), **kw):
    a = {"character": ch, "pos": [x, z], **({} if yaw is None else {"yaw": yaw}), "faces": [{"f": 0, "v": face}] + [{"word": w, "v": v} for w, v in faces]}
    if clips: a["clips"] = [({"clip": c, "word": w} if isinstance(w, int) and w >= 0 else {"clip": c, "at": w}) for c, w in clips]
    a.update(kw); return a
TALKERS = {"neutralTalk", "bigHappy", "smug", "angryTalk", "dotSmile", "worried", "deadpan", "happyArcs", "angryFrown", "nervous", "laugh", "eyesClosedTalk"}
PAIR = {"neutralTalk": "eyesClosedTalk", "bigHappy": "laugh", "laugh": "bigHappy", "worried": "nervous", "nervous": "worried", "blank": "worried", "deadpan": "blank", "smug": "happyArcs",
        "dotSmile": "happyArcs", "happyArcs": "dotSmile", "angryFrown": "angryTalk", "angryTalk": "angryFrown", "hollowShock": "blank", "scream": "hollowShock", "grittedAngry": "angryTalk", "disgust": "deadpan"}
HELD = lambda clip: (clip, -990)

def cam(target, frm, push=0.2, whip=None, out=None, shake=None, fov=47, rise=0, pan=None, to=None):
    t = list(target); p0 = list(frm)
    near = math.dist(p0, t) < 9.5
    p1 = list(to) if to else [p0[i] + (t[i] - p0[i]) * (min(push, 0.05) if near else push * 1.3) for i in range(3)]; p1[1] += rise
    if not to: p1[0] += 0.9 * (1 if p0[0] >= t[0] else -1) * (-1 if len(shots) % 2 else 1)
    keys = []
    if whip: keys += [{"f": -1, "pos": p0, "target": [t[0] + whip, t[1], t[2]]}, {"f": 4, "pos": p0, "target": t, "ease": "easeOutCubic"}]
    else: keys += [{"u": 0, "pos": p0, "target": t}]
    t1 = pan if pan else t
    if out:
        keys += [{"u": 0.9, "pos": p1, "target": t1, "ease": "linear"}, {"u": 1.07, "pos": p1, "target": [t1[0] + out, t1[1], t1[2]], "ease": "easeInQuart"}]
    else: keys += [{"u": 1, "pos": p1, "target": t1, "ease": "linear"}]
    c = {"fov": fov, "keys": keys}
    if shake: c["shake"] = shake
    return c
def med(x, z, side=3.0, dist=11.5, h=4.4, ty=3.9, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def close(x, z, side=1.6, dist=8.0, h=4.8, ty=4.7, **kw):
    kw["push"] = min(kw.get("push", 0.07), 0.07)   # lesson: close-up pushes at most 8 % or the head is cropped
    return cam([x, ty, z], [x + side, h, z + dist], **kw)
def wide(x, z, side=7, dist=30, h=8, ty=5, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def track(target, frm, delta, push=0.0, shake=None):
    t1 = [target[i] + delta[i] for i in range(3)]; p1 = [frm[i] + delta[i] + (t1[i] - frm[i] - delta[i]) * push for i in range(3)]
    c = {"fov": 47, "keys": [{"u": 0, "pos": list(frm), "target": list(target)}, {"u": 1, "pos": p1, "target": t1, "ease": "linear"}]}
    if shake: c["shake"] = shake
    return c
IMPACT = lambda f=0: [{"f0": f, "f1": f + 10, "ampDeg": [0.5, 0.5], "mode": "alt", "decay": 0.75}]

CUE = [0]; NIGHT = [False]
def cloud(x, z, kind="pillow", cue=None, appear=None, pour=None, vanish=None, **kw):
    base = {"pillow": dict(pos=[x, 7.3, z], size=3.0, dark=0.3), "barn": dict(pos=[x, 11.5, z - 1], size=15, dark=0.5, rain=0.6), "mid": dict(pos=[x, 9.5, z], size=7, dark=0.45)}[kind]
    v = {"type": "cloud", **base, **kw}
    if NIGHT[0]: v.setdefault("glow", 0.22)
    for k, w in (("appear", appear), ("pour", pour), ("vanish", vanish)):
        if w is not None: v[k] = fr(w) - fr(CUE[0])
    return v
RAIN = lambda c=(0, 13, -4), n=2600: {"type": "rain", "count": n, "box": [44, 30, 34], "centre": list(c)}
STEAM = lambda pos, n=14, size=7, color="#e6e2de", op=0.35: {"type": "steam", "pos": list(pos), "count": n, "spread": 8, "rise": 9, "size": size, "color": color, "opacity": op}
def props(*items): return {"type": "props", "items": [dict(i) for i in items]}
def crowd(area, n, pal="water", facing=0, cheer=0.0, seed=1, **kw): return {"palette": pal, "count": n, "area": list(area), "facing": facing, "cheer": cheer, "seed": seed, **kw}
def TOWN(seed=1, cheer=0.0, z0=-70, z1=-14, mood="calm", walk=0.4, run=False):
    w = dict(mood=mood, walk=walk, walkDir=0, bothWays=True, run=run)
    return [crowd([-8, z0, 12, z1], 34, "water", 0, cheer, seed, **w), crowd([-8, z0, 12, z1], 26, "fire", 0, cheer, seed + 7, **w),
            crowd([-8, z0 - 70, 14, z0 - 4], 26, "water", 0, cheer, seed + 3, **w), crowd([7, z1 + 1, 13, z1 + 9], 5, "fire", -40, cheer, seed + 5, mood=mood)]
def SIDES(seed=1, mood="calm", walk=0.5, run=False, z0=-80, z1=-4):
    w = dict(mood=mood, walk=walk, walkDir=0, bothWays=True, run=run)
    return [crowd([-8, z0, -2.5, z1], 22, "water", 60, 0, seed, **w), crowd([6.5, z0, 13, z1], 22, "fire", -60, 0, seed + 4, **w)]

def RIVERBED(water=False):
    it = [dict(shape="box", pos=[-9.0, 1.3, -180], size=[1.4, 2.6, 400], color="#8a8c96"), dict(shape="box", pos=[20.5, 1.6, -180], size=[2.0, 3.2, 400], color="#8a8c96"), dict(shape="box", pos=[24.5, 1.5, -180], size=[6, 3.0, 400], color="#b8a888"),
          dict(shape="box", pos=[5.7, 8.2, -64], size=[31, 1.3, 5.5], color="#9a9ca6"), dict(shape="box", pos=[5.7, 9.4, -61.4], size=[31, 1.1, 0.5], color="#7c7e88"), dict(shape="box", pos=[5.7, 9.4, -66.6], size=[31, 1.1, 0.5], color="#7c7e88"),
          dict(shape="box", pos=[-2.5, 3.8, -64], size=[2.4, 7.6, 5], color="#8a8c96"), dict(shape="box", pos=[13.5, 3.8, -64], size=[2.4, 7.6, 5], color="#8a8c96")]
    for k, z in enumerate((-6, -20, -36)): it += [dict(shape="cyl", pos=[-7.6, 1.6, z], size=[0.3, 3.2], color="#5a4030"), dict(shape="cyl", pos=[-7.6, 2.7, z], size=[0.38, 0.3], color="#c8b48a")]
    if not water:
        for k in range(16): it.append(dict(shape="box", pos=[-5 + (k * 7.3) % 23, 0.03, -4 - k * 5.1], size=[0.22, 0.05, 3.2 + (k % 3)], color="#7a6a4c", rotY=(k * 53) % 180))
        it += [dict(shape="cyl", pos=[2.5, 0.35, -9], size=[0.9, 0.7, 0.7], color="#6a4a30", rotZ=90), dict(shape="box", pos=[14, 0.3, -18], size=[2.2, 0.6, 1.4], color="#8a6a48", rotY=30)]
    return it

def BROKEN_CLOCK(x, z):
    return [dict(shape="cyl", pos=[x, 3.0, z], size=[0.5, 6.0], color="#4a3a2a"),
            dict(shape="cyl", pos=[x, 6.3, z - 0.2], size=[1.55, 0.5], color="#2a2a2e", rotX=90),
            dict(shape="cyl", pos=[x, 6.3, z - 0.45], size=[1.3, 0.06], color="#e8e2d0", rotX=90),
            dict(shape="box", pos=[x, 6.3, z - 0.55], size=[0.1, 0.9, 0.06], color="#20202a", rotZ=35),
            dict(shape="box", pos=[x + 0.45, 6.0, z - 0.55], size=[0.08, 0.6, 0.06], color="#20202a", rotZ=110)]
def CRACKED_WINDOW(x, z):
    return [dict(shape="box", pos=[x, 3.0, z], size=[2.6, 2.6, 0.2], color="#8a6a48"),
            dict(shape="box", pos=[x, 3.0, z + 0.06], size=[2.2, 2.2, 0.1], color="#a8d0e0"),
            dict(shape="box", pos=[x, 3.0, z + 0.12], size=[0.05, 2.0, 0.05], color="#f0f0f0", rotZ=25),
            dict(shape="box", pos=[x + 0.4, 3.4, z + 0.12], size=[0.05, 1.2, 0.05], color="#f0f0f0", rotZ=-35)]
def BUCKETS(x, z):
    return [dict(shape="cyl", pos=[x, 0.6, z], size=[0.55, 1.0, 0.45], color="#6a7a8a"),
            dict(shape="cyl", pos=[x + 1.0, 0.6, z + 0.3], size=[0.55, 1.0, 0.45], color="#6a7a8a")]
def GARDEN(x, z):
    out = []
    for dx in (-2.0, 0.6, 3.2):
        out += [dict(shape="box", pos=[x + dx, 0.35, z - 1.0], size=[2.0, 0.5, 1.4], color="#6a4a30"),
                dict(shape="box", pos=[x + dx, 0.62, z - 1.0], size=[1.7, 0.1, 1.1], color="#4f8a3a")]
    return out

def S(id, cue, scene, actors, camera, vfx=(), crowds=(), sound=None, **over):
    vfx = list(vfx)
    for i, a in enumerate(actors):
        if a.get('talk') is False: del a['talk']
        elif 'talk' not in a and i == 0 and a['faces'][0]['v'] in TALKERS: a['talk'] = True
    NIGHT[0] = False
    s = {"id": f"{len(shots) + 1:02d}_{id}", "cue": cue, **json.loads(json.dumps(SCENES[scene])), "actors": actors, "camera": camera}
    if vfx: s["vfx"] = list(vfx)
    if crowds: s["crowds"] = list(crowds)
    if sound: s["sound"] = sound
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(s.get(k), dict): s[k] = {**s[k], **v}
        else: s[k] = v
    sfx, layers = list(MANUAL_SFX.get(cue, [])), {}
    def layer(kind, gain, at_=0): layers[kind] = max(layers.get(kind, (-99, 0))[0], gain), min(layers.get(kind, (0, at_))[1], at_)
    for v in vfx:
        if v["type"] == "cloud":
            big = v.get("size", 3) >= 10
            if "appear" in v: sfx.append({"type": "pop", "at": max(0, v["appear"])})
            if "pour" in v:
                if big: layer("rain_heavy", 4, max(0, v["pour"]))
                else: sfx.append({"type": "splash", "at": max(0, v["pour"])})
            elif v.get("rain", 0.5) > 0 and "vanish" not in v:
                layer("rain_light", (0 if big else -9) + (4 if v.get("rain", 0.5) > 0.9 else 0))
        elif v["type"] == "rain": layer("rain_heavy" if v.get("count", 3000) >= 1000 else "rain_light", 0)
        elif v["type"] == "flame": layer("fire", 0 if sum(1 for q in vfx if q["type"] == "flame") >= 3 else -5)
        elif v["type"] == "water": layer("splash", -8)
    # world beds by what is on screen
    if scene.startswith("street"):
        layer("fire", -22)                                   # the fire bowls along the kerb
    if any(c.get("mood") in ("worried", "panic") for c in crowds):
        layer("crowd_panic", -18)                            # the worried square during the drought
    sfx += [{"type": k, "at": at_, "dur": "shot", "gain": g} for k, (g, at_) in layers.items()]
    sfx = [x for x in sfx if os.path.exists(os.path.join(HERE, "..", "..", "sfx", x["type"] + ".wav"))]
    if sfx: s["sfx"] = sfx
    shots.append(s)
MANUAL_SFX = {
    193: [{"type": "clock_tick", "at": 0, "dur": "shot", "gain": -4}],
    234: [{"type": "clock_tick", "at": 0, "dur": "shot", "gain": -4}],
    62:  [{"type": "transition", "at": 0}],
    186: [{"type": "transition", "at": 0}],
    227: [{"type": "transition", "at": 0}],
    329: [{"type": "transition", "at": 0}],
    389: [{"type": "transition", "at": 0}],
    353: [{"type": "drip", "at": 0, "gain": -2}],
    255: [{"type": "splash", "at": 0, "gain": -9}],
    383: [{"type": "splash", "at": 0, "gain": -8}],
}
def at(cue, night=False): CUE[0] = cue; NIGHT[0] = night; return cue

# ================================================================ A. the law (0-61)
S("world", at(0), "street", [A("narrator", -2, -11, 20, "deadpan")], wide(0, -13, side=9, dist=34, h=11, whip=-9, push=0.25), crowds=TOWN(1), sound="whoosh")
S("rainfalls", at(3), "street", [A("narrator", 0, -6, 12, "deadpan")], med(0, -6, push=0.22), vfx=[cloud(0, -6, appear=6)], crowds=TOWN(1))
S("lie", at(12), "street", [A("jeb", 0, -6, 12, "happyArcs", faces=[(22, "hollowShock")], look=[0, -0.05])], med(0, -6, push=0.22), vfx=[cloud(0, -6, appear=22)], crowds=TOWN(2))
S("steal", at(27), "street", [A("bruno", 2, -8, None, "worried", clips=[("walk", -1000)], to=[2, -14])], cam([2, 4.4, -8], [3, 4.6, 5.5], push=0.2), vfx=[cloud(2, -8, follow=0, lag=6)], crowds=TOWN(2))
S("dry", at(36), "street", [], wide(0, -14, side=7, dist=30, h=9, push=0.2), crowds=TOWN(3))
S("rule", at(42), "plaza", [A("narrator", 0, 0, 10, "deadpan")], med(0, 0, side=-3, push=0.22), crowds=[crowd([-8, -14, 10, -6], 16, "water", 0, 0, 4)], sound="whoosh")
S("never", at(47), "plaza", [A("narrator", -2, 0, 15, "worried"), A("ada", 3, 0, -15, "smug")], med(0, 0, side=0.5, dist=12.5, push=0.2), vfx=[cloud(3, 0, appear=50)], crowds=[crowd([-8, -14, 10, -6], 16, "water", 0, 0, 5)])
S("dryclean", at(55), "plaza", [A("ada", 0, 0, 0, "smug")], close(0, 0, push=0.22), crowds=[crowd([-8, -14, 10, -6], 14, "water", 0, 0, 6)])

# ================================================================ B. the weird part (62-84)
S("weird", at(62), "plaza", [A("narrator", 0, 0, 10, "smug", clips=[("shrugOut", 63)])], med(0, 0, whip=9, push=0.22), sound="whoosh", crowds=[crowd([-8, -14, 10, -6], 16, "water", 0, 0, 7)])
S("mayor", at(67), "plaza", [A("mayor", 0, 0, 8, "dotSmile")], med(0, 0, push=0.22), crowds=[crowd([-8, -14, 10, -6], 16, "water", 0, 0, 8)])
S("notadrop", at(75), "plaza", [A("mayor", 0, 0, 8, "smug")], close(0, 0, push=0.22), crowds=[crowd([-8, -14, 10, -6], 14, "water", 0, 0, 8)])
S("garden", at(78), "plaza", [], wide(0, -4, side=7, dist=30, h=9, push=0.2), vfx=[props(*GARDEN(1, -3))], crowds=[crowd([-8, -14, 10, -6], 12, "water", 0, 0, 9)])

# ================================================================ C. the narrator (85-122)
S("me", at(85), "street", [A("narrator", 0, -6, 10, "deadpan")], med(0, -6, side=-3, push=0.22), vfx=[cloud(0, -6, "mid")], crowds=TOWN(5))
S("loves", at(92), "street", [A("narrator", 0, -6, 10, "deadpan", faces=[(96, "bigHappy")])], close(0, -6, push=0.2), vfx=[cloud(0, -6, "mid")], crowds=TOWN(5))
S("everywhere", at(99), "street", [A("narrator", 2, -40, None, "worried", clips=[("walk", -1000)], to=[2, -28], talk=False)], track([2, 4.9, -40], [5.2, 4.2, -26], [0, 0, 12]), vfx=[cloud(2, -40, "mid", follow=0, lag=7)], crowds=SIDES(3))
S("school", at(103), "plaza", [A("narrator", 0, -2, 10, "deadpan")], med(0, -2, side=-3, push=0.2), vfx=[cloud(0, -2, "mid")], crowds=[crowd([-8, -14, 10, -6], 20, "water", 0, 0, 6)])
S("bed", at(105), "kitchen", [A("narrator", -4, -6, 20, "deadpan")], cam([-4, 4.4, -6], [2, 4.6, 2.5], push=0.15), vfx=[cloud(-4, -6, "pillow", pos=[-4, 7.0, -6], size=2.4)])
S("indoors", at(107), "kitchen", [A("narrator", -4, -6, 20, "worried")], cam([-4, 4.7, -6], [0, 4.8, 1.5], push=0.18), vfx=[cloud(-4, -6, "pillow", pour=110, pos=[-4, 7.0, -6], size=2.4)])
S("notmine", at(116), "kitchen", [A("narrator", -4, -6, 20, "deadpan")], close(-4, -6, push=0.18), vfx=[cloud(-4, -6, pos=[-4, 7.0, -6], size=2.4)])

# ================================================================ D. cost + keepsake (123-185)
S("clock", at(123), "street", [A("jeb", 0, -6, 12, "nervous", look=[0, -0.04])], med(0, -6, push=0.22), vfx=[props(*BROKEN_CLOCK(2.4, -8))], crowds=TOWN(2))
S("saidme", at(133), "street", [A("narrator", 2, -4, 20, "deadpan")], close(2, -4, push=0.2), crowds=TOWN(2))
S("window", at(138), "kitchen", [A("nana", -6, -4, 60, "angryFrown"), A("jeb", -2, -4, -40, "nervous")], cam([-4, 4.4, -4], [6, 4.7, 4], push=0.18), vfx=[props(*CRACKED_WINDOW(-6, -6.4))])
S("saidmetoo", at(142), "street", [A("narrator", 2, -4, 20, "deadpan", faces=[(145, "smug")])], close(2, -4, push=0.2), crowds=TOWN(2))
S("soggy", at(148), "street", [A("narrator", 0, -6, 10, "deadpan"), A("ada", 3, -4, -20, "laugh")], wide(0, -5, side=5, dist=17, h=6, ty=4.5, push=0.2), crowds=TOWN(4, 0.2))
S("adaleads", at(153), "street", [A("ada", 0, -6, 12, "smug", clips=[("pointUp", 155)])], close(0, -6, push=0.22), crowds=TOWN(4))
S("dad", at(162), "kitchen", [A("dad", -4, -6, 12, "dotSmile")], med(-4, -6, push=0.2))
S("keepsake", at(167), "kitchen", [A("dad", -4, -6, 12, "neutralTalk", faces=[(172, "dotSmile")], clips=[("presentPlate", 168)])], close(-4, -6, push=0.18))
S("nounderstand", at(178), "street", [A("narrator", 0, -6, 10, "worried")], close(0, -6, push=0.2), vfx=[cloud(0, -6, "mid")], crowds=TOWN(5))
S("carrying", at(182), "street", [A("narrator", 2, -30, None, "worried", clips=[("walk", -1000)], to=[2, -20], talk=False)], track([2, 4.8, -30], [5, 4.2, -18], [0, 0, 10]), vfx=[cloud(2, -30, "mid", follow=0, lag=7)], crowds=SIDES(6))

# ================================================================ E. turn / drought (186-226)
S("stopped", at(186), "aerial", [], cam([0, 5, -420], [0, 95, 150], push=0.12))
S("forty", at(193), "street", [], wide(0, -20, side=9, dist=36, h=11, push=0.15), crowds=TOWN(7))
S("noclouds", at(195), "street", [], cam([0, 16, -10], [0, 3, 10], push=0.1))
S("notonme", at(197), "street", [A("narrator", 0, -6, 10, "blank")], close(0, -6, push=0.2))
S("fields", at(201), "field", [], wide(0, -16, side=9, dist=34, h=10, push=0.18))
S("river", at(205), "river", [], wide(4, -10, side=8, dist=30, h=8, push=0.2), vfx=[props(*RIVERBED(False))])
S("drysky", at(217), "river", [], cam([4, 16, -30], [4, 4, -10], push=0.15), vfx=[props(*RIVERBED(False))])
S("dryriver", at(221), "river", [], wide(4, -12, side=9, dist=30, h=9, push=0.18), vfx=[props(*RIVERBED(False))], crowds=[crowd([-6, -40, 14, -12], 20, "water", 0, 0, 8, mood="worried")])

# ================================================================ F. everyone fails (227-270)
S("confess", at(227), "plazaHot", [A("mayor", 0, 0, 8, "worried")], med(0, 0, push=0.2), crowds=[crowd([-8, -14, 10, -6], 18, "water", 0, 0, 9, mood="worried")])
S("square", at(234), "plazaHot", [A("mayor", 0, -4, 8, "worried")], wide(0, -4, side=6, dist=26, h=9, push=0.18), crowds=[crowd([-8, -16, 10, -6], 18, "water", 0, 0, 10, mood="worried")])
S("nothing", at(241), "plazaHot", [A("mayor", 0, -4, 8, "blank")], close(0, -4, push=0.2), crowds=[crowd([-8, -16, 10, -6], 14, "water", 0, 0, 10, mood="worried")])
S("adarule", at(242), "plazaHot", [A("ada", 0, -4, 12, "angryTalk", clips=[("armsUp", 244)])], med(0, -4, push=0.22), crowds=[crowd([-8, -16, 10, -6], 18, "water", 0, 0, 11, mood="worried")])
S("stillnothing", at(253), "plazaHot", [], wide(0, -6, side=6, dist=26, h=7, ty=5, push=0.15), crowds=[crowd([-8, -16, 10, -6], 14, "water", 0, 0, 11, mood="worried")])
S("bruno", at(255), "field", [A("bruno", -6, -8, None, "worried", clips=[("walk", -1000), ("reachForward", -990)], to=[2, -8], talk=False)], track([-2, 4.4, -8], [3, 4.4, 8], [8, 0, 0]), vfx=[props(*BUCKETS(-6, -8))])
S("quit", at(266), "field", [A("bruno", 2, -8, 20, "deadpan", clips=[("rest", -1000)])], med(2, -8, push=0.2), vfx=[props(*BUCKETS(3, -8))])
S("understood2", at(271), "riverDusk", [A("narrator", 0, -6, 10, "hollowShock")], close(0, -6, push=0.22), vfx=[props(*RIVERBED(False))])

# ================================================================ G. the reframe (276-328)
S("onlyone", at(276), "riverDusk", [A("narrator", 0, -6, 10, "worried")], med(0, -6, push=0.2), vfx=[cloud(0, -6, "mid"), props(*RIVERBED(False))])
S("notcrimes", at(291), "riverDusk", [A("narrator", 0, -6, 10, "blank")], med(0, -6, side=-3, push=0.2), vfx=[cloud(0, -6, "mid"), props(*RIVERBED(False))])
S("counting", at(298), "riverDusk", [A("narrator", 0, -6, 10, "hollowShock")], close(0, -6, push=0.2), vfx=[cloud(0, -6, "mid"), props(*RIVERBED(False))])
S("mayorcoat", at(304), "plazaHot", [A("mayor", 0, -4, 8, "deadpan")], med(0, -4, push=0.2), crowds=[crowd([-8, -16, 10, -6], 16, "water", 0, 0, 12, mood="worried")])
S("carried", at(316), "riverDusk", [A("narrator", 0, -6, 10, "worried", look=[0, 0.04])], med(0, -6, push=0.2), vfx=[cloud(0, -6, "barn", pos=[0, 9.5, -6], size=7), props(*RIVERBED(False))])
S("walked", at(329), "riverDusk", [A("narrator", -2, -16, None, "angryFrown", clips=[("walk", -1000)], to=[2, -6], talk=False)], cam([2, 4.6, -6], [7, 4.4, 12], push=0.2), vfx=[cloud(-2, -16, "mid", follow=0, lag=6), props(*RIVERBED(False))])

# ================================================================ H. the act (337-388)
S("outloud", at(337), "riverDusk", [A("narrator", 2, -6, 10, "angryTalk")], close(2, -6, push=0.2), vfx=[props(*RIVERBED(False))])
S("notme", at(342), "riverDusk", [A("narrator", 2, -6, 10, "angryTalk")], close(2, -6, push=0.18), vfx=[props(*RIVERBED(False))])
S("itwasjeb", at(346), "riverDusk", [A("narrator", 2, -6, 10, "angryTalk", look=[0.04, 0])], close(2, -6, push=0.2), vfx=[props(*RIVERBED(False))])
S("onesec", at(349), "riverDusk", [], wide(2, -8, side=8, dist=30, h=9, push=0.15), vfx=[props(*RIVERBED(False))])
S("drip", at(353), "riverDusk", [A("narrator", 2, -6, 10, "blank")], cam([2, 4.8, -6], [3, 2.6, 6], push=0.2), sound="hit", vfx=[props(*RIVERBED(False))])
S("drop", at(354), "riverDusk", [A("narrator", 2, -6, 10, "worried")], cam([2, 4.2, -6], [3, 2.4, 6], push=0.2), vfx=[props(*RIVERBED(False))])
S("hundred", at(357), "riverNight", [A("narrator", 2, -6, 10, "blank")], cam([2, 5, -6], [4, 3.6, 12], push=0.2), vfx=[RAIN((2, 13, -4), 1800), props(*RIVERBED(False))])
S("overjeb", at(360, night=True), "riverNight", [A("narrator", 2, -6, 10, "blank"), A("jeb", 6, -10, 20, "scream")], cam([2, 5, -6], [6, 3.6, 16], push=0.2), vfx=[RAIN((2, 13, -4), 2600), cloud(6, -10, "mid", pour=360, pos=[6, 9.5, -10], size=7), props(*RIVERBED(False))])
S("intoriver", at(377), "riverNight", [], cam([2, 6, -8], [6, 2, 10], push=0.2), vfx=[RAIN((4, 15, -2), 2600), props(*RIVERBED(False))])
S("upupup", at(383), "riverNight", [], cam([4, 5, -10], [6, 3, 14], push=0.2), vfx=[{"type": "water", "pos": [5.7, 1.1, -180], "size": [28.4, 400]}, RAIN((4, 14, -2), 2000), props(*RIVERBED(True))])

# ================================================================ I. coda (389-414)
S("nowdrinks", at(389), "riverNight", [], wide(4, -10, side=9, dist=32, h=10, push=0.18), vfx=[{"type": "water", "pos": [5.7, 1.1, -180], "size": [28.4, 400]}, RAIN((6, 14, 0), 1600), props(*RIVERBED(True))])
S("jebwaters", at(395), "streetLate", [A("jeb", 0, -6, 12, "bigHappy", clips=[("presentPlate", -990)])], med(0, -6, push=0.2), vfx=[cloud(0, -6, "pillow", rain=0.5, pos=[0, 7.3, -6], size=3.0), props(*GARDEN(0, -3))], crowds=TOWN(9))
S("dryone", at(404), "streetLate", [A("narrator", 0, -6, 10, "dotSmile")], close(0, -6, push=0.2), crowds=TOWN(9))
S("exceptjeb", at(409), "streetLate", [A("jeb", 0, -6, 12, "smug")], close(0, -6, push=0.22), crowds=TOWN(9))
S("callssoggy", at(411), "streetLate", [A("jeb", -2, -6, 25, "smug"), A("narrator", 2, -6, -25, "deadpan")], med(0, -6, side=0.5, dist=12, push=0.2), crowds=TOWN(9))

# cut more often (lesson: target mean shot 1.46 s): split long shots into two framings.
# walkers are left whole (a split would restart their travel); effect timings are re-based to keep their absolute frame.
def has_walker(s): return any(("to" in a or "path" in a) for a in s["actors"])
split = []
for i, s in enumerate(shots):
    nxt = shots[i + 1]["cue"] if i + 1 < len(shots) else len(W) - 1
    if has_walker(s): split.append(s); continue
    cuts, cur = [s["cue"]], s["cue"]
    while fr(nxt) - fr(cur) >= 80 and nxt - cur >= 8:
        cur += (nxt - cur) // 2; cuts.append(cur)
    cuts.append(nxt)
    if len(cuts) == 2: split.append(s); continue
    for j in range(len(cuts) - 1):
        piece = json.loads(json.dumps(s)); piece["cue"] = cuts[j]
        if j:
            for v in piece.get("vfx", []):
                for k in ("appear", "pour", "vanish"):
                    if isinstance(v.get(k), (int, float)): v[k] = int(v[k]) + fr(cuts[0]) - fr(cuts[j])
            for k in piece["camera"]["keys"]:
                k["pos"] = [k["pos"][0] + 1.1, k["pos"][1] + 0.25, k["pos"][2] - 0.2]
                k["target"] = [k["target"][0] - 0.35, k["target"][1], k["target"][2]]
            piece["camera"]["fov"] = piece["camera"].get("fov", 47) + 2
            piece.pop("sound", None)
        split.append(piece)
shots = split
for n, s in enumerate(shots):
    tag = s["id"].split("_", 1)[1] if "_" in s["id"] else s["id"]
    s["id"] = f"{n + 1:02d}_{tag}"

# every face must stay alive: an actor left on one expression gets a second one half-way through the shot
for i, s in enumerate(shots):
    nxt = shots[i + 1]["cue"] if i + 1 < len(shots) else len(W) - 1
    if fr(nxt) - fr(s["cue"]) < 34 or nxt - s["cue"] < 2: continue
    for a in s["actors"]:
        if len(a["faces"]) == 1 and a["faces"][0]["v"] in PAIR:
            a["faces"].append({"word": s["cue"] + (nxt - s["cue"] + 1) // 2, "v": PAIR[a["faces"][0]["v"]]})
            if nxt - s["cue"] >= 6: a["faces"].append({"word": nxt - 1, "v": a["faces"][0]["v"]})

story = {"audio": "audio/rain-knows.wav", "names": ["Jeb", "Ada", "Bruno", "Nana", "Nana's", "Dad", "Soggy"],
         "sfx": ["Drip"], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(f"{len(shots)} shots -> story.json; mean shot {W[-1]['end'] / len(shots):.2f} s")
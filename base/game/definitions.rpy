## =============================================================================
## definitions.rpy — Characters, Images, Transforms, State & Tri-Lingual Engine
## =============================================================================

# Game state flags
default horror_ui = False
default saw_handkerchief_closeup = False
default chapter_title_num = ""
default chapter_title_main = ""
default chapter_title_sub = ""

# Persistent unlock tracking for Title Screen Easter Egg & Extras Gallery
default persistent.accepted_warning = False
default persistent.seen_horror = False
default persistent.endings_unlocked = []
default persistent.cgs_unlocked = []

init -5 python:
    SCRIPT_TEXT = {
        "zh": {},
        "ja": {},
        "en": {},
    }

    def current_lang_code():
        lang = _preferences.language
        if lang == "japanese":
            return "ja"
        elif lang == "english":
            return "en"
        return "zh"

    def T(key):
        lc = current_lang_code()
        if key in SCRIPT_TEXT[lc]:
            return SCRIPT_TEXT[lc][key]
        if key in SCRIPT_TEXT["zh"]:
            return SCRIPT_TEXT["zh"][key]
        return "[" + key + "]"

    def unlock_ending(end_id):
        if persistent.endings_unlocked is None:
            persistent.endings_unlocked = []
        if end_id not in persistent.endings_unlocked:
            persistent.endings_unlocked.append(end_id)
        persistent.seen_horror = True
        renpy.save_persistent()

    def unlock_cg(cg_id):
        if persistent.cgs_unlocked is None:
            persistent.cgs_unlocked = []
        if cg_id not in persistent.cgs_unlocked:
            persistent.cgs_unlocked.append(cg_id)
        renpy.save_persistent()

# Dynamic localized speaker names
define s = Character("[T('name_shiori')]", color="#fff8f6")
define r = Character("[T('name_rin')]", color="#fffaf0")
define y = Character("[T('name_yuuma')]", color="#f4f6fa")
define t = Character("[T('name_teacher')]", color="#eef0f2")
define unknown = Character("[T('name_unknown')]", color="#ffd6dc")
define diary = Character(None, what_color="#781024", what_outlines=[(1, "#ffffffdd", 0, 1)], what_size=22, what_xalign=0.5, what_text_align=0.5)

# Backgrounds
image bg classroom_day = "images/bg/bg_classroom_day.png"
image bg annex_day = "images/bg/bg_annex_day.png"
image bg street_sunset = "images/bg/bg_street_sunset.png"
image bg bedroom_night = "images/bg/bg_bedroom_night.png"
image bg annex_horror = "images/bg/bg_annex_horror.png"
image bg hospital_day = "images/bg/bg_hospital_day.png"
image bg black = Solid("#09070a")
image bg white = Solid("#f9f6f0")
image bg crimson = Solid("#6e0818")

# Event CGs
image cg title_bg = "images/cg/cg_title_bg.png"
image cg first_blood = "images/cg/cg_first_blood.png"
image cg horror_reveal = "images/cg/cg_horror_reveal.png"
image cg ending_glass = "images/cg/cg_ending_glass.png"

# Overlays
image overlay blood = "images/overlays/overlay_blood.png"
image overlay vignette = "images/overlays/overlay_vignette.png"

# Character Sprites (720x1080 studio anime sprites scaled cleanly for 1280x720)
image shiori neutral = Transform("images/sprites/shiori/shiori_neutral.png", zoom=0.66)
image shiori smile   = Transform("images/sprites/shiori/shiori_smile.png", zoom=0.66)
image shiori awkward = Transform("images/sprites/shiori/shiori_awkward.png", zoom=0.66)
image shiori cold    = Transform("images/sprites/shiori/shiori_cold.png", zoom=0.66)
image shiori yandere = Transform("images/sprites/shiori/shiori_yandere.png", zoom=0.66)
image shiori blood   = Transform("images/sprites/shiori/shiori_blood.png", zoom=0.66)

image rin happy   = Transform("images/sprites/rin/rin_happy.png", zoom=0.66)
image rin tease   = Transform("images/sprites/rin/rin_tease.png", zoom=0.66)
image rin worried = Transform("images/sprites/rin/rin_worried.png", zoom=0.66)
image rin scared  = Transform("images/sprites/rin/rin_scared.png", zoom=0.66)

# Classic Visual Novel Transforms & Horror Effects
transform pos_center:
    xalign 0.5
    yalign 1.04

transform pos_left:
    xalign 0.22
    yalign 1.04

transform pos_right:
    xalign 0.78
    yalign 1.04

transform pos_close:
    xalign 0.5
    yalign 1.0
    zoom 1.18

transform creep_closer:
    xalign 0.5
    yalign 1.04
    zoom 1.0
    linear 2.8 zoom 1.24 yalign 0.96

transform jitter_horror:
    xoffset 0 yoffset 0
    linear 0.05 xoffset -4 yoffset 2
    linear 0.05 xoffset 4 yoffset -2
    linear 0.05 xoffset -3 yoffset -1
    linear 0.05 xoffset 3 yoffset 1
    linear 0.05 xoffset 0 yoffset 0

transform flicker_fluorescent:
    alpha 1.0
    pause 0.8
    alpha 0.65
    pause 0.06
    alpha 1.0
    pause 0.08
    alpha 0.45
    pause 0.05
    alpha 1.0
    pause 2.4
    repeat

transform title_drift:
    zoom 1.03
    xalign 0.5 yalign 0.5
    ease 9.0 xalign 0.46 yalign 0.48
    ease 9.0 xalign 0.54 yalign 0.52
    repeat

transform blood_pulse:
    alpha 0.55
    ease 1.2 alpha 0.88
    ease 1.2 alpha 0.55
    repeat

transform blood_med:
    alpha 0.55

transform blood_heavy:
    alpha 0.85

transform blood_max:
    alpha 0.94

# Custom Transitions
define flash_red = Fade(0.08, 0.04, 0.35, color="#b80a20")
define flash_white = Fade(0.08, 0.05, 0.35, color="#ffffff")
define slow_black = Fade(0.8, 0.4, 0.8, color="#09070a")
define cut_black = Fade(0.15, 0.15, 0.25, color="#09070a")

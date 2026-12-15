## =============================================================================
## script.rpy — You, Summer, and a Transparent Scalpel. (Full Choreography)
## =============================================================================

# =============================================================================
# SPLASHSCREEN: Animated 15+ Content Warning Gate & Fictional Studio Logo
# =============================================================================
label splashscreen:
    scene bg black
    play sound "audio/sfx/sfx_clock_tick.wav"
    pause 0.55
    play sound "audio/sfx/sfx_heartbeat.wav"
    pause 0.35

    call screen warning_gate

    scene bg black with dissolve
    play sound "audio/sfx/sfx_ui_click.wav"
    pause 0.35

    show text "{size=16}{color=#a8989c}PRESENTED BY{/color}{/size}\n\n{size=34}{b}{color=#f4eaec}Luxarc{/color}{/b}{/size}\n{size=15}{color=#c82844}SHUKA SOFTWARE  //  2012{/color}{/size}" at truecenter with Dissolve(0.7)
    pause 1.8
    hide text with Dissolve(0.7)
    pause 0.35
    return

# =============================================================================
# MAIN ENTRY
# =============================================================================
label start:
    $ horror_ui = False
    $ saw_handkerchief_closeup = False
    stop music fadeout 1.2
    stop ambient fadeout 1.0

    # -------------------------------------------------------------------------
    # PROLOGUE: Cold Open (Clinical Fragment) -> Blinding Summer Comedy
    # -------------------------------------------------------------------------
    scene bg black
    play sound "audio/sfx/sfx_clock_tick.wav"
    pause 0.6
    play music "audio/bgm/bgm_unease_clinical.wav" fadein 1.5

    "[T('p_001')]"
    "[T('p_002')]"
    "[T('p_003')]"
    play sound "audio/sfx/sfx_slash_wet.wav"
    scene bg crimson with flash_red
    scene bg black with dissolve
    unknown "[T('p_004')]"
    unknown "[T('p_005')]"

    window hide
    stop music fadeout 0.6
    pause 0.5

    # Chapter Title Card — Prologue
    show screen chapter_card("PROLOGUE // 2012.07.25", "[T('ch0_title')]", "[T('ch0_sub')]", False) with dissolve
    pause 2.2
    hide screen chapter_card with dissolve

    # Hard cut to blinding pastel summer classroom!
    play sound "audio/sfx/sfx_chime.wav"
    scene bg classroom_day with flash_white
    pause 0.8
    play music "audio/bgm/bgm_comedy_daily.wav" fadein 1.2

    "[T('p_006')]"
    "[T('p_007')]"
    "[T('p_008')]"
    t "[T('p_009')]"
    "[T('p_010')]"

    show rin tease at pos_center with dissolve
    r "[T('p_011')]"
    y "[T('p_012')]"
    show rin happy at pos_center
    r "[T('p_013')]"
    "[T('p_014')]"
    y "[T('p_015')]"
    show rin tease at pos_center
    r "[T('p_016')]"
    "[T('p_017')]"
    t "[T('p_018')]"
    show rin happy at pos_center
    r "[T('p_019')]"
    y "[T('p_020')]"
    hide rin with dissolve

    "[T('p_021')]"

    # Transition to Old Biology Annex
    stop music fadeout 1.4
    scene bg black with slow_black
    play sound "audio/sfx/sfx_door_slide.wav"
    pause 0.7
    scene bg annex_day with dissolve
    play music "audio/bgm/bgm_summer_day.wav" fadein 1.5

    "[T('p_022')]"
    "[T('p_023')]"
    "[T('p_024')]"

    show shiori neutral at pos_center with dissolve
    unknown "[T('p_025')]"
    "[T('p_026')]"
    y "[T('p_027')]"
    show shiori smile at pos_center
    s "[T('p_028')]"
    "[T('p_029')]"
    y "[T('p_030')]"
    show shiori neutral at pos_center
    s "[T('p_031')]"
    "[T('p_032')]"
    show shiori awkward at pos_center
    s "[T('p_033')]"
    y "[T('p_034')]"
    show shiori smile at pos_center
    s "[T('p_035')]"
    "[T('p_036')]"
    "[T('p_037')]"
    "[T('p_038')]"

    # =========================================================================
    # CHAPTER 1: July 26 — Formalin and Melonpan
    # =========================================================================
    window hide
    stop music fadeout 1.4
    scene bg black with slow_black
    show screen chapter_card("CHAPTER 01 // 2012.07.26", "[T('ch1_title')]", "[T('ch1_sub')]", False) with dissolve
    pause 2.2
    hide screen chapter_card with dissolve

    scene bg annex_day with dissolve
    play music "audio/bgm/bgm_summer_day.wav" fadein 1.2

    "[T('c1_001')]"
    show shiori neutral at pos_center with dissolve
    s "[T('c1_002')]"
    y "[T('c1_003')]"
    show shiori awkward at pos_center
    s "[T('c1_004')]"
    "[T('c1_005')]"
    y "[T('c1_006')]"
    show shiori awkward at pos_center
    s "[T('c1_007')]"
    "[T('c1_008')]"
    show shiori smile at pos_center
    s "[T('c1_009')]"
    y "[T('c1_010')]"

    # Rin bursts in for high-school slice-of-life comedy!
    play sound "audio/sfx/sfx_door_slide.wav"
    stop music fadeout 0.6
    play music "audio/bgm/bgm_comedy_daily.wav" fadein 0.8
    show shiori neutral at pos_left with move
    show rin happy at pos_right with dissolve
    r "[T('c1_011')]"
    y "[T('c1_012')]"
    show rin tease at pos_right
    r "[T('c1_013')]"
    "[T('c1_014')]"
    show shiori smile at pos_left
    s "[T('c1_015')]"
    show rin happy at pos_right
    r "[T('c1_016')]"
    "[T('c1_017')]"
    # Subtle micro-crack: Rin touches Yuuma's shoulder
    show rin tease at pos_right
    r "[T('c1_018')]"
    show shiori cold at pos_left
    "[T('c1_019')]"
    show shiori smile at pos_left
    s "[T('c1_020')]"
    "[T('c1_021')]"
    show rin happy at pos_right
    r "[T('c1_022')]"
    hide rin with dissolve
    play sound "audio/sfx/sfx_door_slide.wav"

    stop music fadeout 1.2
    show shiori neutral at pos_center with move
    "[T('c1_023')]"
    s "[T('c1_024')]"
    y "[T('c1_025')]"
    s "[T('c1_026')]"
    "[T('c1_027')]"

    # Glass slide cuts Yuuma's finger -> CG 02: First Blood!
    play sound "audio/sfx/sfx_glass_break.wav"
    with vpunch
    y "[T('c1_028')]"
    "[T('c1_029')]"

    stop ambient fadeout 1.5
    play music "audio/bgm/bgm_unease_clinical.wav" fadein 1.4
    $ unlock_cg("first_blood")
    scene cg first_blood with dissolve

    "[T('c1_030')]"
    s "[T('c1_031')]"
    "[T('c1_032')]"
    s "[T('c1_033')]"
    "[T('c1_034')]"
    s "[T('c1_035')]"

    # CHOICE 1: Reaction to Shiori's intense gaze over his blood
    menu:
        "[T('ch1_opt1')]":
            $ saw_handkerchief_closeup = True
            y "[T('c1_036a')]"
            s "[T('c1_037a')]"
            "[T('c1_038a')]"
        "[T('ch1_opt2')]":
            y "[T('c1_036b')]"
            s "[T('c1_037b')]"
            "[T('c1_038b')]"

    scene bg annex_day with dissolve
    show shiori smile at pos_center
    s "[T('c1_039')]"
    "[T('c1_040')]"
    "[T('c1_041')]"

    # =========================================================================
    # CHAPTER 2: July 27 — The Art of Reading the Room (Satire + Sunset + Garakei)
    # =========================================================================
    window hide
    stop music fadeout 1.2
    scene bg black with slow_black
    show screen chapter_card("CHAPTER 02 // 2012.07.27", "[T('ch2_title')]", "[T('ch2_sub')]", False) with dissolve
    pause 2.2
    hide screen chapter_card with dissolve

    scene bg classroom_day with dissolve
    play music "audio/bgm/bgm_summer_day.wav" fadein 1.2

    "[T('c2_001')]"
    "[T('c2_002')]"
    t "[T('c2_003')]"
    t "[T('c2_004')]"
    "[T('c2_005')]"
    show rin worried at pos_center with dissolve
    r "[T('c2_006')]"
    y "[T('c2_007')]"
    r "[T('c2_008')]"
    "[T('c2_009')]"
    show rin tease at pos_center
    r "[T('c2_010')]"
    y "[T('c2_011')]"
    hide rin with dissolve

    # Evening Walk Home under Blazing Vermilion Sunset
    stop music fadeout 1.4
    scene bg black with dissolve
    scene bg street_sunset with dissolve
    play music "audio/bgm/bgm_sunset_melancholy.wav" fadein 1.5

    "[T('c2_012')]"
    show shiori neutral at pos_center with dissolve
    s "[T('c2_013')]"
    y "[T('c2_014')]"
    show shiori smile at pos_center
    s "[T('c2_015')]"
    "[T('c2_016')]"
    show shiori neutral at pos_center
    s "[T('c2_017')]"
    y "[T('c2_018')]"
    "[T('c2_019')]"
    s "[T('c2_020')]"
    show shiori cold at pos_center
    s "[T('c2_021')]"
    "[T('c2_022')]"
    s "[T('c2_023')]"
    y "[T('c2_024')]"
    show shiori neutral at pos_center
    s "[T('c2_025')]"

    # CHOICE 2: Trigger for BAD END 01
    menu:
        "[T('ch2_opt1')]":
            jump bad_end_01
        "[T('ch2_opt2')]":
            y "[T('c2_026')]"
            show shiori smile at pos_center
            s "[T('c2_027')]"
            "[T('c2_028')]"

    # Late Night Garakei Email Barrage
    stop music fadeout 1.2
    stop ambient fadeout 1.0
    scene bg black with slow_black
    scene bg bedroom_night with dissolve
    play music "audio/bgm/bgm_unease_clinical.wav" fadein 1.5

    "[T('c2_029')]"
    play sound "audio/sfx/sfx_phone_vibe.wav"
    "[T('c2_030')]"
    "[T('c2_031')]"
    play sound "audio/sfx/sfx_phone_vibe.wav"
    "[T('c2_032')]"
    play sound "audio/sfx/sfx_phone_vibe.wav"
    "[T('c2_033')]"
    "[T('c2_034')]"
    play sound "audio/sfx/sfx_phone_vibe.wav"
    "[T('c2_035')]"
    "[T('c2_036')]"
    "[T('c2_037')]"

    # =========================================================================
    # CHAPTER 3: July 28 — Specimen No. 04 (The Mask Fractures)
    # =========================================================================
    window hide
    stop music fadeout 1.2
    scene bg black with slow_black
    show screen chapter_card("CHAPTER 03 // 2012.07.28", "[T('ch3_title')]", "[T('ch3_sub')]", True) with dissolve
    pause 2.2
    hide screen chapter_card with dissolve

    scene bg classroom_day with dissolve
    play music "audio/bgm/bgm_unease_clinical.wav" fadein 1.2

    "[T('c3_001')]"
    show rin worried at pos_center with dissolve
    r "[T('c3_002')]"
    y "[T('c3_003')]"
    show rin scared at pos_center
    r "[T('c3_004')]"
    "[T('c3_005')]"
    r "[T('c3_006')]"
    y "[T('c3_007')]"
    r "[T('c3_008')]"
    "[T('c3_009')]"
    r "[T('c3_010')]"
    "[T('c3_011')]"
    y "[T('c3_012')]"
    show rin worried at pos_center
    r "[T('c3_013')]"
    "[T('c3_014')]"
    hide rin with dissolve

    # Thunderstorm late afternoon -> Yuuma checks the Old Biology Annex alone
    stop music fadeout 1.0
    stop ambient fadeout 1.0
    scene bg black with slow_black
    play ambient "audio/sfx/amb_rain_night.wav" fadein 1.4
    play sound "audio/sfx/sfx_door_slide.wav"
    scene bg annex_day with dissolve
    show overlay vignette

    "[T('c3_015')]"
    "[T('c3_016')]"
    "[T('c3_017')]"
    play sound "audio/sfx/sfx_heartbeat.wav"
    "[T('c3_018')]"
    "[T('c3_019')]"
    "[T('c3_020')]"
    "[T('c3_021')]"
    "[T('c3_022')]"

    # Footsteps behind the frosted glass partition!
    play sound "audio/sfx/sfx_clock_tick.wav"
    "[T('c3_023')]"
    play sound "audio/sfx/sfx_sting_horror.wav"
    with hpunch
    "[T('c3_024')]"

    # CHOICE 3: Trigger for BAD END 02
    menu:
        "[T('ch3_opt1')]":
            jump bad_end_02
        "[T('ch3_opt2')]":
            "[T('c3_025')]"
            "[T('c3_026')]"
            "[T('c3_027')]"
            "[T('c3_028')]"

    # =========================================================================
    # CHAPTER 4: July 29 — The Ethics of the Scalpel (Ledger + Horror Climax!)
    # =========================================================================
    window hide
    stop music fadeout 1.0
    scene bg black with slow_black
    show screen chapter_card("CHAPTER 04 // 2012.07.29", "[T('ch4_title')]", "[T('ch4_sub')]", True) with dissolve
    pause 2.2
    hide screen chapter_card with dissolve

    scene bg bedroom_night with dissolve
    play music "audio/bgm/bgm_unease_clinical.wav" fadein 1.4

    "[T('c4_001')]"
    # Reading Shiori's Observation Ledger (cute kaomoji + chilling clinical dissection prose!)
    diary "[T('c4_diary_1')]"
    diary "[T('c4_diary_2')]"
    diary "[T('c4_diary_3')]"
    diary "[T('c4_diary_4')]"

    "[T('c4_002')]"
    "[T('c4_003')]"

    # Rin's frantic SOS email!
    play sound "audio/sfx/sfx_phone_vibe.wav"
    with vpunch
    "[T('c4_004')]"
    "[T('c4_005')]"
    play sound "audio/sfx/sfx_phone_vibe.wav"
    "[T('c4_006')]"
    y "[T('c4_007')]"

    # Sprinting through summer rain into the Fluorescent-Lit Horror Annex!
    stop music fadeout 0.6
    scene bg black with cut_black
    play sound "audio/sfx/sfx_door_slide.wav"
    pause 0.4

    # CORRUPT THE UI TO HORROR MODE!
    $ horror_ui = True
    $ persistent.seen_horror = True
    $ renpy.save_persistent()

    scene bg annex_horror with flash_white
    show overlay vignette
    play music "audio/bgm/bgm_horror_scalpel.wav" fadein 0.8

    "[T('c4_008')]"
    "[T('c4_009')]"
    "[T('c4_010')]"
    play sound "audio/sfx/sfx_heartbeat.wav"
    "[T('c4_011')]"
    y "[T('c4_012')]"

    # Shocking Event CG 03: Horror Reveal!
    play sound "audio/sfx/sfx_sting_horror.wav"
    $ unlock_cg("horror_reveal")
    scene cg horror_reveal with flash_red
    with vpunch

    s "[T('c4_013')]"
    "[T('c4_014')]"
    "[T('c4_015')]"
    s "[T('c4_016')]"
    y "[T('c4_017')]"
    s "[T('c4_018')]"
    "[T('c4_019')]"

    scene bg annex_horror with dissolve
    show overlay blood at blood_pulse
    show shiori blood at pos_center with dissolve

    s "[T('c4_020')]"
    "[T('c4_021')]"
    "[T('c4_022')]"
    y "[T('c4_023')]"
    show shiori yandere at pos_center
    s "[T('c4_024')]"
    s "[T('c4_025')]"
    "[T('c4_026')]"
    show shiori blood at pos_close with dissolve
    s "[T('c4_027')]"
    "[T('c4_028')]"
    s "[T('c4_029')]"

    # CHOICE 4: Trigger for BAD END 03
    menu:
        "[T('ch4_opt1')]":
            jump bad_end_03
        "[T('ch4_opt2')]":
            play sound "audio/sfx/sfx_glass_break.wav"
            with hpunch
            y "[T('c4_030')]"
            show shiori cold at pos_center with move
            "[T('c4_031')]"

    # =========================================================================
    # CHAPTER 5: July 30 — Dissecting the Name of Love (Psychological Duel)
    # =========================================================================
    window hide
    scene bg black with cut_black
    show screen chapter_card("CHAPTER 05 // 2012.07.30", "[T('ch5_title')]", "[T('ch5_sub')]", True) with dissolve
    pause 2.0
    hide screen chapter_card with dissolve

    scene bg annex_horror with dissolve
    show overlay blood at blood_med
    show shiori cold at pos_center

    s "[T('c5_001')]"
    y "[T('c5_002')]"
    show shiori yandere at pos_center
    s "[T('c5_003')]"
    s "[T('c5_004')]"
    "[T('c5_005')]"
    y "[T('c5_006')]"
    y "[T('c5_007')]"
    show shiori cold at pos_center
    s "[T('c5_008')]"
    "[T('c5_009')]"
    y "[T('c5_010')]"
    y "[T('c5_011')]"

    # Shiori lunges — visceral struggle amid shattered glass and blood!
    play sound "audio/sfx/sfx_slash_wet.wav"
    scene bg crimson with flash_red
    with vpunch
    scene bg annex_horror
    show overlay blood at blood_heavy
    show shiori blood at pos_close

    "[T('c5_012')]"
    y "[T('c5_013')]"
    s "[T('c5_014')]"
    "[T('c5_015')]"
    play sound "audio/sfx/sfx_glass_break.wav"
    with hpunch
    "[T('c5_016')]"
    "[T('c5_017')]"

    stop music fadeout 1.4
    play music "audio/bgm/bgm_epilogue_hollow.wav" fadein 1.6
    show shiori blood at pos_center with dissolve

    "[T('c5_018')]"
    s "[T('c5_019')]"
    s "[T('c5_020')]"
    "[T('c5_021')]"
    s "[T('c5_022')]"
    "[T('c5_023')]"

    # CHOICE 5: The Final Psychological Trap (Lie -> BAD END 04; Brutal Truth -> TRUE END)
    menu:
        "[T('ch5_opt1')]":
            jump bad_end_04
        "[T('ch5_opt2')]":
            y "[T('c5_024')]"
            y "[T('c5_025')]"
            y "[T('c5_026')]"
            show shiori cold at pos_center
            "[T('c5_027')]"
            s "[T('c5_028')]"
            "[T('c5_029')]"
            play sound "audio/sfx/sfx_glass_break.wav"
            "[T('c5_030')]"
            "[T('c5_031')]"

    # =========================================================================
    # CHAPTER 6 & EPILOGUE: July 31 — After the Cicadas Stop (TRUE END)
    # =========================================================================
    window hide
    $ horror_ui = False
    stop music fadeout 1.8
    stop ambient fadeout 1.8
    scene bg black with slow_black

    show screen chapter_card("FINAL CHAPTER // 2012.07.31", "[T('ch6_title')]", "[T('ch6_sub')]", False) with dissolve
    pause 2.4
    hide screen chapter_card with dissolve

    scene bg hospital_day with dissolve
    play music "audio/bgm/bgm_epilogue_hollow.wav" fadein 1.8

    "[T('c6_001')]"
    "[T('c6_002')]"
    show rin worried at pos_center with dissolve
    r "[T('c6_003')]"
    y "[T('c6_004')]"
    r "[T('c6_005')]"
    "[T('c6_006')]"
    show rin scared at pos_center
    r "[T('c6_007')]"
    "[T('c6_008')]"
    hide rin with dissolve

    # Biting social satire: School assembly cover-up
    scene bg classroom_day with dissolve
    "[T('c6_009')]"
    t "[T('c6_010')]"
    "[T('c6_011')]"
    "[T('c6_012')]"

    # Weeks later: Behind the Observation Glass -> CG 04
    scene bg black with slow_black
    $ unlock_cg("ending_glass")
    scene cg ending_glass with dissolve

    "[T('c6_013')]"
    "[T('c6_014')]"
    s "[T('c6_015')]"
    y "[T('c6_016')]"
    s "[T('c6_017')]"
    "[T('c6_018')]"
    s "[T('c6_019')]"
    "[T('c6_020')]"
    s "[T('c6_021')]"
    "[T('c6_022')]"

    window hide
    stop ambient fadeout 2.0
    scene bg black with slow_black
    $ unlock_ending("true")

    show text "{size=16}{color=#c82844}TRUE END{/color}{/size}\n\n{size=36}{b}{color=#f4eaec}[T('end_true_title')]{/color}{/b}{/size}\n\n{size=19}{color=#b8a8ac}[T('end_true_quote')]{/color}{/size}" at truecenter with Dissolve(1.2)
    pause 4.0
    hide text with Dissolve(1.0)

    show text "{size=22}{color=#f4eaec}《你与夏天，与透明的手术刀。》{/color}{/size}\n{size=16}{color=#b8a8ac}君と夏と、透明なメス。 / You, Summer, and a Transparent Scalpel.{/color}{/size}\n\n{size=17}{color=#9a888c}Scenario / Art / Sound / Direction: Original Work\nThank you for playing.{/color}{/size}" at truecenter with Dissolve(1.0)
    pause 3.8
    hide text with Dissolve(1.0)
    stop music fadeout 1.5
    return

# =============================================================================
# BAD END 01: The Transparent Absentee (Triggered in Chapter 2)
# =============================================================================
label bad_end_01:
    y "[T('b1_001')]"
    stop music fadeout 0.5
    show shiori cold at pos_center
    s "[T('b1_002')]"
    "[T('b1_003')]"
    s "[T('b1_004')]"
    hide shiori with dissolve

    scene bg black with slow_black
    $ horror_ui = True
    scene bg bedroom_night with dissolve
    play music "audio/bgm/bgm_unease_clinical.wav" fadein 1.2
    show overlay vignette

    "[T('b1_005')]"
    "[T('b1_006')]"
    play sound "audio/sfx/sfx_heartbeat.wav"
    "[T('b1_007')]"
    "[T('b1_008')]"
    "[T('b1_009')]"
    play sound "audio/sfx/sfx_door_slide.wav"
    show shiori yandere at creep_closer
    s "[T('b1_010')]"
    play sound "audio/sfx/sfx_slash_wet.wav"
    scene bg crimson with flash_red
    scene bg black with dissolve
    s "[T('b1_011')]"

    window hide
    $ unlock_ending("bad1")
    $ horror_ui = False
    show text "{size=16}{color=#e02444}BAD END 01{/color}{/size}\n\n{size=34}{b}{color=#f4eaec}[T('end_b1_title')]{/color}{/b}{/size}\n\n{size=18}{color=#b89ea4}[T('end_b1_quote')]{/color}{/size}" at truecenter with Dissolve(1.0)
    pause 3.6
    hide text with Dissolve(0.8)
    stop music fadeout 1.2
    return

# =============================================================================
# BAD END 02: Never-Rotting Seventeen (Triggered in Chapter 3)
# =============================================================================
label bad_end_02:
    $ horror_ui = True
    "[T('b2_001')]"
    play sound "audio/sfx/sfx_door_slide.wav"
    scene bg black with cut_black
    play music "audio/bgm/bgm_horror_scalpel.wav" fadein 0.5
    with vpunch
    "[T('b2_002')]"
    play sound "audio/sfx/sfx_slash_wet.wav"
    scene bg crimson with flash_red
    scene bg annex_horror with dissolve
    show overlay blood at blood_pulse
    show shiori blood at pos_close

    "[T('b2_003')]"
    s "[T('b2_004')]"
    "[T('b2_005')]"
    s "[T('b2_006')]"
    "[T('b2_007')]"
    s "[T('b2_008')]"
    play sound "audio/sfx/sfx_heartbeat.wav"
    "[T('b2_009')]"
    scene bg black with slow_black
    s "[T('b2_010')]"

    window hide
    $ unlock_ending("bad2")
    $ horror_ui = False
    show text "{size=16}{color=#e02444}BAD END 02{/color}{/size}\n\n{size=34}{b}{color=#f4eaec}[T('end_b2_title')]{/color}{/b}{/size}\n\n{size=18}{color=#b89ea4}[T('end_b2_quote')]{/color}{/size}" at truecenter with Dissolve(1.0)
    pause 3.6
    hide text with Dissolve(0.8)
    stop music fadeout 1.2
    return

# =============================================================================
# BAD END 03: Accomplices' Summer Vacation (Triggered in Chapter 4)
# =============================================================================
label bad_end_03:
    "[T('b3_001')]"
    show shiori smile at pos_center
    s "[T('b3_002')]"
    "[T('b3_003')]"
    play sound "audio/sfx/sfx_slash_wet.wav"
    scene bg crimson with flash_red
    with vpunch
    scene bg annex_horror
    show overlay blood at blood_heavy
    show shiori blood at pos_center

    "[T('b3_004')]"
    "[T('b3_005')]"
    s "[T('b3_006')]"
    "[T('b3_007')]"
    stop music fadeout 1.2
    play music "audio/bgm/bgm_summer_day.wav" fadein 1.5
    "[T('b3_008')]"
    "[T('b3_009')]"
    s "[T('b3_010')]"
    "[T('b3_011')]"

    window hide
    $ unlock_ending("bad3")
    $ horror_ui = False
    scene bg black with slow_black
    show text "{size=16}{color=#e02444}BAD END 03{/color}{/size}\n\n{size=34}{b}{color=#f4eaec}[T('end_b3_title')]{/color}{/b}{/size}\n\n{size=18}{color=#b89ea4}[T('end_b3_quote')]{/color}{/size}" at truecenter with Dissolve(1.0)
    pause 3.6
    hide text with Dissolve(0.8)
    stop music fadeout 1.2
    return

# =============================================================================
# BAD END 04: Twin Specimens (Triggered in Chapter 5)
# =============================================================================
label bad_end_04:
    y "[T('b4_001')]"
    stop music fadeout 0.4
    show shiori cold at pos_center
    "[T('b4_002')]"
    s "[T('b4_003')]"
    s "[T('b4_004')]"
    show shiori yandere at pos_close with dissolve
    s "[T('b4_005')]"
    play sound "audio/sfx/sfx_slash_wet.wav"
    scene bg crimson with flash_red
    with vpunch
    play sound "audio/sfx/sfx_heartbeat.wav"
    scene bg annex_horror
    show overlay blood at blood_max
    show shiori blood at pos_close

    "[T('b4_006')]"
    "[T('b4_007')]"
    s "[T('b4_008')]"
    "[T('b4_009')]"
    s "[T('b4_010')]"
    scene bg black with slow_black
    "[T('b4_011')]"

    window hide
    $ unlock_ending("bad4")
    $ horror_ui = False
    show text "{size=16}{color=#e02444}BAD END 04{/color}{/size}\n\n{size=34}{b}{color=#f4eaec}[T('end_b4_title')]{/color}{/b}{/size}\n\n{size=18}{color=#b89ea4}[T('end_b4_quote')]{/color}{/size}" at truecenter with Dissolve(1.0)
    pause 3.6
    hide text with Dissolve(0.8)
    stop music fadeout 1.2
    return

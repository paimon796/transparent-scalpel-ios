## =============================================================================
## options.rpy — You, Summer, and a Transparent Scalpel.
## =============================================================================

define config.name = _("你与夏天，与透明的手术刀。")
define gui.show_name = False
define config.version = "1.0.0"

define gui.about = _p("""
    《你与夏天，与透明的手术刀。》
    君と夏と、透明なメス。 / You, Summer, and a Transparent Scalpel.

    精神病态恋爱恐怖ADV
    字体：Google Noto CJK (SIL Open Font License 1.1)
    引擎：Ren'Py 8.3.7
""")

define build.name = "TransparentScalpel"

define config.has_sound = True
define config.has_music = True
define config.has_voice = False

define config.main_menu_music = "audio/bgm/bgm_summer_day.wav"

define config.enter_transition = dissolve
define config.exit_transition = dissolve
define config.intra_transition = dissolve
define config.after_load_transition = Fade(0.3, 0.1, 0.3)
define config.end_game_transition = Fade(0.6, 0.2, 0.6)
define config.window = "auto"
define config.window_show_transition = Dissolve(.22)
define config.window_hide_transition = Dissolve(.22)

default preferences.text_cps = 34
default preferences.afm_time = 14

define config.save_directory = "TransparentScalpel-2012"
define config.window_icon = "gui/window_icon.png"
define config.check_conflicting_properties = True
define config.history_length = 250

# Register a dedicated looping ambient channel for cicadas & rain alongside BGM!
init python:
    renpy.music.register_channel("ambient", mixer="sfx", loop=True, stop_on_mute=True, tight=False, file_prefix="", file_suffix="", buffer_queue=True)
    # Default UI hover/click feedback sounds
    style.button.hover_sound = "audio/sfx/sfx_ui_hover.wav"
    style.button.activate_sound = "audio/sfx/sfx_ui_click.wav"

    # Mouse wheel mapping:
    # - Wheel Up (mousedown_4): open History (bound in say/choice screens; removed from rollback)
    # - Wheel Down (mousedown_5): advance dialogue (moved from rollforward to dismiss)
    if "mousedown_4" in config.keymap["rollback"]:
        config.keymap["rollback"].remove("mousedown_4")
    if "mousedown_5" in config.keymap["rollforward"]:
        config.keymap["rollforward"].remove("mousedown_5")
    if "mousedown_5" not in config.keymap["dismiss"]:
        config.keymap["dismiss"].append("mousedown_5")

init python:
    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    build.classify('tools/**', None)
    build.classify('raw_assets/**', None)
    build.documentation('*.md')
    build.documentation('*.txt')

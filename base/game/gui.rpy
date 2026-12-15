## =============================================================================
## gui.rpy — Custom Japanese Visual Novel Visual Configuration (1280x720)
## =============================================================================

init offset = -2

init python:
    gui.init(1280, 720)

# Color Palette: Warm Summer Paper + Deep Espresso Ink + Arterial Crimson
define gui.accent_color = u'#b8243c'
define gui.idle_color = u'#5e4f52'
define gui.idle_small_color = u'#6d5d60'
define gui.hover_color = u'#c82844'
define gui.selected_color = u'#9e1c34'
define gui.insensitive_color = u'#a89c9e88'
define gui.muted_color = u'#d8cecc'
define gui.hover_muted_color = u'#e6c8cc'

define gui.text_color = u'#2c2226'
define gui.interface_text_color = u'#2c2226'

# Fonts: Noto Sans SC (Static OTF — rock-solid CJK CN+JP+EN rendering in Ren'Py FreeType!)
define gui.text_font = "fonts/NotoSansSC-Regular.otf"
define gui.name_text_font = "fonts/NotoSansSC-Bold.otf"
define gui.interface_text_font = "fonts/NotoSansSC-Regular.otf"
define gui.bold_font = "fonts/NotoSansSC-Bold.otf"

define gui.text_size = 24
define gui.name_text_size = 23
define gui.interface_text_size = 20
define gui.label_text_size = 22
define gui.notify_text_size = 17
define gui.title_text_size = 42

define gui.main_menu_background = "images/cg/cg_title_bg.png"
define gui.game_menu_background = "images/bg/bg_annex_day.png"

define gui.textbox_height = 196
define gui.textbox_yalign = 0.98

define gui.name_xpos = 90
define gui.name_ypos = 0
define gui.name_xalign = 0.0
define gui.namebox_width = 280
define gui.namebox_height = 46
define gui.namebox_borders = Borders(12, 6, 12, 6)
define gui.namebox_tile = False

define gui.dialogue_xpos = 46
define gui.dialogue_ypos = 30
define gui.dialogue_width = 1068
define gui.dialogue_text_xalign = 0.0

define gui.choice_button_width = 780
define gui.choice_button_height = 56
define gui.choice_spacing = 16

define gui.file_slot_cols = 3
define gui.file_slot_rows = 2
define config.thumbnail_width = 256
define config.thumbnail_height = 144

define gui.history_length = 250
define gui.history_height = None
define gui.nvl_borders = Borders(0, 15, 0, 15)
define gui.language = "unicode"

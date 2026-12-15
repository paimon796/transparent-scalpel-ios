## =============================================================================
## screens.rpy — Complete Custom 2012 Japanese ADV UI (Daylight + Horror States)
## =============================================================================

init offset = -1

init python:
    style.default.font = gui.text_font
    style.default.size = gui.text_size
    style.default.color = gui.text_color
    style.default.language = "unicode"

# =============================================================================
# 1. ANIMATED OPENING CONTENT WARNING GATE (R15+ / Extreme Content Notice)
# =============================================================================
screen warning_gate():
    modal True
    add Solid("#08060a")
    add "images/overlays/overlay_vignette.png"

    # Quick Language Switcher right on the Warning Screen (CN / JP / EN)
    hbox:
        xalign 0.96
        yalign 0.05
        spacing 14
        textbutton "简体中文":
            action Language(None)
            text_size 16
            text_color ("#e03452" if _preferences.language is None else "#9c8f92")
            text_hover_color "#ffffff"
        text "/" color "#5c4d52" size 16 yalign 0.5
        textbutton "日本語":
            action Language("japanese")
            text_size 16
            text_color ("#e03452" if _preferences.language == "japanese" else "#9c8f92")
            text_hover_color "#ffffff"
        text "/" color "#5c4d52" size 16 yalign 0.5
        textbutton "English":
            action Language("english")
            text_size 16
            text_color ("#e03452" if _preferences.language == "english" else "#9c8f92")
            text_hover_color "#ffffff"

    frame:
        xalign 0.5
        yalign 0.5
        xsize 980
        background Solid("#120c12ee")
        padding (56, 44)
        vbox:
            spacing 20
            xalign 0.5
            hbox:
                xalign 0.5
                spacing 14
                text "▲" color "#d61e3c" size 24 yalign 0.5
                text _("WARNING // 内容警告・年齢制限") color "#e62c4a" size 26 bold True
                text "▲" color "#d61e3c" size 24 yalign 0.5

            add Solid("#9e1a32") xsize 840 ysize 2 xalign 0.5

            text _("{b}本游戏包含大量流血、猎奇、讽刺、冲击等过激内容。{/b}\n\n心脏虚弱者、精神不稳定者、心思细腻者、对讽刺表现感到不适者请勿游玩及观看。\n\n{color=#ff5a72}{b}此外，禁止15岁以下者游玩及观看。{/b}{/color}"):
                color "#ede4e6"
                size 23
                xalign 0.5
                text_align 0.5
                line_spacing 10

            add Solid("#3d252b") xsize 620 ysize 1 xalign 0.5

            text _("※ 本作故事、人物、机构纯属虚构，设定于2012年日本。所有角色均已成年或为虚构高中生设定。"):
                color "#948488"
                size 16
                xalign 0.5
                text_align 0.5

            null height 10

            hbox:
                xalign 0.5
                spacing 36
                textbutton _("我已满15周岁，确认并进入"):
                    action [SetField(persistent, "accepted_warning", True), Return(True)]
                    background Frame("gui/custom/choice_horror_idle.png", 16, 16)
                    hover_background Frame("gui/custom/choice_horror_hover.png", 16, 16)
                    xsize 340
                    ysize 54
                    text_xalign 0.5
                    text_yalign 0.5
                    text_size 19
                    text_color "#f5e8ea"
                    text_hover_color "#ffffff"

                textbutton _("退出游戏"):
                    action Quit(confirm=False)
                    background Solid("#221a1e")
                    hover_background Solid("#4a1c26")
                    xsize 200
                    ysize 54
                    text_xalign 0.5
                    text_yalign 0.5
                    text_size 19
                    text_color "#b8a8ac"
                    text_hover_color "#ffffff"

# =============================================================================
# 2. CHAPTER TITLE CARD SCREEN (Japanese Literary Intertitle)
# =============================================================================
screen chapter_card(num_txt, main_txt, sub_txt, dark_mode=False):
    add Solid("#09070a" if dark_mode else "#f6f1e9")
    vbox:
        xalign 0.5
        yalign 0.48
        spacing 16
        text num_txt:
            xalign 0.5
            size 18
            color ("#d92b48" if dark_mode else "#b8243c")
            kerning 4
        add Solid("#a81e36" if dark_mode else "#c8969e") xsize 240 ysize 1 xalign 0.5
        text main_txt:
            xalign 0.5
            size 38
            bold True
            color ("#f4eaec" if dark_mode else "#2a2024")
        text sub_txt:
            xalign 0.5
            size 18
            color ("#a89096" if dark_mode else "#746468")

# =============================================================================
# 3. CUSTOM ADV SAY SCREEN (Dynamic Daylight <-> Horror UI Corruption)
# =============================================================================
screen say(who, what):
    style_prefix "say"

    # Mouse wheel up opens dialogue history
    key "mousedown_4" action ShowMenu("history")

    window:
        id "window"
        xalign 0.5
        yalign 0.98
        xsize 1160
        ysize 196
        background ("gui/custom/textbox_horror.png" if horror_ui else "gui/custom/textbox.png")
        padding (46, 30, 46, 42)

        text what id "what":
            color ("#fff4f6" if horror_ui else "#1c1317")
            size 23
            line_spacing 7
            outlines ([ (2, "#000000ee", 0, 1) ] if horror_ui else [ (1, "#ffffffdd", 0, 1) ])

        if who is not None:
            window:
                id "namebox"
                xpos -20
                ypos -64
                xsize 280
                ysize 46
                background ("gui/custom/namebox_horror.png" if horror_ui else "gui/custom/namebox.png")
                padding (26, 8, 18, 6)
                text who id "who":
                    color "#ffffff"
                    size 22
                    bold True
                    yalign 0.5
                    outlines [ (2, "#24060cdd", 0, 1) ]

        # Integrated Quick Menu nested cleanly at bottom of dialogue frame!
        hbox:
            xalign 0.98
            yalign 1.0
            yoffset 34
            spacing 16
            $ q_col = "#e6d8dc" if horror_ui else "#46353a"
            $ q_out = [ (1, "#000000ee", 0, 1) ] if horror_ui else [ (1, "#ffffffdd", 0, 1) ]
            textbutton _("回放") action ShowMenu('history') style "quick_btn" text_idle_color q_col text_outlines q_out
            textbutton _("快进") action Skip() alternate Skip(fast=True, confirm=True) style "quick_btn" text_idle_color q_col text_outlines q_out
            textbutton _("自动") action Preference("auto-forward", "toggle") style "quick_btn" text_idle_color q_col text_outlines q_out
            textbutton _("存档") action ShowMenu('save') style "quick_btn" text_idle_color q_col text_outlines q_out
            textbutton _("快存") action QuickSave() style "quick_btn" text_idle_color q_col text_outlines q_out
            textbutton _("快读") action QuickLoad() style "quick_btn" text_idle_color q_col text_outlines q_out
            textbutton _("设置") action ShowMenu('preferences') style "quick_btn" text_idle_color q_col text_outlines q_out

style quick_btn_text:
    size 15
    color "#46353a"
    hover_color "#e02444"
    selected_color "#d62442"

# =============================================================================
# 4. CHOICE MENU SCREEN (Daylight & Corrupted Horror Styles)
# =============================================================================
screen choice(items):
    style_prefix "choice"
    key "mousedown_4" action ShowMenu("history")
    vbox:
        xalign 0.5
        yalign 0.44
        spacing 16
        for i in items:
            textbutton i.caption:
                action i.action
                xsize 780
                ysize 56
                background ("gui/custom/choice_horror_idle.png" if horror_ui else "gui/custom/choice_idle.png")
                hover_background ("gui/custom/choice_horror_hover.png" if horror_ui else "gui/custom/choice_hover.png")
                text_xalign 0.5
                text_yalign 0.5
                text_size 21
                text_color ("#fff2f4" if horror_ui else "#1e1519")
                text_hover_color "#ffffff"
                text_outlines ([ (2, "#000000ee", 0, 1) ] if horror_ui else [ (1, "#ffffffdd", 0, 1) ])
                text_hover_outlines [ (2, "#4a0614dd", 0, 1) ]

# =============================================================================
# 5. CUSTOM TITLE SCREEN (With Persistent Horror Easter Egg!)
# =============================================================================
screen main_menu():
    tag menu

    add "images/cg/cg_title_bg.png" at title_drift
    if persistent.seen_horror:
        add "images/overlays/overlay_blood.png" alpha 0.28

    # Left translucent vertical editorial panel (iconic bishoujo VN layout!)
    frame:
        xpos 0
        ypos 0
        xsize 468
        ysize 720
        background Solid("#faf6f0e4" if not persistent.seen_horror else "#181016e6")
        padding (44, 34, 36, 24)

        vbox:
            spacing 7
            text "SHUKA SOFT // 2012.07" size 14 color ("#c8324c" if persistent.seen_horror else "#b0263e") kerning 3
            add Solid("#c82c46") xsize 320 ysize 2

            null height 4
            text _("你与夏天，\n与透明的手术刀。"):
                size 34
                bold True
                line_spacing 6
                color ("#f6ecee" if persistent.seen_horror else "#261c20")

            text "You, Summer, and a Transparent Scalpel.":
                size 14
                color ("#b89aa0" if persistent.seen_horror else "#6c5a5e")

            if persistent.seen_horror:
                text _("—— 蝉声停歇之后，伤痕依然记得。"):
                    size 15
                    color "#e03c58"
            else:
                text _("精神病态恋爱恐怖ADV  //  R15+"):
                    size 15
                    color "#a83448"

            null height 14

            vbox:
                spacing 6
                $ tm_col = "#f0e4e8" if persistent.seen_horror else "#2c2024"
                $ tm_out = [ (2, "#000000dd", 0, 1) ] if persistent.seen_horror else [ (1, "#ffffffcc", 0, 1) ]
                textbutton _("开始新的夏天  //  START"):
                    action Start()
                    style "title_menu_btn"
                    text_idle_color tm_col text_outlines tm_out
                textbutton _("读取标本记录  //  LOAD"):
                    action ShowMenu("load")
                    style "title_menu_btn"
                    text_idle_color tm_col text_outlines tm_out
                textbutton _("画廊与结局  //  EXTRAS"):
                    action ShowMenu("extras_gallery")
                    style "title_menu_btn"
                    text_idle_color tm_col text_outlines tm_out
                textbutton _("环境设置  //  CONFIG"):
                    action ShowMenu("preferences")
                    style "title_menu_btn"
                    text_idle_color tm_col text_outlines tm_out
                textbutton _("关于本作  //  ABOUT"):
                    action ShowMenu("about")
                    style "title_menu_btn"
                    text_idle_color tm_col text_outlines tm_out
                textbutton _("结束游戏  //  QUIT"):
                    action Quit(confirm=False)
                    style "title_menu_btn"
                    text_idle_color tm_col text_outlines tm_out

            null height 12
            # Instant Language Switcher right on Title Screen!
            $ lang_idle = "#b8a8ac" if persistent.seen_horror else "#5a494d"
            hbox:
                spacing 12
                textbutton "简体中文":
                    action Language(None)
                    text_size 16
                    text_color ("#e02444" if _preferences.language is None else lang_idle)
                    text_hover_color "#e03452"
                text "|" color lang_idle size 16 yalign 0.5
                textbutton "日本語":
                    action Language("japanese")
                    text_size 16
                    text_color ("#e02444" if _preferences.language == "japanese" else lang_idle)
                    text_hover_color "#e03452"
                text "|" color lang_idle size 16 yalign 0.5
                textbutton "English":
                    action Language("english")
                    text_size 16
                    text_color ("#e02444" if _preferences.language == "english" else lang_idle)
                    text_hover_color "#e03452"

            null height 2
            text "ver 1.0 // Heisei 24 (2012)" size 13 color lang_idle

style title_menu_btn:
    xsize 340
    ysize 38
    background Solid("#00000000")
    hover_background Solid("#c8264422")
    padding (12, 4)

style title_menu_btn_text:
    size 19
    color "#7a666a"
    hover_color "#d62442"
    xalign 0.0
    yalign 0.5

# =============================================================================
# 6. SHARED GAME MENU LAYOUT (Sidebar + Content Area)
# =============================================================================
screen game_menu(title, scroll=None, yinitial=0.0):
    add "images/bg/bg_annex_day.png"
    add Solid("#f7f2eae6")

    # Left Sidebar
    frame:
        xpos 0 ypos 0 xsize 270 ysize 720
        background Solid("#22181df0")
        padding (28, 40)
        vbox:
            spacing 14
            text title size 26 bold True color "#f6ecee"
            add Solid("#c82844") xsize 190 ysize 2
            null height 14

            if main_menu:
                textbutton _("返回标题") action ShowMenu("main_menu") style "nav_btn"
            else:
                textbutton _("返回游戏") action Return() style "nav_btn"
                textbutton _("保存进度") action ShowMenu("save") style "nav_btn"
            textbutton _("读取进度") action ShowMenu("load") style "nav_btn"
            textbutton _("画廊与结局") action ShowMenu("extras_gallery") style "nav_btn"
            textbutton _("对话记录") action ShowMenu("history") style "nav_btn"
            textbutton _("环境设置") action ShowMenu("preferences") style "nav_btn"
            textbutton _("关于本作") action ShowMenu("about") style "nav_btn"
            if not main_menu:
                textbutton _("回到标题") action MainMenu() style "nav_btn"
            textbutton _("退出游戏") action Quit() style "nav_btn"

    # Right Main Panel
    frame:
        xpos 295 ypos 34 xsize 950 ysize 652
        background Solid("#fdfaf5ee")
        padding (32, 28)
        if scroll == "viewport":
            hbox:
                spacing 14
                viewport id "game_menu_vp":
                    xsize 856
                    ysize 596
                    mousewheel True
                    draggable True
                    pagekeys True
                    yinitial yinitial
                    vbox:
                        xsize 848
                        transclude
                vbar value YScrollValue("game_menu_vp"):
                    xsize 10
                    ysize 596
                    top_bar Solid("#e2d8d6")
                    bottom_bar Solid("#e2d8d6")
                    thumb Transform(Solid("#b8243c"), xsize=10, ysize=64)
                    hover_thumb Transform(Solid("#d62c48"), xsize=10, ysize=64)
                    unscrollable "hide"
        else:
            transclude

style nav_btn:
    xsize 210
    ysize 38
    background Solid("#00000000")
    hover_background Solid("#c8284438")
    padding (10, 4)

style nav_btn_text:
    size 18
    color "#cbbcc0"
    hover_color "#ffffff"
    selected_color "#ff5e78"

# =============================================================================
# 7. SAVE / LOAD SLOTS
# =============================================================================
screen save():
    tag menu
    use file_slots(_("保存进度"))

screen load():
    tag menu
    use file_slots(_("读取进度"))

screen file_slots(title):
    default page_name_value = FilePageNameInputValue(pattern=_("第 {} 页"), auto=_("自动存档"), quick=_("快速存档"))
    use game_menu(title):
        vbox:
            spacing 16
            hbox:
                spacing 14
                xalign 0.5
                textbutton "<" action FilePagePrevious() style "page_btn"
                for page in range(1, 7):
                    textbutton "[page]" action FilePage(page) style "page_btn"
                textbutton _("自动") action FilePage("auto") style "page_btn"
                textbutton _("快存") action FilePage("quick") style "page_btn"
                textbutton ">" action FilePageNext() style "page_btn"

            grid 3 2:
                xalign 0.5
                spacing 18
                for i in range(6):
                    $ slot = i + 1
                    button:
                        action FileAction(slot)
                        xsize 282
                        ysize 230
                        background Frame("gui/custom/slot_idle.png", 10, 10)
                        hover_background Frame("gui/custom/slot_hover.png", 10, 10)
                        padding (13, 12)
                        vbox:
                            spacing 6
                            add FileScreenshot(slot) xsize 256 ysize 144 xalign 0.5
                            text FileTime(slot, format=_("{#file_time}%Y-%m-%d %H:%M"), empty=_("空白标本槽")):
                                size 15 color "#4a3b40" xalign 0.5
                            text FileSaveName(slot):
                                size 13 color "#8e7b7f" xalign 0.5

style page_btn_text:
    size 17
    color "#6c5c60"
    hover_color "#c82644"
    selected_color "#c82644"

# =============================================================================
# 8. PREFERENCES (With Full Tri-Lingual Language Selector!)
# =============================================================================
screen preferences():
    tag menu
    use game_menu(_("环境设置"), scroll="viewport"):
        vbox:
            spacing 24

            # Language Selection
            vbox:
                spacing 10
                text _("语言设置 // LANGUAGE") size 20 bold True color "#a82038"
                hbox:
                    spacing 18
                    textbutton "简体中文 (Simplified Chinese)":
                        action Language(None)
                        style "pref_choice_btn"
                    textbutton "日本語 (Japanese)":
                        action Language("japanese")
                        style "pref_choice_btn"
                    textbutton "English":
                        action Language("english")
                        style "pref_choice_btn"

            add Solid("#dfd4d2") xsize 836 ysize 1

            # Display & Skip
            hbox:
                spacing 64
                vbox:
                    spacing 8
                    text _("画面模式") size 19 bold True color "#4a3b40"
                    textbutton _("窗口化") action Preference("display", "window") style "pref_choice_btn"
                    textbutton _("全屏显示") action Preference("display", "fullscreen") style "pref_choice_btn"
                vbox:
                    spacing 8
                    text _("快进选项") size 19 bold True color "#4a3b40"
                    textbutton _("未读文本也快进") action Preference("skip", "toggle") style "pref_choice_btn"
                    textbutton _("选项后继续快进") action Preference("after choices", "toggle") style "pref_choice_btn"

            add Solid("#dfd4d2") xsize 836 ysize 1

            # Sliders
            vbox:
                spacing 14
                hbox:
                    spacing 24
                    text _("文字显示速度") xsize 180 size 18 color "#4a3b40"
                    bar value Preference("text speed") xsize 360 ysize 18 left_bar "gui/custom/bar_full.png" right_bar "gui/custom/bar_empty.png" thumb "gui/custom/bar_thumb.png"
                hbox:
                    spacing 24
                    text _("自动前进时间") xsize 180 size 18 color "#4a3b40"
                    bar value Preference("auto-forward time") xsize 360 ysize 18 left_bar "gui/custom/bar_full.png" right_bar "gui/custom/bar_empty.png" thumb "gui/custom/bar_thumb.png"
                hbox:
                    spacing 24
                    text _("背景音乐音量") xsize 180 size 18 color "#4a3b40"
                    bar value Preference("music volume") xsize 360 ysize 18 left_bar "gui/custom/bar_full.png" right_bar "gui/custom/bar_empty.png" thumb "gui/custom/bar_thumb.png"
                hbox:
                    spacing 24
                    text _("音效与环境音") xsize 180 size 18 color "#4a3b40"
                    bar value Preference("sound volume") xsize 360 ysize 18 left_bar "gui/custom/bar_full.png" right_bar "gui/custom/bar_empty.png" thumb "gui/custom/bar_thumb.png"

style pref_choice_btn:
    padding (14, 6)
    background Solid("#ece4e0")
    hover_background Solid("#d8b6bc")
    selected_background Solid("#b8243c")

style pref_choice_btn_text:
    size 17
    color "#3a2e32"
    hover_color "#201618"
    selected_color "#ffffff"

# =============================================================================
# 9. EXTRAS: CG GALLERY & ENDING CHECKLIST
# =============================================================================
screen extras_gallery():
    tag menu
    use game_menu(_("画廊与结局"), scroll="viewport"):
        vbox:
            spacing 22
            text _("结局收集记录 // ENDINGS") size 20 bold True color "#a82038"
            vbox:
                spacing 8
                $ ends = [
                    ("bad1", _("BAD END 01 — 《透明的缺席者》")),
                    ("bad2", _("BAD END 02 — 《永不腐烂的十七岁》")),
                    ("bad3", _("BAD END 03 — 《共犯者的暑假》")),
                    ("bad4", _("BAD END 04 — 《双生标本》")),
                    ("true", _("TRUE END — 《白日残响》")),
                ]
                for eid, label_txt in ends:
                    $ unlocked = (persistent.endings_unlocked is not None and eid in persistent.endings_unlocked)
                    frame:
                        xsize 840
                        background Solid("#f2eae6" if unlocked else "#ebe6e488")
                        padding (18, 10)
                        hbox:
                            text ("◆ " + label_txt if unlocked else "◇  [ ??? ]"):
                                size 18
                                substitute False
                                color ("#a81e36" if (unlocked and eid == "true") else ("#32262a" if unlocked else "#9c9092"))

            add Solid("#dfd4d2") xsize 840 ysize 1

            text _("事件CG鉴赏 // EVENT CG") size 20 bold True color "#a82038"
            grid 2 2:
                spacing 20
                $ cgs = [
                    ("title", "images/cg/cg_title_bg.png", _("CG 01 — 窗边的红线")),
                    ("first_blood", "images/cg/cg_first_blood.png", _("CG 02 — 褪色之前的红")),
                    ("horror_reveal", "images/cg/cg_horror_reveal.png", _("CG 03 — 标本编号04")),
                    ("ending_glass", "images/cg/cg_ending_glass.png", _("CG 04 — 隔着玻璃的夏天")),
                ]
                for cid, cpath, cname in cgs:
                    $ got_cg = (cid == "title") or (persistent.cgs_unlocked is not None and cid in persistent.cgs_unlocked)
                    frame:
                        xsize 400 ysize 255
                        background Solid("#f0e8e4")
                        padding (12, 10)
                        vbox:
                            spacing 6
                            if got_cg:
                                imagebutton:
                                    idle Transform(cpath, xsize=376, ysize=211)
                                    action Show("cg_preview", img_path=cpath)
                                text cname size 15 color "#3a2c30" xalign 0.5
                            else:
                                frame:
                                    xsize 376 ysize 211
                                    background Solid("#241b20")
                                    text _("未解锁") color "#7c6a70" size 18 xalign 0.5 yalign 0.5
                                text "???" size 15 color "#8c7e80" xalign 0.5

screen cg_preview(img_path):
    modal True
    add Solid("#000000e6")
    add img_path xalign 0.5 yalign 0.5
    button:
        xfill True yfill True
        background None
        action Hide("cg_preview")

# =============================================================================
# 10. HISTORY, ABOUT, CONFIRM, NOTIFY
# =============================================================================
screen history():
    tag menu
    predict False
    use game_menu(_("对话记录"), scroll="viewport", yinitial=1.0):
        vbox:
            xsize 840
            spacing 16
            for h in _history_list:
                vbox:
                    xsize 840
                    spacing 4
                    if h.who:
                        text h.who size 18 bold True color "#a82038"
                    text h.what size 19 color "#2c2226" substitute False
            if not _history_list:
                text _("暂无对话记录。") color "#8e7e82" size 18

screen about():
    tag menu
    use game_menu(_("关于本作"), scroll="viewport"):
        vbox:
            xsize 840
            spacing 16
            text "[config.name!t]" size 28 bold True color "#a82038"
            text _("版本 [config.version!t]") size 16 color "#7c6d70"
            if gui.about:
                text "[gui.about!t]" size 19 color "#2c2226" line_spacing 8

screen confirm(message, yes_action, no_action):
    modal True
    zorder 200
    add Solid("#0e090cc8")
    frame:
        xalign 0.5 yalign 0.5
        xsize 540
        background Solid("#faf5f0")
        padding (36, 30)
        vbox:
            spacing 24
            text _(message) size 21 color "#2c2226" xalign 0.5 text_align 0.5
            hbox:
                xalign 0.5
                spacing 28
                textbutton _("确定") action yes_action style "pref_choice_btn"
                textbutton _("取消") action no_action style "pref_choice_btn"

screen notify(message):
    zorder 100
    frame:
        xpos 32 ypos 28
        background Solid("#22181de0")
        padding (18, 10)
        text "[message!tq]" size 17 color "#f6ecee"
    timer 3.0 action Hide('notify')

screen skip_indicator():
    zorder 100
    frame:
        xpos 32 ypos 28
        background Solid("#b8243ce0")
        padding (16, 8)
        text _("正在快进 ▸▸") size 16 color "#ffffff"

screen nvl(dialogue, items=None):
    window:
        xalign 0.5 yalign 0.5 xsize 960 ysize 560
        background Solid("#140d12e8")
        padding (48, 40)
        vbox:
            spacing 16
            for d in dialogue:
                text d.what color "#f4e6e8" size 22 line_spacing 8

# ==============================================================================
# 00_definitions.rpy：全遊戲角色、視覺資源與狀態變數統一定義
# ==============================================================================

# ------------------------------------------
# 1. 角色定義（四位主角視角與各章配角）
# ------------------------------------------
define c = Character("開發總監", color="#85c1e9", image="c")
define m = Character("退伍士兵", color="#8fa98f", image="m")
define ma = Character("退伍士兵", color="#5dade2", image="ma")
define p = Character("原住民公主", color="#7dcea0", image="p")
define n = Character("部族獵手", color="#edbb99", image="n")

# 共用配角／系統
define s = Character("首席科學家", color="#85929e", image="s")
define sa = Character("首席科學家", color="#85929e", image="sa")
define q = Character("上校", color="#c0392b", image="q")
define ai = Character("主控系統", color="#7f8c8d", image="ai")

# 第三章：原住民公主篇配角
define warrior = Character("戰士", color="#edbb99", image="n")
define clan_member = Character("另一名族人", color="#a3e4d7")
define chief = Character("酋長", color="#f5b041")
define human_rep = Character("人類代表", color="#85c1e9", image="c")

# 第四章：部落青年篇角色與配角
define youth = Character("部落青年", color="#edbb99", image="n")
define elder = Character("長者", color="#a9cce3", image="elder")
define clan_a = Character("族人 A", color="#a3e4d7")
define clan_b = Character("族人 B", color="#f5b041")
define sister = Character("妹妹", color="#f8c471")


# ------------------------------------------
# 2. 宣告式立繪／頭像／背景批次註冊
# ------------------------------------------
init python:
    _CHAR_SPRITES = {
        "c": "images/char_c.webp",
        "c stern": "images/char_c_stern.webp",
        "c tired": "images/char_c_tired.webp",
        "m": "images/char_m.webp",
        "m sad": "images/char_m_sad.webp",
        "m determined": "images/char_m_determined.webp",
        "ma": "images/char_ma.webp",
        "ma hospital": "images/char_ma_hospital.webp",
        "ma wild": "images/char_ma_hospital.webp",
        "s": "images/char_s.webp",
        "s angry": "images/char_s_angry.webp",
        "s urgent": "images/char_s_urgent.webp",
        "sa": "images/char_sa.webp",
        "sa urgent": "images/char_sa.webp",
        "p": "images/char_p.webp",
        "n": "images/char_n.webp",
        "elder": "images/char_elder.webp",
        "q": "images/char_q.webp",
        "q gym": "images/char_q_gym.webp",
        "q angry": "images/char_q_angry.webp",
        "ai": "images/char_ai.webp",
    }

    for _tag, _img_path in _CHAR_SPRITES.items():
        renpy.image(
            "side " + _tag,
            Transform(_img_path, zoom=0.18, nearest=True, xpos=10, yalign=1.0),
        )
        renpy.image(
            "char " + _tag,
            Transform(_img_path, zoom=0.48, nearest=True),
        )

    _BACKGROUNDS = {
        "earth_crisis": "images/bg_earth_crisis.webp",
        "shuttle_cabin": "images/bg_cryo_bay.webp",
        "shuttle_window": "images/bg_orbit_view.webp",
        "hangar_tarmac": "images/bg_hangar_tarmac.webp",
        "ground_base": "images/bg_base_command.webp",
        "gym": "images/bg_gym.webp",
        "forest_window": "images/bg_window_jungle.webp",
        "bulldozer_incident": "images/bg_bulldozer_incident.webp",
        "biolab_tanks": "images/bg_biolab_tanks.webp",
        "link_room": "images/bg_link_room.webp",
        "jungle_day": "images/bg_jungle_day.webp",
        "jungle_night": "images/bg_jungle_night.webp",
        "hometree_interior": "images/bg_hometree_interior.webp",
        "floating_mountains": "images/bg_floating_mountains.webp",
        "cremation_contract": "images/bg_cremation_contract.webp",
        "thanator_chase": "images/bg_thanator_chase.webp",
        "woodsprites_night": "images/bg_woodsprites_night.webp",
        "ikran_flight": "images/bg_ikran_flight.webp",
        "tribe_morning": "images/bg_tribe_morning.webp",
        "council_dusk": "images/bg_council_dusk.webp",
        "border_night": "images/bg_border_night.webp",
    }

    for _bg_tag, _bg_path in _BACKGROUNDS.items():
        renpy.image("bg " + _bg_tag, _bg_path)

image white = Solid("#ffffff")


# ------------------------------------------
# 3. 道德抉擇與劇情分支記錄變數
# ------------------------------------------
# 第一章：企業開發總監篇
default c_motive = "（尚未進行此抉擇）"
default c_motive_type = ""
default c_choice1_quote = ""
default c_motive2 = "（尚未進行此抉擇）"
default c_motive2_type = ""
default c_choice2_quote = ""

# 第二章：退伍士兵篇
default m_motive1 = "（尚未進行此抉擇）"
default m_motive1_type = ""
default m_choice1_quote = ""
default m_motive2 = "（尚未進行此抉擇）"
default m_motive2_type = ""
default m_choice2_quote = ""

# 第三章：原住民公主篇
default p_motive1 = "（尚未進行此抉擇）"
default p_motive1_type = ""
default p_choice1_quote = ""
default p_motive2 = "（尚未進行此抉擇）"
default p_motive2_type = ""
default p_choice2_quote = ""

# 第四章：部落青年篇
default y_motive1 = "（尚未進行此抉擇）"
default y_motive1_type = ""
default y_choice1_quote = ""
default y_motive2 = "（尚未進行此抉擇）"
default y_motive2_type = ""
default y_choice2_quote = ""

## ==============================================================================
## 管理員／開發者：章節與檢查點快速跳轉面板 (Debug Chapter Select)
## ==============================================================================

init python:
    ## 四章跳轉結構化資料：(章節標題, 標題色, [(目標標籤, 節點名稱, 節點摘要, 是否為結算頁), ...])
    CHAPTER_SELECT_DATA = (
        ("第一章：開發總監篇", "#5dade2", (
            ("start", "▶ 1-1. 序章：休眠甦醒與軌道觀測", "穿梭艦低溫解凍、氣態巨行星初見、地球危機回憶。", False),
            ("dev_jump_chap1_dec1", "▶ 1-2. 地面基地：科學家對峙與 90 天通牒", "抵達停機坪、超導礦脈、科學家爭執與決策一。", False),
            ("dev_jump_chap1_dec2", "▶ 1-3. 第 90 天：推土機衝突與最後通牒", "推土機推進邊界、上校請戰、老兵被捕與決策二。", False),
            ("dev_jump_chap1_summary", "▶ 1-4. 總監篇結算：選擇歷史紀錄", "檢視企業開發總監兩個問題的選擇總結面板。", True),
        )),
        ("第二章：退伍士兵篇", "#f5b041", (
            ("chapter2_veteran", "▶ 2-1. 地球回憶：紙箱葬禮與二十億合約", "殘疾老兵現狀、孿生哥哥遇害與火化、財團簽約。", False),
            ("dev_jump_chap2_biolab", "▶ 2-2. 生化實驗室：水槽中的人造載體", "初抵外星基地、培養槽中沉睡載體、女科學家冷眼。", False),
            ("dev_jump_chap2_link", "▶ 2-3. 神經連結：初次奔跑狂喜", "躺入連結艙、甦醒於三公尺身軀、衝出機庫狂奔。", False),
            ("dev_jump_chap2_colonel", "▶ 2-4. 重訓室密會：上校刺探交易抉擇", "上校私人召見、雙腿誘惑、第一道德決策。", False),
            ("dev_jump_chap2_jungle", "▶ 2-5. 初入翡翠雨林：猛獸遇險與搭救", "重甲巨獸追擊跳崖、暗夜圍困、部族繼承人與聖種。", False),
            ("dev_jump_chap2_hometree", "▶ 2-6. 家園巨木：共生洗禮與懸空山試煉", "巨木審判、學習森林之道、情報煎熬與掠翼獸試煉。", False),
            ("dev_jump_chap2_betrayal_crisis", "▶ 2-7. 第 90 天：推土機浩劫與真相敗露", "推土機碾碎聖林、砸毀鏡頭、坦承身分與被捕。", False),
            ("dev_jump_chap2_final_decision", "▶ 2-8. 最後一小時：決意叛變與決策二", "上校威逼利誘、重返巨木警告、底層倫理動機。", False),
            ("dev_jump_chap2_summary", "▶ 2-9. 老兵篇結算：道德動機歷史紀錄", "檢視退伍士兵兩個問題的選擇總結面板。", True),
        )),
        ("第三章：原住民公主篇", "#7dcea0", (
            ("dev_jump_chap3_act1", "▶ 3-1. 第一幕：森林的警訊（選擇一）", "巡視森林邊緣、發現人類越界開採與第一抉擇。", False),
            ("dev_jump_chap3_act2", "▶ 3-2. 第二幕：領導者的孤獨", "部落夜晚分歧、與酋長對談勇氣與等待的實踐智慧。", False),
            ("dev_jump_chap3_act3", "▶ 3-3. 第三幕：最後的談判（選擇二）", "交界處談判、人類提出三項條件協議與第二抉擇。", False),
            ("dev_jump_chap3_act4", "▶ 3-4. 第四幕：勇氣的真正意義", "遠眺森林、與退伍士兵對談、體悟承擔代價的勇氣。", False),
            ("dev_jump_chap3_summary", "▶ 3-5. 公主篇結算：選擇歷史紀錄", "檢視原住民公主兩個問題的選擇歷史紀錄面板。", True),
        )),
        ("第四章：部落青年篇", "#edbb99", (
            ("dev_jump_chap4_act1", "▶ 4-1. 第一幕：不一樣的未來（選擇一）", "妹妹病重缺藥、人類提出醫療換基地與第一抉擇。", False),
            ("dev_jump_chap4_act2", "▶ 4-2. 第二幕：長者的質疑", "傍晚議事場所、長者與青年辯論傳統與現實困境。", False),
            ("dev_jump_chap4_act3", "▶ 4-3. 第三幕：族人的不同聲音（選擇二）", "部落聚會意見分歧、表態立場與第二道德抉擇。", False),
            ("dev_jump_chap4_act4", "▶ 4-4. 第四幕：真正的代價", "林緣夜晚面對結果、與妹妹對話展望未來的選擇。", False),
            ("dev_jump_chap4_summary", "▶ 4-5. 青年篇結算：選擇歷史紀錄", "檢視部落青年兩個問題的選擇歷史紀錄面板。", True),
            ("game_final_summary", "▶ 4-6. 終局總結：全程歷史抉擇與結語", "回溯一至四章所有決定並進入終局結語。", True),
        )),
    )

    ## 全遊戲總結畫面各章資料結構：(章節標題, 角色名稱, 主題色, 頭像路徑, ((問題標題, 對應 store 變數名), ...))
    FULL_HISTORY_META = (
        ("第一章：企業開發總監篇", "企業開發總監", "#5dade2", "images/char_c.webp", (
            ("第一問題：給予九十天外交緩衝期並確立期滿強制開採", "c_choice1_quote"),
            ("第二問題：推土機衝突後批准空襲前最後一小時撤離通牒", "c_choice2_quote"),
        )),
        ("第二章：退伍士兵篇", "退伍士兵", "#f5b041", "images/char_ma.webp", (
            ("第一問題：面對上校的雙腿修復交易，答應配合潛入部族刺探情報", "m_choice1_quote"),
            ("第二問題：巨木毀滅前夕，決意背棄雙腿契約與部族並肩死戰", "m_choice2_quote"),
        )),
        ("第三章：原住民公主篇", "原住民公主", "#7dcea0", "images/char_p.webp", (
            ("第一問題：面對人類擴大開採，你會怎麼做？", "p_choice1_quote"),
            ("第二問題：你會如何回應人類的協議？", "p_choice2_quote"),
        )),
        ("第四章：部落青年篇", "部落青年", "#edbb99", "images/char_n.webp", (
            ("第一問題：你認為應該如何看待人類提出的合作？", "y_choice1_quote"),
            ("第二問題：如果你能影響部落的決定，你會怎麼做？", "y_choice2_quote"),
        )),
    )

    def build_full_history_snapshot(store_obj):
        """組裝一至四章所有抉擇紀錄與已完成題數統計。"""
        chapters = []
        completed = 0
        total = 0
        for chap_title, char_name, char_color, char_img, q_defs in FULL_HISTORY_META:
            items = []
            for q_title, var_name in q_defs:
                total += 1
                chosen_text = getattr(store_obj, var_name, "")
                if chosen_text:
                    completed += 1
                items.append((q_title, chosen_text))
            chapters.append((chap_title, char_name, char_color, char_img, items))
        return chapters, completed, total


screen chapter_select():
    tag menu
    modal True

    ## 半透明深藍科幻背景
    add Solid("#080c12f0")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1228
        ysize 664
        background Frame(Solid("#111a24d8"), 10, 10)
        padding (22, 20)

        vbox:
            spacing 12

            ## 頂部標題與說明
            hbox:
                xfill True
                vbox:
                    text "【開發管理員】章節進度快速跳轉" size 26 color "#85c1e9" bold True
                    text "點擊任意節點即可直接跳轉至該情境，免去重新走劇情的繁瑣流程。" size 15 color "#a0b2c6"

                textbutton "× 關閉" action Return():
                    xalign 1.0
                    text_color "#e74c3c"
                    text_hover_color "#ff6b6b"
                    text_size 20

            null height 2

            ## 四欄獨立章節佈局（由 CHAPTER_SELECT_DATA 資料驅動）
            hbox:
                spacing 12
                xfill True

                for chap_title, chap_color, chap_nodes in CHAPTER_SELECT_DATA:
                    vbox:
                        xsize 287
                        spacing 8

                        frame:
                            xfill True
                            background Solid("#182430")
                            padding (10, 7)
                            text chap_title size 16 color chap_color bold True

                        viewport:
                            xsize 287
                            ysize 505
                            scrollbars "vertical"
                            vscrollbar_unscrollable gui.unscrollable
                            mousewheel True
                            draggable True

                            vbox:
                                spacing 7
                                xfill True

                                for target_label, node_title, node_desc, is_summary in chap_nodes:
                                    button:
                                        xfill True
                                        background Solid("#1a2634" if is_summary else "#141e28")
                                        hover_background Solid("#2a3b4e" if is_summary else "#243342")
                                        padding (9, 7)
                                        action (Start(target_label) if main_menu else [Hide("chapter_select"), Jump(target_label)])
                                        vbox:
                                            text node_title size 13 color ("#f9e79f" if is_summary else "#ecf0f1") bold True
                                            text node_desc size 11 color "#7f8c8d"

    key "game_menu" action Return()


## ==============================================================================
## 角色故事線結算：道德抉擇歷史紀錄面板
## ==============================================================================
screen moral_summary_card(chapter_title, char_name, char_color, char_img, records, final_action=None):
    modal True
    predict False

    ## 螢幕暗下之半透明深邃背景
    add Solid("#06090ef2")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 980
        background Frame(Solid("#101822f5"), 12, 12)
        padding (36, 30)

        vbox:
            spacing 18
            xfill True

            ## 頂部角色資訊與標題列
            hbox:
                spacing 20
                yalign 0.5
                frame:
                    background Solid("#182432")
                    padding (6, 6)
                    add Transform(char_img, zoom=0.11, nearest=True)
                vbox:
                    yalign 0.5
                    spacing 4
                    text "【[chapter_title] — 選擇歷史紀錄】" size 28 color char_color bold True
                    text "你在「[char_name]」的故事線中，面對道德困境所留下的抉擇軌跡：" size 17 color "#a0b2c6"

            frame:
                xfill True
                ysize 2
                background Solid("#283a4e")

            ## 各個道德問題的選擇回顧
            for idx, item in enumerate(records):
                $ q_title, motive_text, quote_text = item
                frame:
                    xfill True
                    background Solid("#15202d")
                    padding (20, 14)
                    vbox:
                        spacing 8
                        text "◆ 在「[q_title]」這個問題中：" size 18 color "#85c1e9" bold True
                        if quote_text:
                            text "你的選擇：[quote_text]" size 20 color "#f9e79f" bold True
                        else:
                            text "你的選擇：（尚未進行此抉擇）" size 20 color "#7f8c8d"

            ## 若有終極行動分歧（預留擴充欄位）
            if final_action is not None:
                $ act_title, act_desc = final_action
                frame:
                    xfill True
                    background Solid("#1e1a24")
                    padding (20, 14)
                    vbox:
                        spacing 6
                        text "◆ 在「[act_title]」的關鍵時刻：" size 18 color "#f5b041" bold True
                        text "你的最終決定是：[act_desc]" size 20 color "#ffffff" bold True

            null height 6

            ## 底部確認按鈕
            button:
                xalign 0.5
                background Solid("#1f3a52")
                hover_background Solid("#2e5678")
                padding (36, 12)
                action Return()
                text "確認選擇歷史紀錄，繼續劇情" size 20 color "#ecf0f1" bold True


## ==============================================================================
## 全遊戲終局總結：回溯玩家第一至第四章的所有歷史決定
## ==============================================================================
screen final_game_summary():
    modal True
    predict False

    $ _history_chapters, _done_cnt, _total_cnt = build_full_history_snapshot(store)

    ## 全螢幕深藍夜空背景
    add Solid("#05080ef5")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1120
        ysize 664
        background Frame(Solid("#0e1621f5"), 12, 12)
        padding (30, 22)

        vbox:
            spacing 14
            xfill True

            ## 頂部總結標題與完成進度
            hbox:
                xfill True
                yalign 0.5

                vbox:
                    spacing 4
                    text "【PANDORA — 全程歷史抉擇總結】" size 26 color "#64d2ff" bold True
                    text "回溯你在四個視角章節中，面對潘朵拉與地球存亡所做過的所有決定：" size 15 color "#a0b2c6"

                frame:
                    xalign 1.0
                    yalign 0.5
                    background Solid("#162332")
                    padding (16, 8)
                    text "已完成抉擇：[_done_cnt] / [_total_cnt]" size 16 color "#f9e79f" bold True

            frame:
                xfill True
                ysize 2
                background Solid("#24364a")

            ## 四章可捲動歷史回顧卡片清單
            viewport:
                xfill True
                ysize 476
                scrollbars "vertical"
                vscrollbar_unscrollable gui.unscrollable
                mousewheel True
                draggable True

                vbox:
                    spacing 14
                    xfill True

                    for chap_title, char_name, char_color, char_img, q_items in _history_chapters:
                        frame:
                            xfill True
                            background Solid("#131d2a")
                            padding (18, 14)

                            hbox:
                                spacing 18
                                xfill True

                                ## 左側角色縮圖與稱謂
                                vbox:
                                    xsize 110
                                    spacing 6
                                    yalign 0.5
                                    frame:
                                        xalign 0.5
                                        background Solid("#192636")
                                        padding (5, 5)
                                        add Transform(char_img, zoom=0.095, nearest=True)
                                    text char_name:
                                        xalign 0.5
                                        text_align 0.5
                                        size 14
                                        color char_color
                                        bold True

                                ## 右側章節標題與兩道抉擇回顧
                                vbox:
                                    spacing 8
                                    xfill True

                                    text chap_title size 19 color char_color bold True

                                    for q_title, chosen_text in q_items:
                                        frame:
                                            xfill True
                                            background Solid("#0e1621")
                                            padding (14, 9)
                                            vbox:
                                                spacing 4
                                                text "◆ [q_title]" size 15 color "#85c1e9" bold True
                                                if chosen_text:
                                                    text "你的選擇：[chosen_text]" size 16 color "#f9e79f" bold True
                                                else:
                                                    text "你的選擇：（尚未進行此抉擇）" size 16 color "#6c7a89"

            ## 底部繼續按鈕
            button:
                xalign 0.5
                background Solid("#1f3a52")
                hover_background Solid("#2e5678")
                padding (40, 11)
                action Return()
                text "確認所有歷史決定，繼續" size 19 color "#ecf0f1" bold True


## ==============================================================================
## 全劇終畫面：為遊戲劃上句號，點按一下即可回到主頁
## ==============================================================================
screen game_ending_card():
    modal True
    zorder 150

    ## 覆蓋快捷列並呈現潘朵拉軌道靜謐收尾畫面
    add "images/bg_orbit_view.webp"
    add Solid("#050a14d4")

    ## 點擊畫面任意處皆可回到主頁
    button:
        xfill True
        yfill True
        background None
        action Return()

    vbox:
        xalign 0.5
        yalign 0.48
        spacing 22

        text "P A N D O R A":
            xalign 0.5
            size 76
            color "#ffffff"
            outlines [(4, "#0088cc55", 0, 0), (2, "#00e1ff88", 0, 0), (1, "#030a14", 2, 2)]
            bold True
            kerning 10

        text "— 潘朵拉的道德困境．全劇終 —":
            xalign 0.5
            size 22
            color "#85c1e9"
            bold True

        null height 10

        frame:
            xalign 0.5
            background Solid("#0e1621d8")
            padding (36, 20)
            text "「看見自己做決定的方式，才是這場遊戲真正想帶給你的故事。」":
                xalign 0.5
                text_align 0.5
                size 22
                color "#f9e79f"
                bold True

        null height 18

        textbutton "點按任意處或此按鈕回到主頁":
            xalign 0.5
            background Solid("#1b3348e6")
            hover_background Solid("#295275")
            padding (36, 12)
            text_size 19
            text_color "#ecf0f1"
            text_hover_color "#48dbfb"
            text_bold True
            action Return()

    key "dismiss" action Return()
    key "game_menu" action Return()

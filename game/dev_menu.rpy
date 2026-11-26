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
        )),
    )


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

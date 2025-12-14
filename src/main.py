import pyxel
import random

POSITIONS_PARAM = [
            (30, 20), (50, 20), (70, 20), (90, 20), (110, 20),
            (30, 40), (50, 40), (70, 40), (90, 40), (110, 40),
            (30, 60), (50, 60), (70, 60), (90, 60), (110, 60),
            (30, 80), (50, 80), (70, 80), (90, 80), (110, 80),
        ]

class Card:
    def __init__(self, font):
        """初期化"""
        self.num_panels = len(POSITIONS_PARAM)

        self.font = font

        self.reset()

    def reset(self):
        # パネルの絵をシャッフルして配置 0: 裏, 1～3: 表の絵
        # 1〜3 のペアを作る
        pairs = [1,1,2,2,3,3]  # ここは20枚に合わせて増減可能
        # 余ったパネルはランダムで埋める
        while len(pairs) < self.num_panels:
            pairs.append(random.randint(1,3))

        # シャッフルして配置
        random.shuffle(pairs)
        self.panel_values = pairs
        self.panel_state = [0] * self.num_panels

        # 今めくられているパネルの index
        self.opened_panels = []
        # ペアが成立したパネルのインデックスを保持
        self.paired_panels = []
        # クリアしたかどうか
        self.cleared = False

    def update(self):
        # クリア後は操作不可能にする
        if self.cleared:
            return
    
        # パネルの押下
        if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
            mx = pyxel.mouse_x
            my = pyxel.mouse_y

            for i, (x, y) in enumerate(POSITIONS_PARAM):
                # パネル内をクリックした場合の判定
                if x <= mx < x + 16 and y <= my < y + 16:
                    if i not in self.opened_panels and i not in self.paired_panels:
                        self.panel_state[i] = self.panel_values[i]
                        self.opened_panels.append(i)

        # 2枚めくれたら判定
        if len(self.opened_panels) == 2:
            self.paired_panels.extend(self.opened_panels)
            self.opened_panels.clear()

        # ペアが揃ったか判定
        paired_values = [self.panel_values[i] for i in self.paired_panels]
        self.cleared = all(paired_values.count(val) >= 2 for val in [1, 2, 3])

    def draw(self):
        """描画"""
        for (x, y), state in zip(POSITIONS_PARAM, self.panel_state):
            u = state * 16
            pyxel.blt(x, y, 0, u, 0, 16, 16, 0)

        # クリアメッセージ
        if self.cleared:
            pyxel.text(50, 5, "GAME CLEAR!", 10, self.font)
            pyxel.text(10, 110, "タイトルへ", 7, self.font)
            pyxel.text(110, 110, "リセット", 7, self.font)
        

class App:
    def __init__(self):
        pyxel.init(164, 128, title="Pair Game")
        pyxel.load("../assets/my_resource.pyxres")

        # ビットマップフォントの読み込み
        self.font = pyxel.Font("umplus_j10r.bdf")

        # マウスカーソルを表示する
        pyxel.mouse(True)

        # 初期モード
        self.state = "start"

        self.card = Card(self.font)

        pyxel.run(self.update, self.draw)

    def update(self):
        mx = pyxel.mouse_x
        my = pyxel.mouse_y

        # --- スタート画面 ---
        if self.state == "start":
            # はじめる
            if (30 <= mx <= 68 and
                80 <= my <= 88 and
                pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT)):
                self.state = "game"
    
            # おわる
            elif (105 <= mx <=132 and
                80 <= my <= 88 and
                pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT)):
                pyxel.quit()
    
        # --- ゲーム画面 ---
        elif self.state == "game":
            self.card.update()

            if self.card.cleared and pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                # 左下：タイトルに戻る
                if 10 <= mx <= 60 and 110 <= my <= 120:
                    self.state = "start"
                    self.card.reset()
                # 右下：リセット
                elif 110 <= mx <= 160 and 110 <= my <= 120:
                    self.card.reset()

    def draw(self):
        pyxel.cls(0)

        if self.state == "start":
            pyxel.text(50, 40, "ペア探しゲーム", 10, self.font)
            pyxel.text(30, 80, "はじめる", 7, self.font)
            pyxel.text(105, 80, "やめる", 7, self.font)


        elif self.state == "game":
            self.card.draw()

        
App()

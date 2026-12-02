from datetime import datetime
from flask import Flask, request, render_template
import random # ランダムデータ作成のためのライブラリ

app = Flask(__name__)

# 1. プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken')
def janken():
    # じゃんけんの入力画面のテンプレートを呼び出し
    return render_template('janken_form.html')


# 3. じゃんけんデータ送信先とじゃんけん結果表示画面
@app.route('/janken/play', methods=["POST"])
@app.route('/janken/play', methods=["POST"])
@app.route('/janken/play', methods=["POST"])
def janken_play():
    name = request.form.get("name")
    if not name:
        name = "名無しさん"
    
    hand = request.form.get("hand", None)
    is_settai = request.form.get("is_settai")  # チェック時は "on"、未チェック時は None

    # 接待モードの判定と処理
    if is_settai:
        if not hand:
            hand = "rock"  # 未選択時はグー扱いにする
        
        # プレイヤーの手に合わせてCPUが絶対に負ける手を選択
        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        elif hand == "paper":
            cpu = "rock"
    else:
        # 通常モード：ランダム
        cpu = random.choice(["rock", "scissor", "paper"])

    # 勝敗判定と 勝利フラグ(is_win) の設定
    is_win = False  # 初期値としてFalseを設定

    # じゃんけん判定処理
    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    # 渡したいデータを先に定義しておいてもいいし、テンプレートを先に作っておいても良い
    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           is_win=is_win)

# --- 占いアプリのルーティング ---
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')
@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    name = request.form.get("name", "").strip()
    birthday_str = request.form.get("birthday", "").strip()

    # 5段階メッセージテーブル
    message_table = {
        5: "最高の一日になります！何事もうまくいくでしょう。",
        4: "良いことがありそうです。積極的に行動しましょう。",
        3: "平穏な一日です。いつも通りのペースを大切に。",
        2: "少し注意が必要な日です。忘れ物に気をつけましょう。",
        1: "今日は無理をせず、ゆっくり休むのが吉です。"
    }

    # 入力不備チェック（生年月日・名前の未入力や変換エラー）
    is_valid = True
    if not name or not birthday_str:
        is_valid = False
    else:
        try:
            birth_date = datetime.strptime(birthday_str, "%Y-%m-%d")
            birth_int = int(birth_date.strftime("%Y%m%d"))
        except ValueError:
            is_valid = False

    # 結果の算出
    if not is_valid:
        rank = 1
        message = "入力不備で占えませんでした"
    else:
        today_int = int(datetime.now().strftime("%Y%m%d"))
        results_table = [5, 1, 3, 2, 4]
        
        diff = abs(today_int - birth_int)
        index = (diff * len(name)) % 5
        rank = results_table[index]
        message = message_table[rank]

    return render_template('uranai_play.html',
                           name=name if name else "ゲスト",
                           rank=rank,
                           message=message)

if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)
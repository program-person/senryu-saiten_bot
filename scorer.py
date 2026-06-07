import random

# 季語辞書
KIGO = {
    "春": ["春", "桜", "花見", "霞", "梅", "蝶", "うぐいす"],
    "夏": ["夏", "海", "花火", "蝉", "梅雨", "向日葵", "蛍"],
    "秋": ["秋", "紅葉", "月", "栗", "柿", "コスモス", "虫"],
    "冬": ["冬", "雪", "氷", "クリスマス", "こたつ", "霜", "枯れ"],
}

# 寸評辞書
COMMENTS = {
    (90, 100): [
        "これが...川柳の神か...🥹",
        "天才現る。語彙力消失。🏆",
        "全人類に読ませたい。今すぐ。🌏",
    ],
    (70, 89): [
        "センスあるやん！好きやわこれ🎉",
        "なかなかやるやんけ！",
        "悪くない...悪くないぞ...👀",
    ],
    (50, 69): [
        "まあ...うん...悪くはない。",
        "ふつうです。ふつう。",
        "可もなく不可もなく。",
    ],
    (30, 49): [
        "惜しい！惜しいけど...うーん😅",
        "もうちょい頑張れた気がする。",
        "次に期待します。",
    ],
    (10, 29): [
        "これは...厳しい...😇",
        "川柳の神が泣いてるで。",
        "もう一回最初から考えよか？",
    ],
    (0, 9): [
        "川柳とは。",
        "日本語勉強してから出直してきて😇",
        "これ川柳？？？？？？",
    ],
}

def check_kigo(ku1, ku2, ku3):
    """季語が含まれているか判定"""
    full_text = ku1 + ku2 + ku3
    for season, words in KIGO.items():
        for word in words:
            if word in full_text:
                return True, season
    return False, None

def get_comment(point):
    """点数に対応する寸評をランダムで返す"""
    for (low, high), comments in COMMENTS.items():
        if low <= point <= high:
            return random.choice(comments)
    return "..."

def score(ku1, ku2, ku3):
    """川柳を採点して(点数, 季節, 寸評)を返す"""
    has_kigo, season = check_kigo(ku1, ku2, ku3)
    
    if has_kigo:
        point = random.randint(60, 100)
    else:
        point = random.randint(0, 100)
    
    comment = get_comment(point)
    return point, season, comment
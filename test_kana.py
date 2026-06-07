import pykakasi

kks = pykakasi.kakasi()

def count_mora(text):
    result = kks.convert(text)
    hira = ""
    for item in result:
        hira += item['hira']
    
    skip = set("ぁぃぅぇぉゃゅょっ")
    count = 0
    for char in hira:
        if char not in skip:
            count += 1
    return count

def check_575(ku1, ku2, ku3):
    counts = [count_mora(ku1), count_mora(ku2), count_mora(ku3)]
    expected = [5, 7, 5]
    
    if counts == expected:
        return True, counts
    else:
        return False, counts

# テスト
is_valid, counts = check_575("春の川", "水ぬるむ頃", "猫眠る")
print(f"判定: {is_valid}, 音節数: {counts}")

is_valid, counts = check_575("春の川", "水ぬるむ", "猫眠る")
print(f"判定: {is_valid}, 音節数: {counts}")
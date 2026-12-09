"""遅刻の言い訳を、一文の小さな芝居として組み立てるプログラム。

このエントリーは make.fun のバウンティ
「Late Again: The One-Line Excuse-Off」に向けたもので、
140文字未満の一文で、遅刻の言い訳として一番笑えるものを競う。

言い訳の核は、目覚まし時計が壊れたのでも鳴らなかったのでも
なく、カレンダーを見てしまったことにある。時計は持ち主の
一週間を先読みし、これは通常の朝ではないと判断して、
介入（intervention）を宣言し、身を隠してしまう。

持ち主が差し出す条件は「月曜日をやめる」という約束で、
遅刻の理由としては荒唐無稽なのに、月曜の朝に遅れる人の
気持ちとしては妙に納得できる。その落差が笑いになる。

このプログラムは言い訳を一文のまま保持し、書き出し前に
三つの場面――時計の介入、カレンダーの目撃、月曜断ちの
約束――がすべて揃っているかを順に点検してから出力する。
"""

from pathlib import Path

ENTRY = (
    "Sorry I'm late: my alarm clock saw my calendar, staged an "
    "intervention, and hid until I promised to quit Mondays forever."
)

# 言い訳を成立させる三つの場面。欠けた場面がある言い訳は、
# ただの寝坊の報告になってしまうので書き出さない。
SCENES = ("saw my calendar", "staged an intervention", "hid until")


def missing_scene_count(text: str) -> int:
    """三つの場面のうち、本文に現れていないものの数を返す。

    旧来の真偽チェックとは違い、ここでは「何が足りないか」を
    数として返す。呼び出し側は 0 のときだけ完全な言い訳だと
    判断でき、将来場面を増やしても判定の形は変わらない。
    """
    return sum(1 for scene in SCENES if scene not in text)


def excuse_fits_one_breath(text: str) -> bool:
    """一息で読み切れる長さかどうかを、文字数と文の数で測る。"""
    return 0 < len(text) < 140 and text.endswith(".")


def clock_is_the_one_hiding(text: str) -> bool:
    """隠れたのが時計本人であることを、主語の位置から確かめる。

    言い訳の因果は「時計が隠れるから起きられない」であり、
    隠れたのが持ち主側だと笑いが逆転してしまう。そこで
    alarm clock という主語が文の前半に立っていることと、
    hid という動詞がその後に続くことの両方を見る。
    """
    subject_at = text.find("my alarm clock")
    hiding_at = text.find("hid until")
    return 0 <= subject_at < hiding_at


def main() -> None:
    assert missing_scene_count(ENTRY) == 0, "three scenes must all appear"
    assert clock_is_the_one_hiding(ENTRY), "the clock, not the owner, must be the one hiding"
    assert "promised to quit Mondays forever" in ENTRY, "the ransom promise is the punchline"
    assert excuse_fits_one_breath(ENTRY), "bounty gate: a single sentence under 140 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

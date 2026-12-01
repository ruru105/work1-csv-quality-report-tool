import re


def friendly_parse_error(error):
    """pandasの読み込みエラーを、日本語の分かりやすい案内に直す。

    よくある原因(列の数が合わない行、引用符の閉じ忘れ)は、
    何行目で何をすればよいかを書く。それ以外は、元のメッセージをそのまま返す。
    """
    message = str(error).strip()

    fields = re.search(r"Expected (\d+) fields in line (\d+), saw (\d+)", message)
    if fields:
        expected, line, saw = fields.groups()
        return (
            f"{line}行目に、見出し({expected}列)より多い{saw}列のデータがあります。"
            "値の中にカンマがある場合は、その値を「\"」で囲んでください"
        )

    if "EOF inside string" in message:
        return "「\"」で囲んだ値が閉じていない箇所があります。「\"」の数を確認してください"

    return message

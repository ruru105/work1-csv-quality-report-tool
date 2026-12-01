from csv_clean import main
from csv_errors import friendly_parse_error


def test_too_many_fields_message_is_japanese_and_has_line_number():
    error = Exception("Error tokenizing data. C error: Expected 2 fields in line 3, saw 3\n")
    message = friendly_parse_error(error)
    assert "3行目" in message
    assert "見出し(2列)より多い3列" in message
    assert "Expected" not in message


def test_unclosed_quote_message_is_japanese():
    error = Exception("Error tokenizing data. C error: EOF inside string starting at row 2")
    message = friendly_parse_error(error)
    assert "閉じていない" in message
    assert "EOF" not in message


def test_unknown_error_message_is_kept_as_is():
    assert friendly_parse_error(Exception(" 何か別のエラー \n")) == "何か別のエラー"


def test_cli_shows_friendly_message_for_unquoted_thousand_separator(tmp_path, capsys):
    # 「2,000」を引用符なしで書くと列が増えて見える。何行目か・どうすればよいかを案内する。
    csv_file = tmp_path / "broken.csv"
    csv_file.write_text("氏名,金額\n山田,100\n花子,2,000\n", encoding="utf-8")
    output = tmp_path / "out.csv"

    assert main([str(csv_file), "-o", str(output)]) == 1

    out = capsys.readouterr().out
    assert "3行目" in out
    assert "囲んでください" in out
    assert "Expected" not in out
    assert not output.exists()

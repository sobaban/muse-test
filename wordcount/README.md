# wordcount

テキストファイルの文字数・単語数・行数を数える、小さなコマンドラインツールです。

## 使い方

```bash
python3 wordcount.py sample.txt
cat sample.txt | python3 wordcount.py
```

## 出力例

```
lines: 3
words: 12
chars: 66
```

## テスト

```bash
python3 -m unittest test_wordcount.py
```

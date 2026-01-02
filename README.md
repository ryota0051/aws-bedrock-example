## このリポジトリについて

aws cliのlogin機能を使用して、boto3経由でBedrockを呼び出す例を示している

## 前準備

- AWSのアカウントを作成する

- aws cliをインストールする: [参考](https://docs.aws.amazon.com/ja_jp/cli/latest/userguide/getting-started-install.html)

- uvをインストールする: [参考](https://docs.astral.sh/uv/getting-started/installation/#installation-methods)

## パッケージのインストール

このリポジトリをcloneして、

```bash
uv sync --frozen
```

を実行

## aws cliを用いてログイン

下記のコマンドを実行して、ブラウザ経由でログイン実施

```bash
aws login
```

## コードの実行

下記のコマンドで実行

```bash
uv run main.py
```

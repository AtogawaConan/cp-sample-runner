# Competitive Programming Sample Runner

C++ の競技プログラミング向けに、問題URLの登録・サンプル取得・コンパイル・実行・出力比較を行うツールです。

## 主な機能

- `prob URL` で問題URLを登録
- `run` で登録URLのサンプルを取得し、`sr/pr.cpp` をコンパイル・実行
- `runm` で手動サンプルを使って実行
- `runf` でサンプルを強制再取得
- サンプルを問題ごとにキャッシュ
- WA / RE / TLE / コンパイルエラーを表示
- WAでは実際の出力と期待出力の差を表示
- キャッシュの一覧・確認・削除
- サイト別URL解析を分離した構成で、対応サイトを追加しやすい設計

## 対応範囲と注意

自動サンプル取得は `online-judge-tools (oj)` が取得できる問題ページに依存します。現在のURL識別設定は AtCoder、Codeforces、yukicoder、Library Checker です。これらのサイトでも、ログイン必須・特殊なページ構成・非対応問題形式などでは取得できない場合があります。

任意のWebサイトすべてから自動取得できるわけではありません。自動取得できない場合は、`settings/manual_samples/` に `sample-1.in` と `sample-1.out` の組を置いて `runm` を使ってください。インタラクティブ問題や特殊ジャッジ問題の判定には対応していません。

## 必要環境

- Linux / WSL2 Ubuntu
- Python 3.10 以上
- g++ (GNU++20)
- online-judge-tools (`oj`)
- pytest（テスト実行時）

## セットアップ

プロジェクトのルートで実行:

```bash
chmod +x install.sh
./install.sh
```

`~/.local/bin` が PATH にない場合は、インストーラーが案内する行を `~/.bashrc` に追加し、ターミナルを再起動してください。

`oj` が未導入なら、Python仮想環境または pipx を使って導入してください。例:

```bash
sudo apt update
sudo apt install g++ python3 python3-pip pipx
pipx ensurepath
pipx install online-judge-tools
```

## 使い方

```bash
prob https://atcoder.jp/contests/abc253/tasks/abc253_b
run
```

特定のソースを指定:

```bash
run sr/pr.cpp
```

手動サンプル:

```bash
runm
```

サンプルを取り直す:

```bash
runf
```

キャッシュ:

```bash
showcache
listcache
deletecache
```

## 手動サンプルの配置

`settings/manual_samples/` に次の形式で保存します。

```text
sample-1.in
sample-1.out
sample-2.in
sample-2.out
```

入力と出力の番号を対応させてください。

## テスト

```bash
./scripts/test_all.sh
```

## プロジェクト構成

```text
sr/                     C++ソース
settings/runner/         サンプル取得・実行・判定
settings/runner/sites/   サイトURL識別
settings/manual_samples/ 手動サンプル
settings/samples/        自動取得したサンプルキャッシュ（自動生成）
scripts/                コマンドとテストスクリプト
tests/                  pytest
my_library/              C++ライブラリ
```

## 対応サイトの追加

`settings/runner/sites/` にURL解析関数を追加し、`sites/registry.py` の `SITE_REGISTRY` に登録します。実際のサンプル取得可否は `oj` 側の対応状況にも依存します。

## License

MIT

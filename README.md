# C++ Competitive Programming Sample Runner

競技プログラミングの C++ 解答を、問題のサンプル入力で自動テストするためのツールです。

問題 URL を登録すると、サンプルの取得・C++ のコンパイル・実行・期待出力との比較をまとめて行えます。AtCoder などで解答を提出する前の確認に使えます。

**初めてプログラミング環境を作る人向けに、GitHub アカウントの説明からセットアップまで順番に案内します。**

---

## 目次

1. [このツールでできること](#このツールでできること)
2. [必要なもの](#必要なもの)
3. [GitHub アカウントを作る](#1-github-アカウントを作る)
4. [VS Code をインストールする](#2-vs-code-をインストールする)
5. [WSL2 と Ubuntu を準備する](#3-wsl2-と-ubuntu-を準備する)
6. [必要なソフトをインストールする](#4-必要なソフトをインストールする)
7. [このプロジェクトをダウンロードする](#5-このプロジェクトをダウンロードする)
8. [Sample Runner をインストールする](#6-sample-runner-をインストールする)
9. [実際に使ってみる](#7-実際に使ってみる)
10. [コマンド一覧](#コマンド一覧)
11. [手動サンプルを使う](#手動サンプルを使う)
12. [うまく動かないとき](#うまく動かないとき)
13. [アンインストール](#アンインストール)
14. [開発者向け情報](#開発者向け情報)

---

## このツールでできること

たとえば、次の2つのコマンドを実行するだけで、問題のサンプルを使ったテストを始められます。

```bash
prob https://atcoder.jp/contests/abc253/tasks/abc253_b
run
```

主な機能:

- 問題 URL の登録
- 対応する問題ページからサンプル入力・出力を自動取得
- C++ ソースコードのコンパイルと実行
- 実際の出力と期待される出力の比較
- AC / WA / RE / TLE の表示
- WA の場合、実際の出力と期待出力の表示
- 取得したサンプルのキャッシュ
- 自動取得できない場合の手動サンプル実行

## 必要なもの

この README では、**Windows + WSL2 + Ubuntu + VS Code** の環境を想定しています。

| ソフト | 用途 |
|---|---|
| GitHub アカウント | ソースコードの公開・管理。ダウンロードだけなら必須ではありません |
| Git | GitHub からプロジェクトを取得する |
| WSL2 / Ubuntu | Windows 上で Linux 環境を使う |
| Visual Studio Code | C++ コードの編集 |
| Python 3.10 以上 | Sample Runner の実行 |
| g++ (GNU++20 対応) | C++ コードのコンパイル |
| online-judge-tools (`oj`) | 問題ページからサンプルを取得する |

> **大事:** GitHub、Git、VS Code はそれぞれ別のものです。GitHub はソースコードを置く Web サービス、Git は変更履歴などを管理するソフト、VS Code はコードを書くエディターです。

---

## 1. GitHub アカウントを作る

GitHub を使ったことがない人は、まず GitHub のアカウントを作っておくと、今後自分のプログラムを保存・公開するときにも便利です。

1. [GitHub 公式サイト](https://github.com/) を開く。
2. **Sign up** を選ぶ。
3. メールアドレス、パスワード、ユーザー名などを登録する。
4. GitHub から届くメールを確認し、メールアドレスを認証する。
5. 画面の案内に従って登録を完了する。

ユーザー名は GitHub 上で自分を識別する名前です。あとから人に共有することもあるので、覚えやすいものにしておくとよいです。

**このプロジェクトをダウンロードして使うだけなら、GitHub アカウントへのログインは必要ありません。** この README では、GitHub に慣れるための最初の一歩としてアカウント作成も紹介しています。

## 2. VS Code をインストールする

1. [Visual Studio Code 公式サイト](https://code.visualstudio.com/) を開く。
2. Windows 版をダウンロードする。
3. インストーラーを起動し、画面の案内に従ってインストールする。

インストールできたら、VS Code はいったん閉じてかまいません。あとで Ubuntu 側から起動します。

## 3. WSL2 と Ubuntu を準備する

WSL2 は、Windows 上で Linux を使うための仕組みです。このプロジェクトでは Ubuntu を使います。

### 3-1. WSL2 をインストールする

1. Windows のスタートメニューで「PowerShell」を検索する。
2. PowerShell を右クリックし、「管理者として実行」を選ぶ。
3. 次のコマンドを実行する。

```powershell
wsl --install -d Ubuntu-24.04
```

4. インストールが終わったら、必要に応じて Windows を再起動する。
5. スタートメニューから Ubuntu 24.04 を起動する。

初回起動時に Ubuntu のユーザー名とパスワードを設定します。これは Windows や GitHub のアカウントとは別の、Ubuntu 内で使うものです。

**パスワード入力中は文字が画面に表示されません。** 何も入力できていないように見えても、入力して Enter を押してください。

### 3-2. VS Code と Ubuntu を連携する

1. VS Code を起動する。
2. 左側の「Extensions（拡張機能）」を開く。
3. `WSL` と検索する。
4. Microsoft が公開している **WSL** 拡張機能をインストールする。

これで Ubuntu のターミナルから `code .` を実行すると、現在の Ubuntu のフォルダーを VS Code で開けるようになります。

## 4. 必要なソフトをインストールする

ここからは **Ubuntu のターミナル** で作業します。Windows の PowerShell ではありません。

Ubuntu を起動し、次を順番に実行してください。

### 4-1. パッケージ一覧を更新する

```bash
sudo apt update
```

### 4-2. Git・g++・Python・pipx をインストールする

```bash
sudo apt install -y git g++ python3 python3-pip python3-venv pipx
```

途中で Ubuntu のパスワードを求められたら、最初に設定した Ubuntu のパスワードを入力します。

### 4-3. online-judge-tools をインストールする

`oj` は問題ページからサンプルを取得するために使います。

```bash
pipx ensurepath
```

このコマンドのあと、Ubuntu のターミナルをいったん閉じて開き直してください。その後、次を実行します。

```bash
pipx install online-judge-tools
```

Python 3.12 以降では、`online-judge-tools` が必要とする `distutils` が標準ライブラリから削除されています。互換用の `setuptools` も同じ環境に追加してください。

```bash
pipx inject online-judge-tools 'setuptools<82'
```

インストールできたか確認します。

```bash
git --version
g++ --version
python3 --version
oj --version
```

Python は **3.10 以上**、g++ は **GNU++20 に対応したもの**を使用してください。

## 5. このプロジェクトをダウンロードする

GitHub に公開されているこのプロジェクトを、Ubuntu にコピーします。この操作を **clone（クローン）** といいます。

### 5-1. 保存先フォルダーを作る

```bash
mkdir -p ~/projects
cd ~/projects
```

### 5-2. GitHub からダウンロードする

```bash
git clone https://github.com/AtogawaConan/cp-sample-runner.git
```

### 5-3. プロジェクトのフォルダーに移動する

```bash
cd ~/projects/cp-sample-runner
```

### 5-4. VS Code で開く

```bash
code .
```

VS Code が起動し、プロジェクトのファイルが表示されれば成功です。

> `code: command not found` と表示される場合は、VS Code に WSL 拡張機能がインストールされているか確認してください。また、Ubuntu のターミナルから実行していることも確認してください。

## 6. Sample Runner をインストールする

**ここまでの作業で、Python・g++・oj などの準備ができています。** 次に、このプロジェクトのコマンドを Ubuntu から使えるようにします。

プロジェクトのフォルダーにいることを確認してください。

```bash
cd ~/projects/cp-sample-runner
```

インストーラーを実行します。

```bash
bash install.sh
```

続けて、シェルの設定を反映します。

```bash
source ~/.bashrc
```

これで次のコマンドが使えるようになります。

```text
prob
run
runm
runf
showcache
listcache
deletecache
```

確認するには、次を実行してください。

```bash
prob
```

使い方が表示されれば、コマンドの導入は成功です（URL を指定していないため、エラー表示ではなく使い方が表示されます）。

> **注意:** `install.sh` は Sample Runner のコマンドを登録するスクリプトです。Python・g++・oj 自体をインストールするものではありません。先に「4. 必要なソフトをインストールする」を済ませてください。

---

## 7. 実際に使ってみる

ここからは、実際に AtCoder の問題を使ってテストしてみます。

### 7-1. VS Code で C++ ファイルを開く

プロジェクト内の `sr/pr.cpp` を開いてください。このファイルが、何も指定せずに `run` を実行したときの標準のテスト対象です。

### 7-2. テスト用コードを書く

次のコードを `sr/pr.cpp` に貼り付けて保存してください。

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int a, b;
    cin >> a >> b;

    cout << (a * b % 2 == 0 ? "Even" : "Odd") << '\n';
}
```

これは、2つの整数の積が偶数なら `Even`、奇数なら `Odd` と出力するプログラムです。

### 7-3. 問題 URL を登録する

Ubuntu のターミナルで次を実行します。

```bash
prob https://atcoder.jp/contests/abc086/tasks/abc086_a
```

`prob` は、テストしたい問題の URL を登録するコマンドです。

### 7-4. サンプルを実行する

```bash
run
```

問題ページからサンプルを取得し、`sr/pr.cpp` をコンパイルして、各サンプルで実行します。

すべてのサンプルで正しい出力になれば、次のように AC と表示されます。

```text
[1/2] AC
[2/2] AC

結果: 2/2 AC
```

※表示されるサンプル数は問題によって異なります。

---

## コマンド一覧

| コマンド | 役割 |
|---|---|
| `prob URL` | 問題 URL を登録する |
| `run` | 登録した問題のサンプルでテストする |
| `run sr/main.cpp` | 指定した C++ ファイルでテストする |
| `runm` | 手動で用意したサンプルでテストする |
| `runf` | 保存済みキャッシュを使わず、サンプルを再取得してテストする |
| `showcache` | 現在の問題のキャッシュを確認する |
| `showcache URL` | 指定した URL のキャッシュを確認する |
| `listcache` | 保存されているキャッシュを一覧表示する |
| `deletecache` | 現在の問題のキャッシュを削除する |
| `deletecache URL` | 指定した URL のキャッシュを削除する |

### 判定の意味

| 表示 | 意味 |
|---|---|
| AC | 実際の出力が期待出力と一致した |
| WA | 実際の出力が期待出力と一致しなかった |
| RE | プログラムの実行中にエラーが発生した |
| TLE | 実行時間制限を超えた |
| COMPILE ERROR | C++ のコンパイルに失敗した |

このツールの実行時間制限は、特に変更しなければ **サンプル1ケースにつき3秒**です。

出力比較では、行末の改行コードは比較対象から除きますが、それ以外の空白文字などは比較します。

---

## 手動サンプルを使う

自動でサンプルを取得できない場合や、自分で用意した入力でテストしたい場合は、手動サンプルを使えます。

### 1. 手動サンプル用フォルダーを開く

`settings/manual_samples/` にサンプルを置きます。

### 2. 入力ファイルと期待出力ファイルを作る

たとえば、次のように配置します。

```text
settings/manual_samples/
├── sample-1.in
├── sample-1.out
├── sample-2.in
└── sample-2.out
```

- `.in` はプログラムに渡す入力
- `.out` は期待される出力
- 番号が同じファイル同士が1組

ファイルの中身は、問題文のサンプル入力・出力と同じ形式にしてください。

### 3. 手動サンプルを実行する

```bash
runm
```

**別の問題をテストするときは、前の問題のサンプルが残っていないか確認してください。** 古いサンプルを使うと、正しくない判定になることがあります。

---

## うまく動かないとき

### `prob: command not found` などと表示される

インストールと設定の反映を確認してください。

```bash
cd ~/projects/cp-sample-runner
bash install.sh
source ~/.bashrc
```

### `oj: command not found` と表示される

`online-judge-tools` がインストールされていないか、PATH が反映されていない可能性があります。

```bash
pipx install online-judge-tools
pipx inject online-judge-tools 'setuptools<82'
```

Python 3.12 以降では `setuptools` の互換機能が必要です。実行後、Ubuntu のターミナルを開き直して `oj --version` を確認してください。

### `g++: command not found` と表示される

```bash
sudo apt update
sudo apt install -y g++
```

### サンプルを取得できない

- 問題 URL が正しいか確認してください。
- `oj` がインストールされているか確認してください。
- ログインが必要な問題や、特殊なページ構成の問題では自動取得できない場合があります。
- 自動取得できない場合は、手動サンプルを使ってください。

### WA と表示される

実際の出力と期待出力が表示されるので、どこが違うか確認してください。末尾の改行以外の空白も比較対象です。

### RE と表示される

実行時エラーです。配列の範囲外アクセス、未初期化の値、その他の実行時エラーがないか確認してください。

### プロジェクトのフォルダーを移動した

インストーラーは、インストール時点のプロジェクトの場所をコマンドに登録します。フォルダーを移動した場合は、新しい場所で再インストールしてください。

```bash
cd 新しいプロジェクトの場所
bash install.sh
source ~/.bashrc
```

---

## アンインストール

Sample Runner のコマンド登録だけを削除したい場合は、プロジェクトのフォルダーで次を実行します。

```bash
bash uninstall.sh
```

この操作で削除されるのは、Sample Runner が登録したコマンドと `~/.bashrc` の設定です。

**プロジェクトのフォルダー、手動サンプル、保存済みキャッシュ、Python・g++・oj は削除されません。**

---

## 開発者向け情報

### プロジェクト構成

```text
cp-sample-runner/
├── cli.py
├── install.sh
├── uninstall.sh
├── requirements.txt
├── sr/                      C++ ソースコード
├── my_library/              C++ ライブラリ
├── settings/
│   ├── runner/              サンプル取得・実行・判定
│   ├── manual_samples/      手動サンプル
│   └── samples/             自動取得したサンプルキャッシュ（自動生成）
├── scripts/                 コマンド用スクリプト・テストスクリプト
└── tests/                   pytest による自動テスト
```

### 自動テストの実行

開発時のテストには pytest が必要です。プロジェクトのルートで実行してください。

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install pytest
bash scripts/test_all.sh
```

Ubuntu 24.04 などでは、システム Python への直接インストールが制限されます。上記のように仮想環境を作ってから pytest をインストールしてください。終了後は `deactivate` で仮想環境を抜けられます。

GitHub Actions でも Ubuntu 24.04 のクリーン環境で、自動テスト・インストーラー・AtCoder のサンプル実行を確認します。

### 対応サイトについて

現在の URL 識別設定は次のサイトです。

- AtCoder
- Codeforces
- yukicoder
- Library Checker

ただし、これらのサイトのすべての問題でサンプルを取得できることを保証するものではありません。実際の取得可否は `online-judge-tools` の対応状況や各問題ページの形式にも依存します。

自動取得に対応していない URL でも、手動サンプルを使ったテストは可能です。

### 制限事項

- C++ の GNU++20 を対象としています。
- インタラクティブ問題や特殊ジャッジ問題の判定には対応していません。
- サンプルテストは、提出先での正解を保証するものではありません。サンプル以外のケースも自分で確認してください。

### 依存関係

- Python 3.10 以上
- g++（GNU++20 対応）
- online-judge-tools 11.5.1 以上
- pytest 8.0 以上（自動テストを実行する場合）

## License

MIT

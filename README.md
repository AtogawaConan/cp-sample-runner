# CP Sample Runner

競技プログラミング向けのサンプルテスト実行ツールです。AtCoder の公式サンプルや、自分で作成したテストケースを使って、解答プログラムをコンパイル・実行できます。

**ツール本体と解答用フォルダーは別々に管理できます。** どの作業フォルダーからでも `cp-runner` コマンドを実行でき、設定ファイルでソースコードやライブラリ、テストケースの場所を指定できます。

## 目次

- [できること](#できること)
- [対応環境](#対応環境)
- [必要なもの](#必要なもの)
- [インストール](#インストール)
- [最初の動作確認](#最初の動作確認)
- [普段の使い方](#普段の使い方)
- [フォルダー構成と設定](#フォルダー構成と設定)
- [対応言語と実行環境](#対応言語と実行環境)
- [トラブルシューティング](#トラブルシューティング)
- [アンインストール](#アンインストール)
- [ライセンス](#ライセンス)

## できること

- AtCoder の問題URLを登録して公式サンプルを取得・実行
- 自分で用意した入力・期待出力のペアを実行
- C++ などのコンパイル型言語は、テストのたびに自動でコンパイル
- ソースコード、テストケース、自作ライブラリを好きなフォルダー構成で管理
- ツール本体はユーザー領域にインストールし、各問題の作業フォルダーには設定ファイルだけ置く

> 注意：サンプルテストがすべて AC でも、提出したプログラムがすべてのテストケースで正解することを保証するものではありません。

## 対応環境

| 環境 | 対応状況 | 備考 |
|---|---|---|
| Linux | 対応 | Bash が使えること |
| Windows 10 / 11 | WSL2 経由を推奨 | Ubuntu などの Linux 環境内にインストール |
| macOS | 利用可能な想定 | Bash、Python、利用言語の処理系が必要。環境ごとの動作確認は各自で行ってください |
| Windows のみ（WSL なし） | 未対応 | 現在のインストーラーは Bash / Unix 系環境向けです |

Windows では **WSL2 + Ubuntu** を使ってください。Windows 側の PowerShell ではなく、Ubuntu のターミナルで以下のコマンドを実行します。

## 必要なもの

### 全ユーザー共通

- Git
- Python 3.11 以上
- Bash
- インターネット接続（インストール時・公式サンプル取得時）

Python 3.11 以上が必要なのは、設定ファイルの TOML 読み込みに標準ライブラリの `tomllib` を使っているためです。

### 使いたい言語の処理系

使う言語のものだけをインストールしてください。CP Sample Runner 自体にコンパイラや各言語の実行環境は含まれていません。

| 言語 | 必要なもの |
|---|---|
| C | GCC（gcc） |
| C++ | G++（g++） |
| Python | Python 3 |
| JavaScript | Node.js |
| Java | JDK（javac / java） |
| Rust | Rust（rustc） |
| Go | Go |
| C# | .NET 9 SDK |
| Kotlin | Kotlin compiler（kotlinc）と JDK |
| Ruby | Ruby |
| Swift | Swift compiler（swiftc） |

### AtCoder の公式サンプルを取得する場合

公式サンプルの取得には [online-judge-tools](https://github.com/online-judge-tools/online-judge-tools) が必要です。手動テストケースだけを使う場合は必須ではありません。

Python の pipx が使える環境では、次のようにインストールできます。

```bash
python3 -m pip install --user pipx
python3 -m pipx ensurepath
pipx install online-judge-tools
```

インストール後、ターミナルを開き直してください。ディストリビューションや macOS の設定によって pipx の導入方法が異なる場合は、[pipx の公式手順](https://pipx.pypa.io/stable/installation/)を参照してください。

## インストール

### 1. Git / Python を確認

ターミナルで次を実行します。

```bash
git --version
python3 --version
```

Python が 3.11 未満の場合は、3.11 以上をインストールしてください。

### 2. リポジトリを取得

```bash
git clone https://github.com/AtogawaConan/cp-sample-runner.git
cd cp-sample-runner
```

### 3. インストール

```bash
bash install.sh
```

成功すると、次の場所にインストールされます。

| 場所 | 役割 |
|---|---|
| `~/.local/share/cp-sample-runner/` | ツール本体 |
| `~/.local/bin/cp-runner` | `cp-runner` コマンド |

`~/.local/bin` が PATH に含まれていない場合は、インストーラーの案内に従って設定します。Bash の場合は次を実行してください。

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

macOS で Zsh を使っている場合は、`~/.zshrc` に同じ PATH 設定を追加してください。

### 4. コマンドを確認

```bash
cp-runner
```

ヘルプが表示されればインストール完了です。

## 最初の動作確認

まず、練習用のフォルダーを作成して移動します。

```bash
mkdir -p ~/competitive-programming/practice
cd ~/competitive-programming/practice
```

C++ を使う場合：

```bash
cp-runner init cpp
```

`cpsamplerunner.toml` が作成されます。初期設定では `main.cpp` を使います。別のファイル名を使う場合は、後述の設定を変更してください。

ソースファイル `main.cpp` を作り、次のコードを保存します。

```cpp
#include <iostream>
using namespace std;

int main() {
    int a, b;
    cin >> a >> b;
    cout << a + b << '\\n';
}
```

公式サンプルを使う場合は、AtCoder の問題URLを登録します。

```bash
cp-runner prob https://atcoder.jp/contests/abc086/tasks/abc086_a
cp-runner run
```

※ 上記は使い方の例です。実際に解く問題のURLに置き換えてください。

## 普段の使い方

コマンドは **`cpsamplerunner.toml` がある作業フォルダー内で** 実行します。

| コマンド | 内容 |
|---|---|
| `cp-runner init cpp` | C++ 用の設定ファイルを作成 |
| `cp-runner init c` | C 用の設定ファイルを作成 |
| `cp-runner init python` | Python 用の設定ファイルを作成 |
| `cp-runner init <言語>` | 指定言語の設定ファイルを作成 |
| `cp-runner prob <問題URL>` | 問題URLを `problem_url.txt` に登録 |
| `cp-runner run` | 公式サンプルを実行（必要なら取得） |
| `cp-runner runm` | 手動テストケースを実行 |
| `cp-runner runf` | 公式サンプルを強制的に再取得して実行 |

`run` / `runm` / `runf` は、設定ファイルで指定したソースコードを実行します。

## フォルダー構成と設定

フォルダー構成は自由です。例えば、次のように管理できます。

```text
competitive-programming/
├── my_library/
│   └── ...
├── practice/
│   ├── cpsamplerunner.toml
│   ├── problem_url.txt
│   ├── practice.cpp
│   └── testcase/
│       ├── samples/
│       └── manual/
│           ├── sample-1.in
│           └── sample-1.out
└── cp-sample-runner/    # ツールの開発・更新用リポジトリ。作業フォルダーの中に置く必要はありません
```

この例で `practice/cpsamplerunner.toml` を次のように設定すると、`practice.cpp` と隣の `my_library/` を使えます。

```toml
[runner]
language = "cpp"
source = "practice.cpp"
manual_dir = "testcase/manual"
sample_dir = "testcase/samples"
library_dirs = ["../my_library"]
```

### 設定項目

| 項目 | 意味 |
|---|---|
| `language` | 使用言語。対応言語名、または `auto` |
| `source` | ソースファイルへの作業フォルダーからの相対パス |
| `manual_dir` | 手動テストケースのフォルダー |
| `sample_dir` | 公式サンプルを保存するフォルダー |
| `library_dirs` | C / C++ のインクルード検索先。複数指定可能 |

パスは、特に記載がない限り `cpsamplerunner.toml` がある作業フォルダーを基準に指定します。

### 手動テストケースの作り方

`manual_dir` に、同じ名前の `.in` と `.out` を用意します。

```text
testcase/manual/
├── case1.in
├── case1.out
├── case2.in
└── case2.out
```

- `.in`：プログラムに入力する内容
- `.out`：期待する出力

ペアになったファイルを `runm` で実行します。

## 対応言語と実行環境

`language` に指定できる値：

`c`, `cpp`, `python`, `javascript`, `java`, `rust`, `go`, `csharp`, `kotlin`, `ruby`, `swift`, `auto`

`auto` はソースファイルの拡張子から言語を判定します。例えば `.cpp` は C++、`.py` は Python として扱います。

C は C17、C++ は GNU++20 でコンパイルします。C / C++ では AddressSanitizer と UBSan を有効にします。C# は .NET 9 を対象にします。

## トラブルシューティング

### `cp-runner: command not found`

`~/.local/bin` が PATH に含まれていない可能性があります。

Bash：

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

Zsh：

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

### Python のバージョンが古い

```bash
python3 --version
```

3.11 以上であることを確認してください。複数の Python が入っている場合は、`python3` がどの実行ファイルを指しているかも確認してください。

### コンパイラや実行コマンドが見つからない

利用する言語の処理系がインストールされ、PATH から実行できるか確認してください。例えば C++ なら次を実行します。

```bash
g++ --version
```

### 公式サンプルを取得できない

- `online-judge-tools` がインストールされているか確認
- `oj --version` が実行できるか確認
- 問題URLが正しいか確認
- ネットワーク接続や AtCoder 側の状態を確認

手動テストの `runm` は、公式サンプル取得用の `online-judge-tools` を必要としません。

### 設定ファイルが見つからない

`cpsamplerunner.toml` がある作業フォルダーへ移動してからコマンドを実行してください。

## アンインストール

コマンドとインストール済みのツール本体を削除する場合：

```bash
rm -f ~/.local/bin/cp-runner
rm -rf ~/.local/share/cp-sample-runner
```

作業フォルダー内の `cpsamplerunner.toml`、ソースコード、問題URL、テストケースは削除されません。

## ライセンス

MIT License

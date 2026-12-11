# CP Sample Runner

C++ の競技プログラミング用サンプルテストツールです。AtCoder などの問題 URL を登録し、公式サンプルの取得・コンパイル・実行・出力比較を行います。

## フォルダー構成

このプロジェクトでは、**解答を書く場所・自作ライブラリ・テストツール本体を分離**します。

```text
competitiveprograming/
├── atcoder/
│   ├── practice.cpp       # 普段、問題を解くために編集するファイル
│   ├── problem_url.txt    # prob コマンドが作成・更新する問題 URL
│   └── testcase/
│       ├── samples/       # 公式サンプル（自動取得・キャッシュ）
│       └── manual/        # 自分で作ったテストケース
├── my_library/            # 自作 C++ ライブラリ（問題をまたいで使う）
└── CPSampleRunner/        # このツール本体。通常ここでは解答を書かない
    ├── cli.py
    ├── install.sh
    ├── settings/
    ├── tests/
    └── README.md
```

- 解答コードは基本的に `atcoder/practice.cpp` だけを使います。問題ごとのフォルダーを作る必要はありません。
- `my_library` は `atcoder` と同じ階層に置き、複数の問題から共通して使います。
- `CPSampleRunner` はテストツールの管理用です。解答コードや手動テストケースを置く場所ではありません。
- `prob` や `run` は、コマンドを実行したときの現在のフォルダーを作業場所として扱います。通常は `~/competitiveprograming/atcoder` で実行してください。

## 1. 必要な環境

想定環境は Windows + WSL2 + Ubuntu + VS Code です。Ubuntu のターミナルで以下を実行します。

```bash
sudo apt update
sudo apt install -y git g++ python3 python3-venv pipx
pipx ensurepath
```

Ubuntu のターミナルを閉じて開き直し、online-judge-tools をインストールします。

```bash
pipx install online-judge-tools
pipx inject online-judge-tools 'setuptools<82'
```

## 2. フォルダーを作ってツールを取得

```bash
mkdir -p ~/competitiveprograming/atcoder/testcase/{samples,manual}
mkdir -p ~/competitiveprograming/my_library
cd ~/competitiveprograming
git clone https://github.com/AtogawaConan/cp-sample-runner.git CPSampleRunner
```

## 3. ツールをインストール

```bash
cd ~/competitiveprograming/CPSampleRunner
bash install.sh
source ~/.bashrc
```

コマンドは `~/.local/bin` に登録されます。ツール本体の場所と、解答・テストケースを置く作業場所は別々に管理されます。

## 4. VS Code で開く

```bash
cd ~/competitiveprograming
code .
```

**必ず `competitiveprograming` フォルダー全体を開いてください。** `atcoder` だけを開くと、兄弟フォルダーの `my_library` と `CPSampleRunner` がエクスプローラーに表示されません。

普段編集するファイルは `atcoder/practice.cpp` です。問題を解くたびに、このファイルの中身を書き換えて使います。

## 5. 問題 URL を登録してテスト

まず、`practice.cpp` に解答コードを書いて保存します。その後、Ubuntu のターミナルで次のように実行します。

```bash
cd ~/competitiveprograming/atcoder
prob https://atcoder.jp/contests/abc342/tasks/abc342_b
run
```

上の URL は ABC342 B の例です。別の問題を解く場合は、その問題の URL に置き換えてください。

- `prob URL`：問題 URL を `problem_url.txt` に登録します。
- `run`：`practice.cpp` をコンパイルし、公式サンプルでテストします。
- 初回は公式サンプルを取得して `testcase/samples` に保存します。次回以降は保存済みのサンプルを利用します。

## 6. 自作ライブラリを使う

自作ライブラリは `~/competitiveprograming/my_library` に保存します。コンパイル時にこのフォルダーもインクルードパスへ追加されるため、ヘッダーファイルをインクルードして利用できます。

例：

```text
competitiveprograming/
├── atcoder/
│   └── practice.cpp
└── my_library/
    └── math.hpp
```

`practice.cpp`：

```cpp
#include <bits/stdc++.h>
#include "math.hpp"
using namespace std;

int main() {
    cout << my_gcd(12, 18) << '\\n';
}
```

`my_library/math.hpp`：

```cpp
#pragma once

inline int my_gcd(int a, int b) {
    while (b) {
        int r = a % b;
        a = b;
        b = r;
    }
    return a;
}
```

サブフォルダー内のヘッダーも、たとえば `#include "math/number_theory.hpp"` のように利用できます。

## 7. 自作テストケース

自作テストケースは `atcoder/testcase/manual` に置きます。`.in` が入力、同じ名前の `.out` が期待する出力です。

```text
testcase/manual/
├── case1.in
├── case1.out
├── case2.in
└── case2.out
```

保存したら、次のコマンドでテストします。

```bash
runm
```

手動テストケースは問題ごとに内容を入れ替えるか、別の場所に問題別で保管して、必要なケースを `manual` にコピーして使ってください。公式サンプルの保存先とは別です。

## 8. コマンド一覧

| コマンド | 動作 |
|---|---|
| `prob URL` | 問題 URL を `problem_url.txt` に登録 |
| `run` | `practice.cpp` を公式サンプルでテスト |
| `run other.cpp` | 指定した C++ ファイルを公式サンプルでテスト |
| `runm` | `testcase/manual` の自作ケースでテスト |
| `runf` | 公式サンプルを強制再取得してテスト |
| `showcache` | 現在の問題の公式サンプルを表示 |
| `showcache URL` | 指定 URL の公式サンプルを表示 |
| `listcache` | 公式サンプルのキャッシュ一覧を表示 |
| `deletecache` | 現在の問題のキャッシュを確認して削除 |
| `deletecache URL` | 指定 URL のキャッシュを確認して削除 |

判定は AC / WA / RE / TLE などで表示します。WA の場合は実際の出力と期待出力を確認できます。サンプルテストでの AC は、すべてのテストケースで正解することを保証するものではありません。

## 9. 作業場所のルール

- 解答を書くときは `~/competitiveprograming/atcoder/practice.cpp` を編集します。
- コマンドを実行するときは `cd ~/competitiveprograming/atcoder` で移動してから実行します。
- 問題 URL は `atcoder/problem_url.txt` に保存されます。
- 公式サンプルは `atcoder/testcase/samples` に保存されます。
- 自作テストケースは `atcoder/testcase/manual` に置きます。
- 共通で使う自作コードは `my_library` に置きます。
- ツールの更新や開発をするときだけ `CPSampleRunner` を操作します。

## 10. アンインストール

```bash
cd ~/competitiveprograming/CPSampleRunner
bash uninstall.sh
```

登録したコマンドと `~/.bashrc` の設定を削除します。`atcoder`、`my_library`、テストケース、解答コードは削除しません。

## 11. 開発者向けテスト

```bash
cd ~/competitiveprograming/CPSampleRunner
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
bash scripts/test_all.sh
```

GitHub Actions ではクリーンな Ubuntu 環境で自動テスト、インストール、サンプル実行を検証します。

## 対応・制限

- GNU++20 の C++ ソースを対象とします。
- AtCoder、Codeforces、yukicoder、Library Checker などの URL を識別します。実際の取得可否は online-judge-tools の対応状況にも依存します。
- インタラクティブ問題や特殊ジャッジ問題には対応していません。
- Python 3.10 以上、g++、online-judge-tools が必要です。

## License

MIT

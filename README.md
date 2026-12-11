# CP Sample Runner

C++ の競技プログラミング用サンプルテストツールです。AtCoder などの問題 URL を登録し、公式サンプルの取得・コンパイル・実行・出力比較を行います。

## 目標のフォルダー構成

このツール本体と、普段コードを書く場所は完全に分離します。

~~~text
competitiveprograming/
├── atcoder/
│   ├── practice.cpp
│   ├── problem_url.txt
│   └── testcase/
│       ├── samples/
│       └── manual/
├── my_library/
└── CPSampleRunner/
    ├── cli.py
    ├── install.sh
    ├── settings/
    ├── tests/
    └── README.md
~~~

prob や run は、コマンドを実行した現在のフォルダーを作業場所として扱います。通常は competitiveprograming/atcoder に移動してから使ってください。ツールのインストール先を作業場所として誤認しません。

## 1. 必要な環境

想定環境は Windows + WSL2 + Ubuntu + VS Code です。Ubuntu で以下を準備します。

~~~bash
sudo apt update
sudo apt install -y git g++ python3 python3-venv pipx
pipx ensurepath
~~~

Ubuntu のターミナルを閉じて開き直し、online-judge-tools を入れます。

~~~bash
pipx install online-judge-tools
pipx inject online-judge-tools 'setuptools<82'
~~~

## 2. フォルダーを作ってツールを取得

~~~bash
mkdir -p ~/competitiveprograming/{atcoder/testcase/manual,my_library}
cd ~/competitiveprograming
git clone https://github.com/AtogawaConan/cp-sample-runner.git CPSampleRunner
~~~

## 3. ツールをインストール

~~~bash
cd ~/competitiveprograming/CPSampleRunner
bash install.sh
source ~/.bashrc
~~~

コマンドは ~/.local/bin に登録されます。ツール本体の場所だけを記録し、作業場所は固定しません。

## 4. 最初のテスト

~~~bash
cd ~/competitiveprograming/atcoder
code .
~~~

practice.cpp を作り、次のコードを保存します。

~~~cpp
#include <bits/stdc++.h>
using namespace std;
int main() {
    int a, b;
    cin >> a >> b;
    cout << (a * b % 2 == 0 ? "Even" : "Odd") << '\n';
}
~~~

問題 URL を登録して実行します。

~~~bash
prob https://atcoder.jp/contests/abc086/tasks/abc086_a
run
~~~

初回は公式サンプルを取得し、testcase/samples に保存します。2回目以降は保存済みキャッシュを使います。

## 5. 自作ライブラリを使う

my_library は atcoder の兄弟フォルダーです。コンパイル時に自動でインクルードパスへ追加されるため、次のように書けます。

~~~text
competitiveprograming/
├── atcoder/practice.cpp
└── my_library/math.hpp
~~~

practice.cpp:

~~~cpp
#include <bits/stdc++.h>
#include "math.hpp"
using namespace std;
int main() {
    cout << my_gcd(12, 18) << '\n';
}
~~~

my_library/math.hpp:

~~~cpp
#pragma once
inline int my_gcd(int a, int b) {
    while (b) {
        int r = a % b;
        a = b;
        b = r;
    }
    return a;
}
~~~

math/number_theory.hpp のようなサブフォルダーも使えます。

## 6. 自作テストケース

atcoder/testcase/manual に入力と期待出力を同じ番号で保存します。

~~~text
testcase/manual/
├── sample-1.in
├── sample-1.out
├── sample-2.in
└── sample-2.out
~~~

.in はプログラムに渡す入力、.out は正しいと期待する出力です。同じ番号が1組です。

~~~bash
runm
~~~

問題ごとに内容を入れ替えるか、問題別に保管して必要なものを manual にコピーしてください。公式サンプルのキャッシュとは別に保存されます。

## 7. コマンド一覧

| コマンド | 動作 |
|---|---|
| prob URL | 問題 URL を problem_url.txt に登録 |
| run | 公式サンプルで practice.cpp をテスト |
| run other.cpp | 指定したソースをテスト |
| runm | testcase/manual の自作ケースでテスト |
| runf | 公式サンプルを強制再取得してテスト |
| showcache | 現在の問題のキャッシュを表示 |
| showcache URL | 指定 URL のキャッシュを表示 |
| listcache | 公式サンプルのキャッシュ一覧 |
| deletecache | 現在の問題のキャッシュを確認して削除 |
| deletecache URL | 指定 URL のキャッシュを確認して削除 |

判定は AC / WA / RE / TLE で表示します。WA では実際の出力と期待出力を表示します。サンプルテストは提出先での正解を保証するものではありません。

## 8. 作業場所のルール

- 通常の作業場所は ~/competitiveprograming/atcoder です。
- prob と run は実行時の現在のフォルダーを使います。
- URL ファイルは atcoder/problem_url.txt に作られます。
- 公式サンプルは atcoder/testcase/samples に保存されます。
- 自作ライブラリは competitiveprograming/my_library に置きます。
- ツール本体 CPSampleRunner の中に解答コードや自作ケースを置く必要はありません。

## 9. アンインストール

~~~bash
cd ~/competitiveprograming/CPSampleRunner
bash uninstall.sh
~~~

登録したコマンドと ~/.bashrc の設定を削除します。作業フォルダーや自作ライブラリ、テストケースは削除しません。

## 10. 開発者向けテスト

~~~bash
cd ~/competitiveprograming/CPSampleRunner
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
bash scripts/test_all.sh
~~~

GitHub Actions では Ubuntu 24.04 のクリーン環境で自動テスト、インストール、AtCoder サンプル実行を検証します。

## 対応・制限

- GNU++20 の C++ ソースを対象とします。
- AtCoder、Codeforces、yukicoder、Library Checker の URL を識別します。取得可否は online-judge-tools の対応状況にも依存します。
- インタラクティブ問題や特殊ジャッジ問題には対応していません。
- Python 3.10 以上、g++、online-judge-tools が必要です。


## 11. 既存環境からの移行

以前の構成で CPSampleRunner 内に my_library や sr/pr.cpp を置いていた場合は、新しいフォルダー構成へコピーできます。コピー元は削除せず、既存ファイルも上書きしません。

新しい構成の CPSampleRunner を clone した後、次のように実行します。第1引数は旧ツールフォルダー、第2引数は旧解答コードのフォルダーです。

~~~bash
cd ~/competitiveprograming/CPSampleRunner
bash scripts/migrate_workspace.sh ~/atcoder/AtCoder-project-complete ~/atcoder/AtCoder
~~~

この例では、旧ツール内の my_library と手動サンプルを新しい兄弟フォルダーへコピーし、旧解答フォルダーの sr/pr.cpp を atcoder/practice.cpp にコピーします。既に移行先ファイルがある場合は上書きしません。

コピー後に次を実行して確認します。

~~~bash
cd ~/competitiveprograming/atcoder
run
~~~

問題なく動くことを確認するまで、旧フォルダーは削除しないでください。

## License

MIT

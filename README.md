# CP Sample Runner

競技プログラミングの解答コードを、公式サンプルや自作テストケースでコンパイル・実行するツールです。

この README は、初めて使う人が **インストール → 初期設定 → 公式サンプル実行 → 自作テスト → 日々の利用 → 更新** の順番で進められるように構成しています。

---

# 0. まず全体像を知ろう

CP Sample Runner は「ツール本体」と「問題を解く作業フォルダー」を分けて使います。

- **ツール本体**：サンプル取得、コンパイル、実行を行うプログラム。一度インストールすれば複数の作業フォルダーで共通利用できます。
- **作業フォルダー**：自分のソースコード、問題URL、テストケース、設定ファイルを置く場所。

~~~text
ホームフォルダー
├── .local/
│   ├── bin/cp-runner                 ← 実行コマンド
│   └── share/cp-sample-runner/       ← インストール済みツール本体
├── tools/
│   └── cp-sample-runner/             ← GitHubから取得する更新用フォルダー
└── competitive-programming/
    ├── atcoder/
    │   ├── cpsamplerunner.toml       ← この作業フォルダーの設定
    │   ├── problem_url.txt           ← 現在解いている問題のURL
    │   ├── practice.cpp              ← 解答コード
    │   └── testcase/
    │       ├── samples/              ← 公式サンプル
    │       └── manual/               ← 自作テストケース
    └── my_library/                   ← 自作ライブラリ（任意）
~~~

上記は構成例です。既存のフォルダーやファイルをそのまま使えます。設定ファイルで実際の場所を指定してください。

---

# 1. 利用できる環境と必要なもの

## OS

| OS | 利用方法 |
|---|---|
| Linux | Bash ターミナルで利用 |
| Windows 10 / 11 | WSL2 + Ubuntu などの Linux 環境から利用 |
| macOS | Bash / Zsh ターミナルで利用できる想定。環境によって追加調整が必要な場合があります |
| Windows（WSLなし） | 現在のインストーラーでは直接利用できません |

Windows の場合は WSL2 + Ubuntu 24.04 を使います。まだ WSL がない場合は、管理者権限の PowerShell で次を実行し、案内に従って再起動してください。

~~~powershell
wsl --install -d Ubuntu-24.04
~~~

再起動後、Ubuntu を起動して Linux のユーザー名とパスワードを設定します。以降の Linux コマンドは Ubuntu のターミナルで実行してください。VS Code を使う場合は WSL 拡張機能で Ubuntu に接続したウィンドウを開きます。PowerShell と Ubuntu のターミナルを混同しないでください。

## 全ユーザー共通で必要なもの

- Git
- Python 3.11 以上
- Bash
- インターネット接続（インストール時・公式サンプル取得時）

バージョン確認：

~~~bash
git --version
python3 --version
~~~

Python 3.11 以上が必要です。設定ファイルの読み込みに Python 標準ライブラリ tomllib を使用します。

### Ubuntu / WSL2 の場合

Ubuntu 24.04 では、共通ツールと C++ 用コンパイラを次のコマンドでまとめて導入できます。

~~~bash
sudo apt update
sudo apt install -y git python3 python3-pip pipx build-essential
~~~

Python のバージョンを確認してください。3.11 以上である必要があります。

~~~bash
python3 --version
git --version
g++ --version
~~~

### macOS の場合

Homebrew を利用している場合は、次のコマンドで Git / Python / pipx を導入できます。

~~~bash
brew install git python pipx
~~~

C++ を使う場合は Xcode Command Line Tools も必要です。次を実行して導入してください。

~~~bash
xcode-select --install
~~~

macOS は利用できる想定ですが、すべてのバージョン・構成での動作を保証するものではありません。

## 使用する言語の実行環境

ツール自体にコンパイラや言語ランタイムは含まれません。使用する言語のものを別途インストールしてください。

| 言語 | 必要なもの | 拡張子 |
|---|---|---|
| C | GCC（gcc） | .c |
| C++ | G++（g++） | .cpp / .cc / .cxx |
| Python | Python 3 | .py |
| JavaScript | Node.js | .js / .mjs |
| Java | JDK（javac / java） | .java |
| Rust | Rust（rustc） | .rs |
| Go | Go | .go |
| C# | .NET 10 SDK | .cs |
| Kotlin | kotlinc と JDK | .kt |
| Ruby | Ruby | .rb |
| Swift | swiftc | .swift |

例：C++ なら g++ --version で確認できます。

---

# 2. ツールをインストールする

この作業は基本的に最初の1回だけです。

## 2-1. GitHub から取得する

ここではホームフォルダーの tools に置きます。別の場所でも構いません。

~~~bash
mkdir -p ~/tools
cd ~/tools
git clone https://github.com/AtogawaConan/cp-sample-runner.git
cd cp-sample-runner
~~~

## 2-2. インストールする

~~~bash
bash install.sh
~~~

インストーラーは次の場所に配置します。

- ~/.local/share/cp-sample-runner/：実際に使うツール本体
- ~/.local/bin/cp-runner：すべての機能を呼び出す本体コマンド
- ~/.local/bin/run / runm / runf / prob：普段使う短いコマンド

~/.local/bin が PATH に含まれていないという案内が出た場合、Bash では次を実行します。

~~~bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
~~~

macOS で Zsh を使う場合は ~/.zshrc に同じ PATH 設定を追加してください。

## 2-3. インストールを確認する

~~~bash
cp-runner
~~~

使い方が表示されれば成功です。インストール後は、公式サンプルを run、自作テストを runm、公式サンプルの再取得を runf、問題URLの登録を prob で実行できます。初回はターミナルを開き直すか、Bash なら source ~/.bashrc、Zsh なら source ~/.zshrc を実行してください。

---

# 3. 作業フォルダーを準備する

既存の競プロ用フォルダーがある場合は、そこへ移動してください。新しく作る場合の例：

~~~bash
mkdir -p ~/competitive-programming/atcoder
cd ~/competitive-programming/atcoder
~~~

**以降の run / runm / runf / prob コマンドは、cpsamplerunner.toml がある作業フォルダー内で実行します。**

## 3-1. 設定ファイルを作成する

C++ の場合：

~~~bash
cp-runner init cpp
~~~

cpsamplerunner.toml が作成されます。初期設定ではソースファイル名が main.cpp です。自分のファイル名に合わせて、次の手順で変更します。

他の言語の場合は cpp の部分を言語名に変えます。利用できる名前は「対応言語一覧」を参照してください。

設定ファイルがすでに存在する場合、init は上書きしません。

## 3-2. 解答コードを置く

設定ファイルの source に指定した場所へ、解答コードを置きます。例えば practice.cpp を使うなら：

~~~text
atcoder/
├── cpsamplerunner.toml
└── practice.cpp
~~~

---

# 4. 設定ファイルを編集する

cpsamplerunner.toml は作業フォルダーごとの設定ファイルです。VS Code などのエディターで開いて編集します。

## 4-1. C++ の基本設定例

ソースファイル名が practice.cpp の場合：

~~~toml
[runner]
language = "cpp"
source = "practice.cpp"
manual_dir = "testcase/manual"
sample_dir = "testcase/samples"
library_dirs = []
~~~

| 項目 | 役割 |
|---|---|
| language | 使用する言語 |
| source | 実行するソースファイル |
| manual_dir | 自作テストケースを置くフォルダー |
| sample_dir | 公式サンプルを保存するフォルダー |
| library_dirs | C / C++ のヘッダー検索先 |

パスは、作業フォルダー（cpsamplerunner.toml がある場所）を基準に指定します。

## 4-2. ソースファイルがサブフォルダーにある場合

例えば src/main.cpp の場合、source を src/main.cpp にします。

~~~toml
source = "src/main.cpp"
~~~

## 4-3. 自作ライブラリを使う場合

次の構成で、atcoder から見て1つ上の my_library を参照する例です。

~~~text
competitive-programming/
├── my_library/
└── atcoder/
    ├── cpsamplerunner.toml
    └── practice.cpp
~~~

設定：

~~~toml
library_dirs = ["../my_library"]
~~~

複数指定もできます。

~~~toml
library_dirs = ["../my_library", "../another_library"]
~~~

library_dirs は C / C++ のインクルード検索先です。指定したフォルダーが存在しないとエラーになります。

---

# 5. AtCoder の公式サンプルを使う

公式サンプルの取得には online-judge-tools が必要です。手動テストだけを使う場合は不要です。

## 5-1. online-judge-tools を準備する

pipx がインストール済みなら：

~~~bash
pipx install online-judge-tools
~~~

pipx がない場合は、[pipx の公式インストールガイド](https://pipx.pypa.io/stable/installation/)に従って先にインストールしてください。

確認：

~~~bash
oj --version
~~~

バージョンが表示されれば準備完了です。

## 5-2. 解く問題のURLを登録する

作業フォルダーで、AtCoder の問題URLを登録します。

~~~bash
prob https://atcoder.jp/contests/abc342/tasks/abc342_b
~~~

このURLは problem_url.txt に保存されます。別の問題に移るときは、新しいURLを登録し直します。

## 5-3. 公式サンプルを実行する

~~~bash
run
~~~

初回は公式サンプルを取得して保存し、プログラムを実行します。2回目以降は保存済みのサンプルを使います。

| 表示 | 意味 |
|---|---|
| AC | 出力が期待値と一致 |
| WA | 出力が期待値と不一致 |
| RE | プログラムが異常終了 |
| TLE | 実行時間制限を超過 |
| COMPILE ERROR | コンパイル失敗 |

WA の場合は実際の出力と期待する出力が表示されます。RE の場合はエラー出力などが表示されます。

出力比較では末尾の改行の違いは無視します。それ以外の行や文字の違いは区別します。

## 5-4. 公式サンプルを再取得する

~~~bash
runf
~~~

通常の run は保存済みサンプルを再利用します。runf は公式サンプルを強制的に再取得して保存し、そのサンプルを実行します。

---

# 6. 自作テストケースを使う

公式サンプル以外にも、自分で入力と期待する出力を用意してテストできます。

## 6-1. フォルダーを作る

初期設定では testcase/manual を使います。

~~~bash
mkdir -p testcase/manual
~~~

## 6-2. 入力と正解出力を作る

1ケースにつき、同じ名前の .in と .out を用意します。

~~~text
testcase/manual/
├── case1.in
├── case1.out
├── case2.in
└── case2.out
~~~

- .in：プログラムに入力する内容
- .out：正しいと期待する出力

例えば、2つの整数を足すプログラムなら、case1.in は次の内容です。

~~~text
2 3
~~~

case1.out は次の内容です。

~~~text
5
~~~

.in と .out の名前の前半部分を一致させてください。対応する .out がない .in は警告となり、そのケースは実行されません。

## 6-3. 自作テストを実行する

~~~bash
runm
~~~

作成した手動テストケースをすべて実行します。ファイル名順に処理されるため、case1、case2 のような名前にすると確認しやすくなります。

---

# 7. 普段使うコマンド

| コマンド | 使う場面 | 動作 |
|---|---|---|
| prob URL | 解く問題を変える | 問題URLを登録 |
| run | 公式サンプルを確認 | 保存済みサンプルで実行。未取得なら取得 |
| runm | 自作ケースを確認 | 手動テストケースを実行 |
| runf | 公式サンプルを取り直す | 強制再取得して実行 |
| cp-runner init LANGUAGE | 新しい作業フォルダーを準備 | 設定ファイルを作成 |

ソースファイルを一時的に指定することもできます。

~~~bash
run practice.cpp
runm practice.cpp
~~~

実行時間制限は秒単位で変更できます。

~~~bash
run --timeout 5
~~~

---

# 8. 対応言語一覧

設定ファイルの language に指定できる値：

| 言語 | 設定値 | 実行方法 |
|---|---|---|
| C | c | GCC / C17 |
| C++ | cpp | G++ / GNU++20 |
| Python | python | python3 |
| JavaScript | javascript | Node.js |
| Java | java | javac でコンパイル後 java |
| Rust | rust | rustc |
| Go | go | go build |
| C# | csharp | .NET 10 SDK |
| Kotlin | kotlin | kotlinc で JAR を作成し Java で実行 |
| Ruby | ruby | ruby |
| Swift | swift | swiftc |

language = "auto" とすると、ソースファイルの拡張子から言語を判定します。

~~~toml
[runner]
language = "auto"
source = "main.cpp"
manual_dir = "testcase/manual"
sample_dir = "testcase/samples"
library_dirs = []
~~~

C は C17、C++ は GNU++20 でコンパイルします。C / C++ では警告オプション、AddressSanitizer、UBSan を有効にします。各言語のコンパイラや実行環境は別途インストールしてください。

---

# 9. トラブルシューティング

## run と入力しても古いコマンドが動く / cp-runner run しか動かない

以前の AtCoder 用に作った run 関数や alias が、新しい run コマンドより優先されている可能性があります。最新版の install.sh は Bash / Zsh の設定ファイルにある古い run / runm / runf / prob の alias・関数だけを解除します。showcache / listcache / deletecache など他の関数は変更しません。更新後、次を実行してください。

~~~bash
source ~/.bashrc
~~~

Zsh の場合は source ~/.zshrc です。その後、どの run が呼び出されるか確認します。

~~~bash
type -a run
which run
~~~

~/.local/bin/run が表示されれば新しいコマンドです。まだ別の場所が表示される場合は、その場所にある古い run を確認して削除してください。

## cp-runner: command not found / run: command not found

~/.local/bin が PATH に含まれていない可能性があります。Bash の場合：

~~~bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
~~~

Zsh の場合は ~/.zshrc に同じ設定を追加します。インストール後にターミナルを開き直す方法でも反映できます。

## Python のバージョンが古い

~~~bash
python3 --version
~~~

Python 3.11 以上が必要です。

## oj コマンドが見つからない

online-judge-tools がインストールされているか、PATH が通っているか確認します。

~~~bash
oj --version
~~~

手動テストの runm は oj を必要としません。

## ソースファイルが見つからない

cpsamplerunner.toml の source と実際のファイル名・場所が一致しているか確認します。設定ファイルがある作業フォルダーへ移動してから実行してください。

## コンパイラが見つからない

使用する言語の実行環境がインストールされているか確認します。C++ の場合：

~~~bash
g++ --version
~~~

## 手動テストが見つからない

manual_dir のフォルダーが存在するか、同じ名前の .in と .out が揃っているか確認します。

## COMPILE ERROR が出る

表示されたエラーメッセージを確認します。ソースコードのエラー、コンパイラの未導入、ライブラリのパス間違いなどが考えられます。

## cpsamplerunner.toml の読み込みエラー / TOMLDecodeError

設定ファイルの書き方に誤りがある可能性があります。

- 項目名のスペルが正しいか確認する
- 文字列を半角のダブルクォーテーションで囲む
- `[runner]` が1つだけあるか確認する
- `=` の左右に余計な記号がないか確認する

まず、README の設定例をコピーし、language と source だけを自分の環境に合わせて変更してみてください。

## source file not found / ソースファイルが見つからない

設定ファイルの `source` は、作業フォルダーからの相対パスです。次のコマンドで、ファイルが存在するか確認します。

~~~bash
pwd
ls -l
~~~

例えばコードが `src/main.cpp` にあるなら、`source = "src/main.cpp"` と指定します。

## 手動テストでケースが0件になる

次を確認してください。

- `manual_dir` で指定したフォルダーにファイルがある
- 入力ファイルが `.in`、期待出力ファイルが `.out`
- 同じケースのファイル名が一致している（例：`case1.in` と `case1.out`）
- ファイル名の拡張子が二重になっていない（例：`case1.in.txt` になっていない）

## Permission denied と表示される

ファイルやフォルダーの権限を確認してください。自分のホームディレクトリー内で作業し、管理者権限が必要な場所に作業フォルダーを置かないことをおすすめします。インストール後に実行権限を付け直す場合：

~~~bash
chmod +x ~/.local/bin/cp-runner ~/.local/bin/run ~/.local/bin/runm ~/.local/bin/runf ~/.local/bin/prob
~~~

## TLE になる / 実行が終わらない

- 入力待ちになっていないか確認する
- 無限ループや計算量の大きい処理がないか確認する
- 必要に応じて実行時間制限を調整する（例：`run --timeout 5`）

時間制限を長くしても、AtCoder の本番環境での制限が変わるわけではありません。

## C++ で AddressSanitizer / UBSan のエラーが出る

配列の範囲外アクセス、未定義動作などを検出した可能性があります。エラーの先頭と、表示されたソースコードの行番号を確認してください。原因を直してから再実行してください。

## 公式サンプルを取得できない

- 問題URLが正しいか
- インターネットに接続できるか
- oj --version が実行できるか
- 対象サイト・問題が自動取得に対応しているか

を確認してください。自動取得に対応していないサイトでは、自作テストケースを用意して runm を使います。

---

# 10. 以前のフォルダー構成から移行する（必要な場合のみ）

以前のプロジェクトに `sr/pr.cpp`、`my_library/`、`settings/manual_samples/` がある場合は、移行スクリプトを利用できます。**コピー元と移行先を明示する必要があり、コピー元は削除されません。**

例として、旧プロジェクトが `~/competitiveprograming/AtCoder-project-complete`、新しい作業場所の親が `~/competitiveprograming` の場合：

~~~bash
cd ~/tools/cp-sample-runner
bash scripts/migrate_workspace.sh \
  ~/competitiveprograming/AtCoder-project-complete \
  ~/competitiveprograming
~~~

必要に応じて、3番目の引数に `sr/pr.cpp` があるフォルダーを指定できます。移行先の既存ファイルは上書きしません。`.gitignore` に必要な2項目を追加しますが、既存の内容は保持します。

移行後は `~/competitiveprograming/atcoder` の `cpsamplerunner.toml` を確認し、`source = "practice.cpp"`、`library_dirs = ["../my_library"]` など実際の構成に合わせて設定してください。

---

# 11. ツールを更新する

インストール時に clone した更新用フォルダーへ移動します。ここでは ~/tools/cp-sample-runner に置いた場合を例にします。

~~~bash
cd ~/tools/cp-sample-runner
git pull --ff-only
bash install.sh
~~~

最新のツール本体がユーザー領域へコピーされます。各問題の作業フォルダー、設定ファイル、ソースコード、テストケースを移動・削除する必要はありません。

---

# 12. 再インストールする

コマンドが古い場所を参照する、インストール状態がおかしいなどの場合は、次の手順で入れ直せます。

**先に、作業フォルダー（ソースコード・設定ファイル・テストケース・自作ライブラリ）がツール本体のフォルダー内に置かれていないことを確認してください。** 通常の作業フォルダーはそのまま残ります。

まず更新用フォルダーを最新にします。

~~~bash
cd ~/tools/cp-sample-runner
git pull --ff-only
~~~

次に、取得した最新版のアンインストーラーを使って旧版を削除してから再インストールします。旧版のアンインストーラーでは、古いシェル設定を完全に削除できない場合があるためです。

~~~bash
bash ~/tools/cp-sample-runner/uninstall.sh
cd ~/tools/cp-sample-runner
bash install.sh
~~~

最後にシェル設定を読み込み直します。

~~~bash
source ~/.bashrc
~~~

Zsh の場合は source ~/.zshrc です。作業フォルダーのデータは削除されません。

# 13. アンインストールする

インストール済みのコマンドとツール本体を削除するには、次を実行します。

~~~bash
bash ~/.local/share/cp-sample-runner/uninstall.sh
~~~

このスクリプトは CP Sample Runner のランチャーとシェル設定の管理ブロックを削除します。古いバージョンのランチャーも、CP Sample Runner の旧インストール先を参照していると確認できた場合だけ削除します。別のプログラムと判断できないコマンドは残します。

GitHub から取得した更新用フォルダーも不要なら、別途削除します。

~~~bash
rm -rf ~/tools/cp-sample-runner
~~~

作業フォルダー内の設定ファイル、問題URL、ソースコード、テストケース、自作ライブラリは削除されません。**ツール本体のフォルダー（~/.local/share/cp-sample-runner）に自分のファイルを保存している場合は、アンインストール前に別の場所へ移してください。**

---

# ライセンス

MIT License

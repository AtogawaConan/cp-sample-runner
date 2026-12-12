# CP Sample Runner

言語や作業フォルダー構成に縛られず使える、競技プログラミング向けサンプルテストツールです。

## 対応言語

| 言語 | 実行方式 | 必要な環境 |
|---|---|---|
| C++ | g++ でコンパイル | g++ |
| Python | 直接実行 | Python 3 |
| JavaScript | Node.js で実行 | Node.js |
| Java | javac / java | JDK |
| Rust | rustc でコンパイル | Rust |
| Go | go build | Go |

## インストール（WSL / Ubuntu）

Python 3.11以上とGitが必要です。利用する言語のコンパイラ・ランタイムも別途インストールしてください。

```bash
sudo apt update
sudo apt install -y git python3
mkdir -p ~/.local/bin
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
git clone https://github.com/AtogawaConan/cp-sample-runner.git
cd cp-sample-runner
bash install.sh
```

ツール本体は `~/.local/share/cp-sample-runner`、コマンドは `~/.local/bin/cp-runner` に配置されます。作業フォルダーにツール本体を置く必要はありません。AtCoderの公式サンプル取得には online-judge-tools も必要です（`pipx install online-judge-tools`）。

## 使い方

任意の作業フォルダーで設定を作ります。

```bash
mkdir my-contest
cd my-contest
cp-runner init python
```

生成された `cpsamplerunner.toml` を編集します。

```toml
[runner]
language = "python"
source = "src/main.py"
manual_dir = "tests/manual"
library_dirs = ["lib"]
```

ソースコードやテストケースの構成は自由です。たとえば：

```text
my-contest/
├── cpsamplerunner.toml
├── problem_url.txt
├── src/main.py
├── lib/
└── tests/manual/
    ├── sample-1.in
    └── sample-1.out
```

```bash
cp-runner prob https://atcoder.jp/contests/abc086/tasks/abc086_a
cp-runner run
cp-runner runm
```

`run` は公式サンプル、`runm` は手動ケース、`runf` は公式サンプルの強制再取得です。手動ケースは同名の `.in` と `.out` をペアにします。

## 設定

- `language`: `cpp`, `python`, `javascript`, `java`, `rust`, `go`, `auto`
- `source`: ソースファイルへの相対パス
- `manual_dir`: 手動テストケースのフォルダー
- `library_dirs`: C++ のインクルード検索フォルダー一覧

`auto` は拡張子から言語を判定します。新しい言語を追加する場合は `settings/runner/language_runner.py` にビルド・実行方法を追加します。

## 注意

- Python 3.11以上が必要です（標準ライブラリの TOML 読み込みを使用）。
- C++はGNU++20でビルドし、AddressSanitizer / UBSanを有効にします。
- 各言語のコンパイラ・ランタイムは利用者自身で導入してください。
- サンプルテストのACは全テストケースでの正解を保証しません。

## License

MIT

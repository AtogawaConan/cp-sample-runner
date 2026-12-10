# Submission Errors — AtCoder提出エラー対処法

`oj s` で提出できない場合の原因と対処方法をまとめる。

---

## 1. ログイン・Cookie期限切れ

### 症状
- `Please sign in first.`
- `You are not signed in.`
- 提出時にログインを要求される

### 原因
AtCoderのログインセッションが無効になっている。

### 対処手順

**STEP 1：EdgeでAtCoderにログイン**

https://atcoder.jp/

EdgeでAtCoderにログインする。

**STEP 2：REVEL_SESSIONを取得**

1. AtCoderのページで `F12+fn` を押す。
2. `:.(メニュー）>>Application` を開く。
3. `Storage` → `Cookies` → `https://atcoder.jp` を選択。
4. `REVEL_SESSION` のValueをコピーする。

※ Cookieは認証情報なので、他人に共有しない。

**STEP 3：VS CodeのUbuntuターミナルで入力**

以下をそのままコピーして実行する。

```bash
read -rsp "REVEL_SESSION: " REVEL_SESSION
echo
export REVEL_SESSION
```
（readからSESSIONまでcopy

`REVEL_SESSION:` と表示されたら、コピーしたValueを貼り付けてEnter。

※ 入力中に文字が表示されないのは正常。

**STEP 4：AtCoderに再認証**

```bash
~/.local/share/pipx/venvs/online-judge-tools/bin/oj-api login-service https://atcoder.jp/
```

**STEP 5：成功確認**

次の表示が出れば成功。

```text
"status": "ok"
"loggedIn": true
```

**STEP 6：ログイン状態を確認**

```bash
oj login https://atcoder.jp/
```

次の表示が出れば完了。

```text
[SUCCESS] You have already signed in.
```

---

## 2. コンパイルエラー

### 症状
- `Compilation Error`
- コンパイルに失敗する

### 原因
- 文法ミス
- 型の不一致
- 変数・関数の定義ミス

### 対処

```bash
g++ main.cpp -o main
```

エラーの行番号を確認して修正する。

---

## 3. ファイルが見つからない

### 症状
- `No such file or directory`

### 原因
- ファイル名の間違い
- 現在のディレクトリが違う

### 対処

```bash
pwd
ls
```

現在の場所とファイル名を確認する。

---

## 4. 通信エラー

### 症状
- タイムアウト
- 接続に失敗する
- サーバーに接続できない

### 原因
- インターネット接続の問題
- AtCoder側の一時的な障害

### 対処
1. インターネット接続を確認する。
2. 少し時間を空けて再実行する。
3. AtCoderのサイトが正常に開けるか確認する。

---

## 5. 提出先・問題の認識エラー

### 症状
- 問題を正しく認識できない
- コンテスト情報を取得できない

### 原因
- URLの間違い
- 問題ページの指定ミス

### 対処
- AtCoderの問題URLを確認する。
- 正しい問題ページで操作する。

---

## 6. 言語設定エラー

### 症状
- 提出言語を正しく判定できない

### 対処
- ファイルの拡張子が `.cpp` か確認する。
- 提出時の言語選択を確認する。

---

## 7. 提出エラー時の基本確認順序

1. [ ] 提出ファイルが存在するか確認
2. [ ] ファイル名・ディレクトリを確認
3. [ ] ローカルでコンパイルできるか確認
4. [ ] AtCoderのログイン状態を確認
5. [ ] 問題URLを確認
6. [ ] 通信環境を確認

---

## 8. エラー記録

今後発生したエラーと解決方法を記録する。

| 発生日 | エラー内容 | 原因 | 解決方法 |
|---|---|---|---|
| | | | | |

---

## 注意事項

- `cookie.jar` は `~/.local/share/online-judge-tools/cookie.jar` に保存される。
- ターミナルを閉じても保存済みCookieは残る。
- セッションが有効な間は再入力不要。
- Cookieの値をソースコードやGitHubに公開しない。
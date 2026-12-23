<!-- Made by scripts/build.py from packaging/i18n/ja.txt: edit that file -->
<p align="center"><img src="../../assets/cover-en.png" alt="taskoutfit" width="100%"></p>

<h1 align="center">taskoutfit</h1>

<p align="center"><b>AIアシスタントのための品質レイヤー。課題を明確にし、該当する職業のルールを適用し、完了と報告する前に結果を検証します。</b></p>

<p align="center" id="languages">
<a href="../../README.md">English</a> · <a href="../../docs/i18n/uk.md">Українська</a> · <a href="../../README.ru.md">Русский</a> · <a href="../../docs/i18n/zh.md">简体中文</a> · <a href="../../docs/i18n/es.md">Español</a> · <a href="../../docs/i18n/pt.md">Português (Brasil)</a> · <a href="../../docs/i18n/fr.md">Français</a> · <a href="../../docs/i18n/de.md">Deutsch</a> · <b>日本語</b> · <a href="../../docs/i18n/ko.md">한국어</a> · <a href="../../docs/i18n/hi.md">हिन्दी</a> · <a href="../../docs/i18n/it.md">Italiano</a>
</p>

<p align="center"><sub>要点の翻訳です。完全な最新版： <a href="../../README.md">English</a></sub></p>

## インストール

**お使いの AI に送るメッセージは一つです。** 次の文章をコピーし、ご利用の AI プログラムに送信してください。AI が動作中のプログラムを判別し、プラグインのインストールと設定を行います。コマンドの承認を求められる場合があります。

```text
taskoutfit をインストールして設定してください：https://github.com/rettargatted/taskoutfit
https://raw.githubusercontent.com/rettargatted/taskoutfit/main/INSTALL.md を読み、あなたが動作しているプログラムの項目に従ってください。
すべての手順を自分で行い、推奨設定を選び、結果を確認してください。私なしではできないことだけを私に尋ねてください。
私の設定、ファイル、ほかのプラグインは変更しないでください。
私のコンピューターにアクセスできない場合、インストールはできません。その旨を一文で伝え、このメッセージですべてをインストールできるプログラムとして Claude Code、Codex、Gemini CLI を挙げ、以後このチャットでそのページのルールに従ってください。
ページも開けない場合は、以後このチャットで次のルールに従ってください：依頼を目的から判断し、事実を確認し、数値を計算し、結果を依頼と照合し、確認していない点を明示する。
```

ウェブサイト上のチャットではプログラムをインストールできません。その場合、同じ文章により現在のチャットにルールが適用されます。

## 手動でのインストール

ご自身でインストールする場合は、該当する項目を開いてください。完了後、新しいチャットを開いてください。

<details>
<summary><b>Claude Code</b></summary>

ターミナルで次のコマンドを実行し、新しいチャットを開いてください。最初のメッセージで短い設定が始まります。

```bash
claude plugin install taskoutfit --marketplace rettargatted/taskoutfit
```

</details>

<details>
<summary><b>GitHub Copilot CLI</b></summary>

ターミナルで実行してください：

```bash
copilot plugin marketplace add rettargatted/taskoutfit
copilot plugin install taskoutfit@taskoutfit
```

</details>

<details>
<summary><b>VS Code</b></summary>

コマンドパレットを開き、**Chat: Install Plugin from Source** を選択して、次のアドレスを入力してください：

```
https://github.com/rettargatted/taskoutfit
```

</details>

<details>
<summary><b>Codex</b></summary>

ターミナルで実行し、Codex で `/hooks` と入力して taskoutfit のフックを承認してください：

```bash
codex plugin marketplace add rettargatted/taskoutfit
codex plugin add taskoutfit@taskoutfit
```

</details>

<details>
<summary><b>Gemini CLI</b></summary>

ターミナルで実行し、プログラムから確認を求められたらインストールを承認してください：

```bash
gemini extensions install https://github.com/rettargatted/taskoutfit --ref gemini
```

</details>

<details>
<summary><b>Cursor</b></summary>

ターミナルで実行し、Cursor を再起動してください：

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
mkdir -p ~/.cursor/plugins/local
cp -R ~/taskoutfit/plugin ~/.cursor/plugins/local/taskoutfit
```

</details>

<details>
<summary><b>OpenCode</b></summary>

ターミナルで実行してください：

```bash
opencode plugin add 'github:rettargatted/taskoutfit::path:plugin'
```

</details>

<details>
<summary><b>Qwen Code</b></summary>

ターミナルで実行し、プログラムから確認を求められたらインストールを承認してください：

```bash
git clone -b qwen https://github.com/rettargatted/taskoutfit ~/taskoutfit-qwen
qwen extensions install ~/taskoutfit-qwen
```

</details>

<details>
<summary><b>Factory Droid</b></summary>

ターミナルで実行してください：

```bash
droid plugin marketplace add https://github.com/rettargatted/taskoutfit
droid plugin install taskoutfit@taskoutfit --scope user
```

</details>

<details>
<summary><b>Google Antigravity</b></summary>

ターミナルで実行し、プログラムから確認を求められたらインストールを承認してください：

```bash
git clone -b antigravity https://github.com/rettargatted/taskoutfit ~/taskoutfit-antigravity
agy plugin install ~/taskoutfit-antigravity
```

</details>

<details>
<summary><b>複数のプログラムに一括で導入（テキストのみ）</b></summary>

インストーラーは、見つかったプログラムにルールとスキルを追加します。自動的に動作するコードは含みません。予定している変更をすべて表示し、確認後にのみ実行します。

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
python3 ~/taskoutfit/install.py
```

</details>

<details>
<summary><b>ウェブサイト上のチャット：ChatGPT、Gemini、Claude</b></summary>

コマンドにより `taskoutfit-for-chats` フォルダーが作成されます。チャットの設定用の簡潔なルールと、対応するサービスにアップロードできるスキルが含まれます。

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
python3 ~/taskoutfit/scripts/setup.py chat ~
```

</details>

各プラグインの対応範囲と状態: [PLUGINS](../PLUGINS.md)

必要なもの：Python 3.9 以降。ほかの依存関係はありません。

## 実際の違い

| 依頼 | ルールがない場合によくある結果 | taskoutfit を使う場合 |
|---|---|---|
| 「うちのカフェのページを作って」 | すぐにページができるが、価格は架空で、スマートフォンでの確認もない | 最初に対象者、内容、受け入れ基準を決める。スマートフォンとパソコンの幅でページを確認し、足りない情報を一覧にする |
| 「まだ動かない」 | 別の推測を試す | 不具合を再現し、原因を特定して修正し、元の手順をもう一度実行する |
| 「価格はユーロで。前にも言ったよ」 | 次のチャットで指示が失われる | 指示が保存され、以後のチャットで適用される |
| 「TCP と UDP の違いは？」 | 回答 | 回答のみ。余分な工程はない |

## 仕組み

<p align="center"><img src="../../assets/demo-en.gif" alt="仕組み" width="100%"></p>

依頼ごとに、作業量と誤りの影響に応じて5段階のレベルが割り当てられます。選択は自動で、コマンドは不要です。質問には余分な工程がありません。重要な作業には職業別のルールと独立した確認が加わります。重大なプロジェクトには仕様書、作業・確認・テストを分担するエージェント、3者による評議が加わります。

<p align="center"><img src="../../assets/levels-en.png" alt="質問から重大なプロジェクトまでの5段階" width="100%"></p>

Claude Code では、必要な確認が終わるまでプログラムが作業を差し戻します。差し戻しの回数には上限があり、完了しなかった確認は回答に明記されます。 [HOW-IT-WORKS](../HOW-IT-WORKS.md)

## 職業と作業

142の職業と作業のルール、426の作業手順、13の詳細な基準があります。依頼ごとに該当するルールが選ばれ、それだけが読み込まれます。ほかはチャットの容量を使いません。

<p align="center"><a href="../PROFESSIONS.md"><img src="../../assets/professions-en.png" alt="職業と作業" width="100%"></a></p>

医療、法律、金融、建設のカードは一般的な作業ルールです。有資格の専門家に代わるものではありません。

## コンポーネント

| コンポーネント | 機能 |
|---|---|
| **checks** | 依頼ごとに確認の深さを決める |
| **briefs** | 短い依頼を仕様書に発展させる |
| **professional rules** | 該当する職業の基準を適用する |
| **corrections** | 利用者の訂正を保存し、以後に適用する |
| **working rules** | 推測ではなく確認を求め、依頼の範囲を超える変更をしない |
| **planner** | 複数のチャットにわたる大きなプロジェクトを管理する |
| **prompt writer** | 画像、動画、音声、コードなど、ほかのAIツール向けのプロンプトを作る |
| **strict check** | 健康、お金、法律、元に戻せない削除について詳しく確認する |
| **tool offers** | 審査済みの一覧からツールを勧める。インストールには承認が必要 |
| **my skills** | すでに入っているスキルを考慮する |
| **model choice** | Claude Code で依頼ごとに適切なモデルを割り当てる。チャットで選んだモデルを上回ることはない |
| **command guard** | 作業を失わせるコマンドを、同意があるまで止める |
| **short output** | テストやビルドの長い出力を短くする。エラーはそのまま残り、全文はファイルに保存される |
| **continuation** | チャットが止まった箇所を記録し、同じフォルダーの次のチャットで続けられるようにする |
| **backups** | Claude の設定を毎週ローカルに保存する |

依頼は日本語で書いてください。回答も日本語になります。コマンドはどの言語でも同じです：

| メッセージ | 効果 |
|---|---|
| `taskoutfit off briefs` / `taskoutfit on briefs` | コンポーネントを1つオフまたはオンにする |
| `taskoutfit off` / `taskoutfit off everywhere` | このチャット、またはすべてのチャットで taskoutfit を停止する |
| `taskoutfit 1: …` | レベルを0から4まで手動で指定する |
| `remember: …` | 以後のすべてのチャット用にルールを保存する |
| `continue the last chat` | このフォルダーの前のチャットが止まったところから続ける |
| `taskoutfit usage` | 最近の使用量をモデル別、プロジェクト別に表示する |
| `taskoutfit status` | モデルを呼び出さずに自己診断を行う |

## 既存の設定

taskoutfit は既存の設定と一緒に動作します。依頼に応じて CLAUDE.md、ルール、スキルを確認し、改善案を示します。変更はすべて全文で示され、承認後にのみ行われます。以前の版は保存され、元に戻せます。

ほかのプロジェクトから移行する場合は、よく知られた12のプロジェクトの対応表をご覧ください。 [SWITCHING](../SWITCHING.md)

## 対応状況

| プログラム | 状態 | モデル |
|---|---|---|
| Claude Code | **確認済み** | 依頼ごとに taskoutfit が選ぶ |
| Gemini CLI | **確認済み** | 簡単な質問を taskoutfit が Pro から Flash に移す（試験的） |
| OpenCode | **確認済み** | 簡単な質問を taskoutfit が同じ提供元の安価なモデルに移す（試験的） |
| GitHub Copilot CLI, Codex | **確認済み** | 選択したモデルのまま |
| VS Code, Cursor, Qwen Code, Google Antigravity, Factory Droid | 試験的 | 選択したモデルのまま |

**確認済み**：インストールし、プログラムに読み込まれることを確認済み。**試験的**：プログラムの公式文書に沿って作成したが、そのプログラムではまだ確認していない。プラグインによるモデルの変更を許可しないプログラムでは、この機能だけがありません。

## セキュリティとプライバシー

- サーバー、アカウント、テレメトリー、常駐サービスはありません
- パスワードやキーは求めません
- データはすべて手元のコンピューターに保存され、完全に削除できます

[SECURITY](../../SECURITY.md)

## 費用は？

taskoutfit は無料です。Opus を使う Claude Code のチャットでは、通常の依頼の使用量が taskoutfit なしの場合より45～61%少なくなりました。Sonnet が回答するためです。重要な依頼は、確認が続くため10～14%多くなりました。Sonnet のチャットでは、簡単な質問の使用量が82～88%少なくなりました。Haiku が回答するためです。それ以外の依頼は安くなりません。 [MEASUREMENTS](../MEASUREMENTS.md#cost-since-080)

## 更新と削除

| | Claude Code | その他のプログラム |
|---|---|---|
| 更新 | `claude plugin update taskoutfit@taskoutfit` | [PLUGINS](../PLUGINS.md) |
| 削除 | `remove taskoutfit completely`, `claude plugin uninstall taskoutfit@taskoutfit` | [PLUGINS](../PLUGINS.md) |

<sub>独立したプロジェクトであり、Anthropic およびほかのプログラムの開発元とは関係ありません。 [MIT](../../LICENSE)</sub>

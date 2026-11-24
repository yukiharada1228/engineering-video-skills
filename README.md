# Engineering Video Skills

日本語の技術講演12本から、設計・実装・改善の判断を助ける10個のAgent Skillsを整理するリポジトリ。独自に再構成した資料であり、登壇者による公式・監修済みのSkillsではありません。

**現在はDRAFTです。** 全12本の動画本体と日本語自動字幕を取得し、字幕を読み、各動画から抽出した代表的な映像を確認しました。ただし、音声付きで全編を連続視聴した状態ではありません。「全部しっかり見る」という依頼の条件は未達です。完了を装わず、この点を各Skillと確認記録に残しています。

動画の取得・字幕の機械処理と、人による音声・映像の全編確認を分けています。導入の検証が通っても内容確認が完了したことにはなりません。詳細は [確認記録](docs/REVIEW_STATUS.md)。

## 導入

このprivateリポジトリを読めるGitHubアカウントで認証して実行します。Python 3.11以降を使用します。動画やダウンロード用ツールはSkill導入に不要です。

```sh
gh repo clone yukiharada1228/engineering-video-skills
cd engineering-video-skills
python3 scripts/install.py --list
# draftであることを了承して全Skillを導入
python3 scripts/install.py --allow-drafts
```

既定の導入先は `$CODEX_HOME/skills`、未設定なら `~/.codex/skills`。既存の同名ディレクトリがあれば**全件の書込み前に停止**します。更新時も自動上書きしません。差分を確認し、既存版の退避や切替を行ってください。

必要なものだけを導入する例:

```sh
python3 scripts/install.py --allow-drafts --skill legacy-tdd --skill functional-domain-modeling
# Claude Code等、SKILL.md形式を読む別環境は導入先を指定
python3 scripts/install.py --allow-drafts --target ~/.claude/skills --skill legacy-tdd
```

他クライアントでの自動発見は、そのクライアントの仕様に従ってください。Skillフォルダは参照を含めて独立しており、リポジトリ全体を実行時に必要としません。

## Skill一覧

| Skill | 使う場面 | 主な出典 |
|---|---|---|
| [functional-domain-modeling](skills/functional-domain-modeling/SKILL.md) | TypeScript、状態別の型、Result、I/O境界 | 伊藤直也 3本 |
| [legacy-tdd](skills/legacy-tdd/SKILL.md) | テストのないコードへの足場、Extract/Sprout、TDD | 和田卓人 実録レガシー改善 |
| [quality-and-delivery](skills/quality-and-delivery/SKILL.md) | 納期、内部品質、自動化、学習の循環 | 和田卓人 質とスピード |
| [clean-architecture-boundaries](skills/clean-architecture-boundaries/SKILL.md) | API/DB未完成の先行開発、依存方向 | 成瀬允宣 クリーンアーキテクチャ |
| [event-storming-workshop](skills/event-storming-workshop/SKILL.md) | 業務イベント、判断、責務、境界の発見 | 成瀬允宣・福井厚 |
| [microservice-migration](skills/microservice-migration/SKILL.md) | 分割の判断、組織、段階移行 | 福井厚 |
| [sqs-lambda-processing](skills/sqs-lambda-processing/SKILL.md) | 非同期Consumer、冪等性、失敗処理 | 白石一乃 |
| [data-system-design](skills/data-system-design/SKILL.md) | データ量、整合性、技術選定 | りょうま DDIA紹介 |
| [database-performance-diagnosis](skills/database-performance-diagnosis/SKILL.md) | 計測、EXPLAIN、Index、資源制約 | りょうま・ひろ |
| [cors-diagnosis](skills/cors-diagnosis/SKILL.md) | Origin、OPTIONS、Headerの切り分け | りょうま CORS |

使用例: `$legacy-tdd このハンドラーにテストがありません。既存動作を保護して仕様変更したいです。`

元の分類を実際のタイトルで補正しています。伊藤さんの3本は関数型・型システム・GraphQLが中心、「質とスピード」はTDD手順の実演ではありません。DDIA紹介動画は書籍の網羅講義ではありません。

## 構成と拡張

```text
skills/<name>/SKILL.md           判断・実行手順
skills/<name>/references/       同梱する出典メモ
sources/videos.json             URL、取得タイトル、尺、元の指定
sources/notes/<video-id>.md      独自メモ、時刻リンク、限界
scripts/                        取得、追加、検証、導入
local/                          元動画・字幕・画像・取得ログ（Git対象外）
docs/                           確認状態と拡張手順
```

追加するときは [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。`python3 scripts/validate.py` はローカルとGitHub Actionsで実行できます。参照整合性、ID、時刻範囲、配布物への生メディア混入を検査します。

## 元資料と権利

動画・字幕・スライドは各権利者の資料です。GitHubには元動画、全文字幕、抽出画像を含めません。ローカルの `local/raw/<video-id>/` に保存します。配布するのは自作の手順・要点・出典リンクです。各Skillのreferenceにも出典を同梱し、切り出して導入しても追跡できるようにしています。

ソースごとの原資料は [sources/videos.json](sources/videos.json) と [sources/notes](sources/notes) から参照できます。

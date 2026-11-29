# システム統合・RSC Skillsの利用例

2026-11-29に追加した4動画から作成した3個のSkills。いずれもDRAFTで、字幕全文の確認範囲・公式資料による訂正は各Skillのreferencesに記録しています。

| Skill | 依頼例 |
|---|---|
| multibrand-system-integration | `$multibrand-system-integration 二つの予約サービスを共通基盤に統合します。IDと決済、ブランド別の体験を維持しながら統合の主体と依存方向を整理してください。` |
| react-server-component-boundaries | `$react-server-component-boundaries この画面のデータ取得、フォーム、Contextを確認し、Server/Clientの境界とブラウザ依存のimportを見直してください。` |
| next-cache-revalidation | `$next-cache-revalidation 保存後に一覧だけ古いままです。取得時のキャッシュ設定、タグ、更新処理、SWRを調べて原因を切り分けてください。` |

RSCとキャッシュの依頼には、利用しているReact・Next.jsの版、App Routerの構成、対象のコードを添えると判断しやすくなります。動画内のupdateTagへ第2引数で新値を渡す例は採用していません。即時失効と楽観的UI更新を分けて扱います。

## 新規3個だけを導入

認証済みのprivateリポジトリをcloneしたフォルダで実行します。

```sh
python3 scripts/install.py --allow-drafts \
  --skill multibrand-system-integration \
  --skill react-server-component-boundaries \
  --skill next-cache-revalidation
```

既定の保存先は`$CODEX_HOME/skills`、未設定なら`~/.codex/skills`です。同名の保存先が存在すれば、全件の書込み前に停止します。既存版の自動上書きはしません。導入後は次のターンから利用できます。

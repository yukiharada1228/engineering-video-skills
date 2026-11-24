# 検証記録

2026-11-24。以下は配布・導入の検証であり、全編視聴や実案件での有効性の検証とは別です。

- 12本すべてでffprobeにより音声・映像streamの存在を確認。
- 実ファイルの尺が取得メタデータと5秒以内で一致することを確認。SHA-256をローカルへ保存。
- `scripts/validate.py`: 10個のSkill、12個の出典。frontmatter、参照の存在、動画ID、時刻範囲、配布領域への元動画・字幕の混入を検査。
- skill-creator付属の`quick_validate.py`: 10個すべて成功。
- 導入テスト: draftを了承しなければ書込みなしで停止、10個の一括導入、legacy-tddのみの個別導入に成功。
- 同じ場所への再導入は停止し、導入済みの全ファイルのSHA-256が変わらないことを確認。
- 追加スクリプトを一時リポジトリで実行。pendingの出典を追加し、重複した追加はファイルを変えずに拒否することを確認。
- Pythonの構文検査に成功。

残る内容確認は [REVIEW_STATUS.md](REVIEW_STATUS.md)。未実施の音声付き全編視聴を、この検証結果で置き換えません。

GitHub作成後の追加確認:

- privateの公開範囲をAPIで確認。
- GitHubから一時ディレクトリへ新規cloneし、動画や研究用仮想環境がない状態でvalidationと10個の導入に成功。
- [GitHub Actionsの初回実行](https://github.com/yukiharada1228/engineering-video-skills/actions/runs/45359104636) は、アカウントの支払い失敗またはspending limitを理由にジョブ開始前に停止。stepsは未実行であり、コードの検証成功・失敗を示すものではない。課金設定の変更は行っていない。

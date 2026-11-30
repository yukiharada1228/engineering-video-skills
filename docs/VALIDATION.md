# 検証記録

## 2026-11-25 追加分

GRU〜word2vec導入まで追加し、追加動画の字幕全文精読は33/161本、配布Skillは計23個。全23個でquick_validate、出典・参照・配布検証、既存2テスト、一時ディレクトリへの全件導入が成功した。動画本体と字幕は161/161取得済み。全編音声視聴・全数式の画像照合・実案件での挙動検証は完了条件として達成したものではない。未確認の後続動画をSkillの根拠には含めていない。


- 11再生リスト、延べ196件が161個の一意な動画IDへ参照され、複数リストへの所属が残ることを確認。
- 先頭の11本と先行したベイズ第1回の字幕全文を精読し、追加7個のSkillに出典メモを同梱。全161本の確認完了ではない。
- 重複登録で確認状態が消えず、再実行で変化しないことをテスト。素材取得が精読済み・全編視聴の状態を変更しないことをテスト。
- `validate.py`: 17個のSkill、173個の出典の参照、時刻、リスト所属、生素材除外を検証。
- skill-creatorの`quick_validate.py`: 17個すべて成功。
- 一時ディレクトリへ17個を導入し、再実行が拒否されて既存ファイルのハッシュが変わらないことを確認。
- 元の10個のローカル導入先は上書きしていない。

同日追加: Deep Learning冒頭7本を字幕全文で精読し、2個のSkillを追加。合計19個のSkillについて同じ配布・導入検証を再実行した。追加分19本の精読完了と、全161本の精読完了を区別する。

その後、RNNの導入2本を精読して系列タスクのSkillを追加。合計20個のSkillについて検証と一時ディレクトリへの導入を再確認した。全161本中の精読は21本。

取得進捗は[数学シリーズ記録](AICIA_PLAYLISTS.md)の生成時点の値。GitHub Actionsの課金側の制限が解消されたとは確認していないため、ローカル検証と区別する。

## 前回の検証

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

## 2026-11-27 新規4本

全27個のquick_validate、177出典の参照・タイムコード・配布内容の検証、既存の2テスト、一時ディレクトリへの全27個の導入が成功。通常のSkills保存先への再導入はしていない。

内容は4本の字幕全文を読み、出典別に確認範囲を保存した。レビュー時に、SQLの文脈依存の例外、DASTの未完了・未判定、性能調査のローカル実験と本番修正の違い、AIレビューの合意と正しさの違いを点検した。性能の定義とZAPのscopeは公式資料とも照合した。これは実案件のSQL・スキャナー・性能計測・自律レビューの実行検証ではない。Skillの実用上の有効性はDRAFTとして未確定。

## 2026-11-29 新規4本

字幕全文を精読した4本から3個を追加し、計30 Skills・181出典。全30個のquick_validate、出典・参照・配布内容の検証、既存2テスト、一時フォルダへの全件導入が成功した。GitHub Markdown APIでREADMEが1テーブル・見出しを含む31行になることを確認した。

React/Next.js/SWRの一次資料と実行境界・キャッシュAPIを照合。キャッシュ動画159秒と167秒の画像も確認し、updateTagへ新値を渡す例を不採用とした。これらは講義の内容確認と配布検証であり、紹介コードの実行や対象システムの移行検証ではない。今回の3個はローカルSkills保存先には導入していない。

## 2026-11-30 イベントソーシング

31 Skills・182出典の配布・参照検証と既存2テスト、新規Skillのquick_validate、一時フォルダへの参照資料込み導入が成功。GitHub Markdown APIでREADMEが1テーブル・見出しを含む32行となることを確認した。講義の字幕全文を精読し、イベントソーシングの適用限界、Cosmos DBのbatchと並行制御は公式資料とも照合。サンプルの実行・障害試験・音声付き全編視聴は未実施。

## 2026-11-30 学習体験Skill追加

32 Skills・183 sourcesの参照と配布物検査、追加Skillのquick_validate、既存unittest 2件が成功。GitHub Markdown APIでREADMEが1表・33行として描画されることを確認。追加Skillの一時ディレクトリへの導入が成功。教育効果や実案件でのSkill動作の検証は未実施。

## 2026-11-30 プレゼンSkillへの修正

旧学習体験Skillを削除し、presentation-story-rehearsalに置換。32 Skills・183 sourcesの参照検査、新Skillのquick_validate、既存unittest 2件が成功。GitHub Markdown APIでREADMEは1表・33行。字幕を再読して構成と質疑を照合。実演・同期の測定は未実施。

## 2026-11-30 npx skills導入

skills CLI 1.9.1でGitHubのprivateリポジトリを直接指定し、`--list`で32個の検出を確認。一時プロジェクトで `npx --yes skills add yukiharada1228/engineering-video-skills --skill '*' --agent codex --copy --yes` が終了コード0。導入された全32 Skillsのファイルと同梱参照がリポジトリとバイト単位で一致することを確認。既存のユーザー領域は変更していない。READMEへ導入・認証・選択・スコープの手順を追加。

## 2026-11-30 AIcia第22〜24回

34 Skills・183 sourcesの参照・時刻・配布物検査が成功。新規2 Skillsのquick_validateと既存unittest 2件が成功。word2vecの内積関係が全方向の差分一致を保証しないこと、doc2vecの未知文書推定とPV方式、Attentionの対象と評価条件を確認。モデル実行や実案件の動作確認は未実施。

## 2026-11-30 第25〜27回のSkill追加

37 Skills・183 sourcesの参照・時刻・配布物検査、新規3 Skillsのquick_validate、既存unittest 2件、diffチェックが成功。全文を精読し、実装未検証の範囲を明記。ファイル検査の成功はモデル性能の実証ではない。

## 2026-11-30 第28〜31回

40 Skills・183 sourcesの参照検査、新規3 Skillsのquick_validate、既存unittest 2件、diffチェックが成功。READMEの一覧表はGitHub Markdown APIで1表・41行を確認。これらはファイルの検査であり、学習・生成の実行検証ではない。

## 2026-11-30 BERT・GPT-2・XLNet

43 Skills・183 sourcesの参照検査、新規3 Skillsのquick_validate、既存unittest 2件、diffチェックが成功。GitHub Markdown APIでREADMEの一覧は1表・44行を確認。モデルや著者コードの実行検証は未実施であり、ファイル検査と区別する。

## 2026-11-30 RoBERTa・ALBERT

45 Skills・183 sourcesの参照検査、新規2 Skillsのquick_validate、既存unittest 2件、diffチェックが成功。READMEはGitHub Markdown APIで1表・46行を確認。モデルの学習・推論実験は未実施。

## 2026-11-30 T5・Scaling Law

47 Skills・183 sourcesの参照検査、新規2 Skillsのquick_validate、既存unittest 2件、diffチェックが成功。READMEはGitHub Markdown APIで1表・48行を確認。原論文と照合したが、モデルの学習・推論実験やスケーリング曲線の再現実験は未実施。

## 2026-11-30 GPT-3シリーズ

50 Skills・183 sourcesの参照検査、新規3 Skillsのquick_validate、既存unittest 2件、diffチェックが成功。READMEはGitHub Markdown APIで1表・51行を確認。字幕全文と原論文を参照したが、モデルの生成・学習実験や速度・電力量測定は未実施。

## 2026-11-30 数量化理論の数理編冒頭3本

52 Skills・183 sourcesの参照検査、新規2 Skillsのquick_validate、既存unittest 2件、diffチェックが成功。READMEはGitHub Markdown APIで1表・53行を確認。NumPyの小例で群内/群間分散分解、白色化を経由した一般化固有方程式の残差・V正規化・固有値と分散比の一致、Wが特異でも解けることを検算した。ローカルにSciPyがなくSciPy呼出し自体の実行検証は未実施。著者コード・実データの分析は未実施。

## 2026-11-30 数量化II類の対角化・球面化

52 Skills・183 sourcesの参照検査、更新Skillのquick_validate、既存unittest 2件、diffチェックが成功。READMEはGitHub Markdown APIで1表・53行。NumPyで非対角の正定値Vと半正定値Wを構成し、Cの対称性、V⁻¹Wの非対称性、固有値の一致、得点復元、V直交性、元の目的値と制約の一致、100個の単位方向で最大値を超えないことを検算した。実データや著者コードの検証ではない。

## 2026-11-30 数量化III類の数理4本

53 Skills・183 sourcesの参照検査、新規Skillのquick_validate、既存unittest 2件、diffチェックが成功。READMEはGitHub Markdown APIで1表・54行。NumPyの選好表3例でSVD再構成、周辺重み付き平均0・分散1・直交性、相関=特異値、往復行列の固有値=特異値の二乗を確認した。rank不足で非連結な表では非自明な相関1が残り、全成分1の表では正の非自明な軸がないことも検算。実データ・著者コードの検証ではない。

## 2026-11-30 数量化IV類・ベイズ統計第2〜3回

55 Skills・183 sourcesの参照検査、新規2 Skillsのquick_validate、既存unittest 2件、diffチェックが成功。READMEはGitHub Markdown APIで1表・56行。manifestで数量化理論全14本の精読状態と全体67本を照合した。NumPyで非対称Sの二重和と二次形式、平均0の固有軸、非連結と負重みの例を検算。Beta密度の数値積分で正規化・平均・分散・MAPを確認し、事前を変えると例の順位が反転すること、Dirichlet要約の正規化を検算した。実データ分析・著者コード実行は未実施。

## 2026-11-30 ベイズ統計第4〜6回

56 Skills・183 sourcesの参照検査、新規1件と更新1件のquick_validate、既存unittest 2件、diffチェックが成功。READMEはGitHub Markdown APIで1表・57行。manifestでベイズ6本の精読と全体70本を確認した。NumPyの30万個体の生成例で潜在率SD約0.05003、100試行の観測率SD約0.07053となり、全分散の公式と一致。数値積分でBeta-binomialの周辺尤度、正規化事後と平均、MAPの擬似カウント式を検算した。MCMC・著者コード・実データ分析は未実施。

## 2026-11-30 自然言語処理の未確認4本

58 Skills・183 sourcesの参照検査、追加2件のquick_validate、既存unittest 2件、diffチェックが成功。READMEはGitHub Markdown APIで1表・59行。manifestでNLP全所属の精読と全体74本を確認。概念式のBM25の飽和・長さ・b=0・k1=0を検算した。隔離したuv環境のSacreBLEU 2.6.0、tok:none・smooth:none・eff:noで、複数参照のn-gram別クリップ、反復語、参照長の同距離時の短い方の採用、空出力を確認。corpus BLEU約73.4889と文単位平均50の差を独立計算と照合。検索クラスタ・実データの品質・翻訳モデル学習は未検証。

## 2026-11-30 確率微分方程式第1〜2回

59 Skills・183 sourcesの参照検査、追加Skillのquick_validate、既存unittest 2件、diffチェックが成功。READMEはGitHub Markdown APIで1表・60行、manifest精読数76本を確認。NumPyの1.5万軌道・512刻みで標準Brownianの終端平均/分散をMonte Carlo誤差内で確認し、二次変分の平均二乗誤差は64刻み約0.03117、512刻み約0.00384。幾何ブラウン運動の厳密解と同じ増分を使うEuler近似の終端平均絶対誤差は16/64/256刻みで約0.07483/0.03800/0.01912。対数モーメントと粗いEulerが負になり得る例も検算した。これは生成データの小例で、収束の証明や実データのモデル適合ではない。著者コードは未実行。

## 2026-11-30 伊藤積分・伊藤の公式

60 Skills・183 sourcesの参照検査、追加Skillのquick_validate、既存unittest 2件、diffチェックが成功。READMEはGitHub Markdown APIで1表・61行、manifest精読数78本を確認。NumPyの2万軌道で左端和=(B_T²−二乗増分和)/2、端点平均の和=B_T²/2、右端和と左端和の差=二乗増分和を確認。∫B dBの極限式への平均二乗誤差は16/64/256/512刻みで約0.03122/0.00774/0.00194/0.00097。h=x³の伊藤公式の離散検算も刻みを細かくすると誤差が減った。平均0・二次モーメントとlog/expのdriftの戻しも検算。数値実験は理論の証明・著者コードの検証ではない。

## 2026-11-30 ブラック＝ショールズのモデルと解

61 Skills・183 sourcesの参照検査、追加Skillのquick_validate、既存unittest 2件、diffチェックが成功。GitHub Markdown APIでREADMEは1表・62行、manifest精読数80/161本、2本のnotesとSkill同梱referencesの一致を確認。標準ライブラリの独自計算で、S・r（負金利を含む）・σ・期間の54条件の価格上下限とput-call parityを検算。相対差分刻み0.002/0.001/0.0005のPDE残差最大値は約0.00052469/0.00013118/0.00003280。満期・ゼロボラティリティへの極限、基準例C(100,100,0.05,0.2,1)=10.4505835722、熱方程式変換の指数関数例も確認した。無配当でもr=−0.1、S=200、K=100、σ=0.01では期間0.5から1への延長で約94.8729から89.4829となる反例を検算。数値計算は一般の定理の証明・著者コード・市場適合性の検証ではない。

## 2026-11-30 伊藤積分の分布と経路依存

61 Skills・183 sourcesの参照検査、更新Skillのquick_validate、既存unittest 2件、diffチェックが成功。READMEはGitHub Markdown APIで1表・62行。manifestでAIcia 83/161本、確率微分方程式9/9本、今回3本の字幕ハッシュとnotes/referenceの一致を確認した。独自NumPy計算（seed 20261130、3万軌道、T=1.4、512刻み）では時間積分の分散0.90830（理論極限0.91467）、ブラウン橋の時間積分の分散0.22591（理論0.22867）、橋の積分と終点の標本相関−0.00123だった。J=(B_T²−T)/2の平均約0.0000364、分散0.98100（理論0.98）、負値率0.6811（理論0.682689）を検算。∫B²dB=B_T³/3−∫Bdtへの左端和の平均二乗誤差は16/64/256/512刻みで約0.17665/0.04344/0.01056/0.00542。有限左端和の増分への並べ替えは機械精度内で一致。GBMの平均・中央値・初期値超過確率の式も検算した。確率分布や独立性の一般的証明・著者コード・実データ検証ではない。

## 2026-11-30 漸化式と固有基底

62 Skills・183 sourcesの参照検査、追加Skillのquick_validate、既存unittest 2件、diffチェックが成功。GitHub Markdown APIでREADMEは1表・63行。manifestのAIcia精読数85/161本、今回2本の字幕ハッシュとnotes/referenceの一致を確認した。動画の3階漸化式を独自に整数で反復し、5種類の初期値×20項で行列累乗と固有基底による一般項を比較。最大相対差は約3.55×10⁻¹⁵だった。Av=λv、Vandermondeの行列式2、重根の(n+1)2^n、共役根による周期列、零根に対応する初期状態も検算した。一般の数値安定性・著者コード・時系列データへの推定や予測の検証ではない。

## 2026-11-30 ARMA・Granger・VARの応答

65 Skills・183 sourcesの参照検査、新規3 Skillsのquick_validate、既存unittest 2件、diffチェックが成功。GitHub Markdown APIでREADMEは1表・66行。manifestでAIcia 88/161本、時系列分析5/5本、今回3本の字幕ハッシュとnotes/referenceの一致を確認した。隔離uv環境のstatsmodels 0.14.6・NumPy 2.5.5・SciPy 1.18.1で独自合成データを検算。ARMA(1,1)の応答1/1.3/1.04/0.832をライブラリと直接反復で照合し、同じ未来の誤差に対するショックの差、AR根とMA可逆性を確認。VAR(2)のMA再帰と直接伝播が一致。Choleskyの順序変更で影響行列が変わり、GIRFは並べ替え後にラベルを戻すと一致し、先頭変数の直交IRFとの一致も確認した。既知の一方向VARでGrangerのp値は順方向約2.24e-277・逆方向約0.6524。独自SSR F=1441.7117121893は二変量ライブラリ結果と一致。共通要因の例では、省略した二変量のp値約1.62e-116に対し、要因を含めると約0.3543となった。単一seedの合成例であり、検定の誤検出率・検出力一般、著者コード、実データの因果効果は検証していない。ECB資料は該当ページを画像でも確認し、式(17)の伝播行列の欠落と思われる点を出典ノートに記録、GIRFは条件付き期待値の定義とVAR再帰から導出した。

# Artwork × AI Survey

作品の理解を担う AI と、鑑賞・学習・学芸実務を支援する AI を、同じ研究目的と評価の観点から整理した分野横断 Survey の作業版です。

## 読む・編集する

- [配布版の検証](docs/release_verification.md) — 版ごとのページ数とビルド結果
- [長編 PDF](artifacts/Artwork_AI_Long_Survey.pdf) — 当初の 5 部 12 節を収録した単段の読書版
- [ARR レイアウト長編 PDF](artifacts/Artwork_AI_ARR_Survey.pdf) — ACL review スタイルの二段組
- [Overleaf 用 ZIP](artifacts/Artwork_AI_Overleaf.zip) — `main.tex` が ARR 二段組、`long.tex` が単段です。Overleaf のコンパイラは pdfLaTeX を選択してください
- [ARR 投稿原稿案](artifacts/Artwork_AI_ARR_Submission.pdf) と [独立した Overleaf 用 ZIP](artifacts/Artwork_AI_ARR_Submission_Overleaf.zip) — 研究上の中心的な比較を絞った別原稿です。投稿前の著者確認が必要です

公開リポジトリと長編には所属を推測できる情報が含まれます。投稿原稿案の ZIP は分離しています。匿名性、対象会議の規定、引用、研究内容を投稿前に再確認してください。[ARR の公式書式案内](https://aclrollingreview.org/help#what-are-the-formatting-rules)

## 根拠と調査記録

- [文献候補の索引](data/evidence_atlas.csv) と [候補リンク](data/candidate_source_links.csv) — 原記録、同定状況、作品・研究領域への経路
- [要旨ベースの整理](data/coded_abstract_evidence.csv) と [節別の読書リスト](docs/coded-reading-lists/) — 課題、入出力、評価、要旨から読み取れる結果と限界
- [本文の書誌照合](data/source_metadata_checks.csv) と [主張と出典の対応](data/claim_ledger.csv) — 書誌と内容の確認を区別しています
- [追加の出典確認](data/) と [節別の出典メモ](docs/evidence/) — 個別の参照箇所、利用できた本文の範囲、保留理由
- [調査の品質と未完了事項](docs/quality_report.md) · [判断記録](docs/decision_log.md) · [再現手順](docs/reproduction.md)
- [調査フォルダ案内](00_Project/README.md) — 当初の 00〜09 の構成に対応する入口
- [12 節の案内](docs/section_guide.md) · [研究担当と分類の対応](docs/workstream_crosswalk.md)

候補には重複版、周辺領域、未同定の記録が含まれます。候補575群のうち、索引要旨351群と追加の一次資料要旨24群を暫定整理し、本文には192件を引用しました。候補数、索引で照合できた数、要旨を整理した数、本文に引用した数はそれぞれ異なります。全候補の全文を確認したという意味ではありません。詳細と制約は品質報告を参照してください。

## 原稿と再現

原稿は `manuscript/` にあります。ローカルではそのフォルダで `latexmk -pdf main.tex` または `latexmk -pdf long.tex` を実行できます。投稿原稿案は `latexmk -pdf submission.tex` です。書誌・表・索引の更新手順は [再現手順](docs/reproduction.md) を参照してください。

誤りを報告する際は DOI または出版社 URL、該当箇所、確認できた資料の範囲を添えてください。第三者の論文・画像の権利は各権利者に帰属します。

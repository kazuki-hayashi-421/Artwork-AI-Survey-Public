# 再現手順

## 原稿

`manuscript/main.tex` は ACL review スタイルの長編、`manuscript/long.tex` は単段長編、`manuscript/submission.tex` は独立した ARR 投稿原稿案です。Overleaf では pdfLaTeX を指定します。ローカルで TeX Live と latexmk を使用する場合は `manuscript/` に移動し、`latexmk -pdf main.tex` などを実行します。

## 記録と表

リポジトリのルートで次を順に実行すると、保存済みの調査記録から本文の書誌、対応表と集計表を更新します。生成済みファイルは上書きされます。

```sh
python3 tools/import_primary_recovery.py
python3 tools/import_linked_pdf_review.py
python3 tools/assemble_manuscript.py
python3 tools/map_citations.py
python3 tools/build_evidence_atlas.py
python3 tools/render_coded_reading_lists.py
python3 tools/build_candidate_bibliography.py
python3 tools/map_candidate_titles.py
python3 tools/render_coded_analysis.py
python3 tools/render_vector_figures.py
python3 tools/render_signal_figure.py
python3 tools/render_gold_figure.py
python3 tools/verify_source_metadata.py
python3 tools/audit_venue_versions.py
python3 tools/build_source_evidence_register.py
python3 tools/build_claim_ledger.py
python3 tools/validate_project.py
```

図の再生成には Python の `reportlab` が必要です。生成済みの PDF 図を使う場合はこの手順を省略できます。

最後のコマンドは保存済みの成功応答を再利用します。新規または変更された書誌の照合にはネットワークが必要です。全件再取得の `--refresh` は外部サービスの制限を受け、結果が変わることがあります。検索用スクリプトは探索時の記録であり、実行すると検索結果を更新します。再分析には元の検索日と保存済み CSV を使ってください。

## 何を検証するか

`validate_project.py` は引用キー、DOI 重複、参照ラベルなどの構造を確認します。`verify_source_metadata.py` は登録機関や出版社の書誌と本文書誌を比較します。文字列一致は版の確定や主張の正しさを保証しません。`data/claim_ledger.csv` は主張と文献の対応表です。内容の確認記録は `review/claim_checks/` と `docs/evidence/` にあり、未確認の主張もあります。

ZIP と PDF は `tools/package_release.py` にコンパイル済み PDF を渡して作成します。作業版の PDF と ZIP の照合値は `artifacts/SHA256SUMS` にあります。

## 追加の一次資料確認

一次ページとリンク先PDFの追加取得ログは `data/primary_page_recovery.csv` と `data/linked_pdf_recovery.csv` です。取得を再実行する場合は、各サービスの利用条件とアクセス制限を確認してください。要旨の原文は配布せず、要約と確認範囲を `review/coded/` に保存しています。

# 配布版の検証

2027年1月1日 JST の作業版です。

| 版 | PDFの物理ページ | コンパイル |
|---|---:|---|
| [単段長編](../artifacts/Artwork_AI_Long_Survey.pdf) | 116 | Tectonic |
| [ACL二段組長編](../artifacts/Artwork_AI_ARR_Survey.pdf) | 101 | Tectonic |
| [ARR投稿原稿案](../artifacts/Artwork_AI_ARR_Submission.pdf) | 8 | Tectonic |

長編はARRの本文ページ上限を超えます。投稿原稿案は本文6ページと制限事項・参考文献2ページです。組版環境によりページ数は変わり得ます。

[長編用ZIP](../artifacts/Artwork_AI_Overleaf.zip) と [投稿原稿案用ZIP](../artifacts/Artwork_AI_ARR_Submission_Overleaf.zip) を別々に展開し、`main.tex` と `submission.tex` のコンパイルを確認しました。PDFとZIPの照合値は [SHA256SUMS](../artifacts/SHA256SUMS) にあります。

引用キー、入力ファイル、図表参照と重複DOIの構造検証に問題は検出されませんでした。追加した図表と該当ページを描画して確認しました。TectonicはXeTeX系のため、inputenc無視の警告が出ます。pdfLaTeXの実行環境では未検証です。OverleafではpdfLaTeXを選択し、対象のmain fileを指定してください。

組版の成功は研究内容の正しさや投稿の採否を保証しません。原典の全文照合、独立した選別、匿名性と投稿規定の最終確認が残っています。

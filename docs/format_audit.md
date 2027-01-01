# Format audit

Checked on 1 January 2027 JST. The local `acl.sty` and `acl_natbib.bst` match the files retrieved from the [official ACL style repository](https://github.com/acl-org/acl-style-files). The files are unchanged.

| File | SHA-256 |
|---|---|
| acl.sty | 19dfeddc2c0e448f3926a0bef048a9db3f3611b46265b760caabd7ada4f361de |
| acl_natbib.bst | 6fbb306202290f4b68e74ac1460a8b27398500cb6dfeb4492e74c457eae7cd1e |

The long ARR-layout edition is a reading copy and exceeds the [ARR content limit](https://aclrollingreview.org/help). The separate submission draft uses the same style with a shorter scope. The single-column edition follows the requested A4 reading format.

The builds used Tectonic's XeTeX engine. Source files avoid `fontspec` and are intended for pdfLaTeX in Overleaf. Native pdfLaTeX has not been tested locally. Review the final source and venue instructions before submitting.

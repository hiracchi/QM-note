# QM-note

量子化学のノート(私家版)

[Sphinx](https://www.sphinx-doc.org/) で HTML 版と PDF 版を生成し、GitHub Pages で公開しています。
本文は reStructuredText (`.rst`) と Markdown (`.md`, [MyST](https://myst-parser.readthedocs.io/)) のどちらでも書けます。

## 必要なもの

- [mise](https://mise.jdx.dev/): Python・uv・pandoc を管理します
- Graphviz: フローチャートの描画に使います (`brew install graphviz`)
- Docker ([OrbStack](https://orbstack.dev/) など): PDF 版のビルドにのみ必要です。
  TeX Live は Docker イメージ (`mise.toml` の `TEXLIVE_IMAGE`) を使うので、ローカルへのインストールは不要です

## 使い方

初めて環境を作るときは、次の順に実行します。

```sh
mise install      # mise.toml で指定したツール (Python・uv・pandoc) を入れる
mise run setup    # Python の依存パッケージを入れる (.venv を作成)
```

よく使うタスクは次のとおりです。

| コマンド | 内容 | 出力 |
|---|---|---|
| `mise run serve` | ライブリロード付きでプレビューする | http://127.0.0.1:8001 |
| `mise run html` | HTML をビルドする | `build/html/`、警告は `build/warnings-html.log` |
| `mise run latex` | PDF の元になる LaTeX ソースを作る | `build/latex/`、警告は `build/warnings-latex.log` |
| `mise run pdf` | Docker の TeX Live で PDF をビルドする（`latex` を先に実行） | `build/latex/QM-note.pdf`、出力は `build/pdf.log` |
| `mise run site` | HTML と PDF を作り、PDF を HTML 版に同梱する | `build/html/` 一式（公開用） |
| `mise run clean` | `build/` を削除する | — |

`mise tasks` で一覧を表示できます。

### ビルドログ

- 警告（引用の重複や未参照など）は、`html` と `latex` の実行のたびに `build/warnings-*.log` に書き出されます。キャッシュを使わずに毎回フルビルドするためです（`-E`）。
- PDF の出力（LaTeX のエラーなど）は `build/pdf.log` に保存されます。コンテナが失敗すると `mise run pdf` も失敗します。
- LaTeX の詳しいログは `build/latex/QM-note.log` にあります。

`build/` は Git の管理対象外です。

### PDF のビルドについて

TeX Live は Docker イメージ（`mise.toml` の `TEXLIVE_IMAGE`、初期値は `texlive/texlive:latest`）で実行します。初回は数 GB のダウンロードがあります。

## 公開

`main` ブランチに push すると、GitHub Actions (`.github/workflows/pages.yml`) が HTML 版と PDF 版をビルドし、GitHub Pages に公開します。
初回のみ、リポジトリの Settings → Pages → Source で「GitHub Actions」を選択してください。

`main` 以外のブランチに push した場合は、ビルドだけを行い公開はしません。PDF のビルドが通るかをローカルに TeX を入れずに確認できます。
ビルドに失敗すると、ログ (`build/*.log`、`build/latex/QM-note.log`) が artifact として 7 日間保存されます。

```sh
gh run download <run-id> -n build-logs
```

## Markdown で書く

部ごとのディレクトリに `.md` ファイルを置くと、`.rst` と同様にファイル名順で目次へ取り込まれます。

| 部 | ディレクトリ |
|---|---|
| UNIX/Linux入門 | `source/unix/` |
| 量子化学の基礎 | `source/qm_basics/` |
| SCF計算の数値計算法 | `source/qm_scf/` |
| 解析 | `source/qm_analysis/` |
| さまざまな計算手法 | `source/qm_methods/` |
| 生命科学とデータ科学 | `source/bio_data/` |
| 量子コンピュータ | `source/QC/` |
| 付録 | `source/appendix/` |

ファイル名の番号は部の中の章番号と一致させます。章を挿入したら後ろのファイルの番号を付け直します。
`draft_` で始まるファイルは公開しません。

````md
# 見出し

インライン数式 $E = mc^2$、ディスプレイ数式:

$$
\hat{H}\Psi = E\Psi
$$ (eq-schrodinger)

```{note}
ディレクティブはこのように書きます。
```
````

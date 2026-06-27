# iwanami-paradigm-map

## プロジェクトの目的

岩波書店の書籍を対象に、人類の思考体系とパラダイムの変遷を可視化するためのデータベース型プロジェクトです。単なる読書リストではなく、分野・歴史フェーズ・パラダイム・問い・影響関係を体系化し、Mermaid・CSV・HTML・ネットワーク図へ出力できる設計を目指します。

## 目標対象

- 最初は `岩波新書` を中心に扱う
- 後から `岩波文庫` / `岩波現代文庫` / `岩波ジュニア新書` を拡張可能に設計する

## ディレクトリ構成

- `config/` : 分類ルールやフェーズ定義の YAML
- `data/raw/` : 入力用 CSV
- `data/processed/` : 正規化・分類済み CSV
- `data/exports/` : ネットワーク図、マトリクスエクスポート
- `outputs/` : Mermaid、HTML、レポート出力
- `src/` : コード本体
- `tests/` : pytest

## インストール

```bash
pip install -r requirements.txt
```

## 実行方法

```bash
python -m src.cli init-sample
python -m src.cli classify
python -m src.cli build-edges
python -m src.cli export-mermaid
python -m src.cli export-matrix
python -m src.cli validate
python -m src.cli all
```

## CSVスキーマ

### books_master.csv
- id
- series
- edition
- number
- title
- subtitle
- author
- translator_or_editor
- publication_year
- original_publication_year
- catalog_genre
- description
- source_url
- status
- notes

### books_classified.csv
- id
- title
- author
- series
- edition
- publication_year
- primary_field
- secondary_field
- cross_field
- field_reason
- historical_phase
- topic_start_year
- topic_end_year
- era_reason
- paradigm_cluster
- confidence_1_5
- notes

### book_interpretations.csv
- id
- title
- core_question
- historical_background
- author_core_concern
- why_needed
- paradigm_before
- paradigm_shift
- paradigm_after
- influence_keywords
- influenced_by
- influenced
- reading_role
- reading_priority
- priority_reason
- difficulty_1_5
- recommended_before
- recommended_after
- confidence_1_5
- notes

### paradigm_edges.csv
- edge_id
- source_id
- target_id
- relation_type
- relation_label
- relation_reason
- field
- historical_phase
- weight_1_5
- confidence_1_5
- notes

## 分類ルール

`config/taxonomy.yml` に、分野判定のキーワードルールを格納しています。書名・説明・ジャンルを対象にルールベースで判定します。

## 読書優先度の考え方

- S：パラダイム転換の中核
- A：主要な橋渡し・批判・発展
- B：特定領域の理解に重要
- C：背景・事例・補助線

分類は仮の判定であり、根拠が弱い場合は `notes` に「仮分類」と記載します。

## Mermaid出力方法

`python -m src.cli export-mermaid` で `outputs/mermaid/sample_paradigm_map.mmd` を生成します。

## Gephi / Kumuへの展開

- `data/exports/paradigm_network_nodes.csv`
- `data/exports/paradigm_network_edges.csv`
- `data/exports/reading_roadmap.csv`

これらの CSV を Gephi / Kumu に読み込み、ノード / エッジ形式で可視化できます。

## 注意事項

- 書誌情報や著者名、刊行年は捏造しません。
- 不明な情報は空欄または `unknown` にします。
- 分類は仮であり、読書しながら更新してください。

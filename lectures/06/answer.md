# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：
    - 通常のエージェント（app.agent）
        - `search_materials`
        - `make_quiz`
        - `save_learning_log`
    - MCPを利用したエージェント（app.mcp_agent）
        - `glossary_search_glossary`

- STEP 2 の [tool call]：
    - `glossary_search_glossary({'query': '3レベル'})`

- STEP 3 の [tool call]：
    - `fetch_fetch({'url': 'https://modelcontextprotocol.io/'})`

- STEP 4 の [tool call]：
    - 1回目：`aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要'})`
    - 2回目：`aws_aws___search_documentation({'search_phrase': 'Using versioning S3 developer guide'})`

- 気づき・疑問：
    - MCPを利用することで、エージェント側に個々のツールを直接実装することなく、MCPサーバーの設定を追加することで利用可能なツールを拡張できることを確認した。
    - ローカルで起動するMCPサーバーだけでなく、URLを指定してリモートのMCPサーバーにも接続できることを学んだ。
    - 複数のMCPサーバーを接続した場合でも、LLMが質問内容と各ツールの説明に基づき、適切なツールを選択して実行することを確認した。
    - STEP 4では、LLMが検索キーワードを変更してツールを再実行しており、ツールの実行結果に応じて次の行動を決定するエージェントの仕組みを確認できた。
    - 利用可能なMCPツールが増えることで、ツール選択の精度や入力トークン数、処理時間、利用コストにどの程度影響が生じるのか疑問に感じた。


## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎 / 実装 / 発展
- やったこと：
- 結果：
- 気づき・疑問：

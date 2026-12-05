# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：
  `Plan: 36 to add, 0 to change, 0 to destroy.`

- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
  # aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }
```

- STEP 4 の apply の最後の行：
  `Apply complete! Resources: 36 added, 0 changed, 0 destroyed.`

- STEP 4 の `cloudfront_distribution_id`：
  `E1GNGIE8OR2YJH`

- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：
  `HTTP/2 401`

- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-05T09:36:12.550000+00:00 2026/12/05/[$LATEST]51a2dcc50ab04d46a67dbc8cac92f127 Using model: us.amazon.nova-lite-v1:0
2026-12-05T09:36:13.274000+00:00 2026/12/05/[$LATEST]51a2dcc50ab04d46a67dbc8cac92f127 Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！今日はどんなことをお手伝いできるでしょうか？質問や話したいことがあれば、どうぞお気軽にお話しください。楽しい時間を過ごしましょう！"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 2, "outputTokens": 38, "totalTokens": 40, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-05T09:36:13.291000+00:00 2026/12/05/[$LATEST]51a2dcc50ab04d46a67dbc8cac92f127 REPORT RequestId: 65ce4b32-da3c-492b-b4f4-e596a4e70fec    Duration: 2534.94 ms    Billed Duration: 2885 ms Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 349.20 ms
```

- 気づき・疑問：
  - Terraformを利用することで、S3、CloudFront、Cognito、API Gateway、Lambda、IAM、CloudWatch Logsなど、複数のAWSリソースを一括して構築できることを確認した。
  - planによって作成対象や設定値、権限を事前に確認でき、applyでは計画どおり36個のリソースが作成された。IaCによってインフラ構築の再現性と安全性を高められることを理解した。
  - applyのログから、リソース間の依存関係に応じて作成順序が制御され、独立したリソースについては並列に作成されることが分かった。
  - Lambdaの実行環境や使用するLLM、タイムアウトなどもTerraformで管理できることを確認した。
  - 今後、設定やソースコードの一部を変更した際に、どのリソースに変更が生じ、どのように再デプロイされるのかを確認したい。


## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：実装

- やったこと：
  - Terraformを用いてAWS上にチャットアプリをデプロイした。
  - アプリの動作、認証による公開範囲、
    AWSリソースの構成を確認した。
  - Lambdaの実行ログとBedrockの料金をもとに、
    月額推論費用を試算した。

- 基礎の記録（動作・公開範囲・構成・月額試算）：

  ### 動作

  - 実行時刻：
  - 使用モデル：us.amazon.nova-lite-v1:0
  - 入力トークン数：
  - 出力トークン数：
  - 合計トークン数：
  - Lambdaの実行時間：
  - Lambdaの最大使用メモリ：
  - チャットの動作結果：

  ### 公開範囲

  - Web画面はCloudFront経由で配信されており、
    URLを知っている人はログイン画面を閲覧できる。
  - Cognitoにあらかじめ登録されたユーザーのみ
    ログインでき、一般利用者の自由なサインアップは
    許可されていない。
  - チャットAPIはCognitoによる認証が必要である。
  - 未ログイン状態でのAPI呼び出し結果：
  - S3バケットへのパブリックアクセスは禁止されている。

  ### 構成

  | 役割 | AWSサービス | Terraformリソース |
  |---|---|---|
  | 画面ファイルの保存 | S3 | aws_s3_bucket.website |
  | Web画面の配信 | CloudFront | aws_cloudfront_distribution.website |
  | 利用者認証 | Cognito | aws_cognito_user_pool.chatbot |
  | APIの提供 | API Gateway | aws_api_gateway_rest_api.chatbot |
  | バックエンド処理 | Lambda | aws_lambda_function.chat |
  | LLM推論 | Bedrock | LambdaのMODEL_IDで指定 |
  | 権限管理 | IAM | aws_iam_role.chat_lambda |
  | ログ保存 | CloudWatch Logs | aws_cloudwatch_log_group.chat_lambda |

  ### 月額試算

  - 利用者数：100人
  - 1人1日当たりの質問数：10回
  - 月間利用日数：20日
  - 月間質問数：20,000回
  - 1質問当たりの入力トークン数：
  - 1質問当たりの出力トークン数：
  - 入力単価：0.06 USD / 100万トークン
  - 出力単価：0.24 USD / 100万トークン
  - 月額推論費用：

  ※無料利用枠適用前の費用とする。
  ※Bedrock以外のAWSサービスの費用は含まない。
  ※会話履歴の増加に伴い、入力トークン数が増加する
    可能性がある。

- AI ツールを使った箇所と、自分で確かめた範囲：
  - AIを利用してTerraformの実行ログの整理、
    AWSリソースの役割の整理及び月額試算方法の
    検討を行った。
  - 自身でデプロイを実施し、plan及びapplyの結果を
    確認した。

- 気づき・疑問：
  - IaCにより、アプリの配信、認証、API、バックエンド、
    アクセス権限などを一元的に管理できることを理解した。
  - LLMを利用したアプリでは、利用者数や質問回数だけで
    なく、入力・出力トークン数が運用費用に影響することを
    理解した。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

### 実装 の記録

- 変更したところと理由：

  `simplechat/lambda/index.py` の `inferenceConfig` に含まれる
  最大出力トークン数（`maxTokens`）を512から256へ変更した。

  ```diff
  - "maxTokens": 512,
  + "maxTokens": 256,
  ```

  講義資料p.104のモデル利用制限を考慮し、使用モデルは
  Amazon Nova Liteのままとした。
  その他の生成設定及びAWSリソースの構成は変更していない。

  最大出力トークン数のみを変更することで、以下を確認することを
  目的とした。

  - Terraformによるソースコードの変更検知と再デプロイ
  - 最大出力トークン数が実際の生成量に与える影響
  - 回答品質及び回答の完結性への影響
  - Lambdaの実行時間及び推論費用への影響

- plan の差分（最後の行と、変わるリソース）：

  ```text
  # aws_lambda_function.chat will be updated in-place
  ~ resource "aws_lambda_function" "chat" {
        id                             = "simplechat-chat"
      ~ last_modified                  = "2026-12-05T09:16:54.824+0000" -> (known after apply)
      ~ source_code_hash               = "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM=" -> "YaS7RDMomU29YZh9z+0YuOgMtRt1MqcALycBqLjF1to="
        tags                           = {}
        # (30 unchanged attributes hidden)

        # (4 unchanged blocks hidden)
    }

  Plan: 0 to add, 1 to change, 0 to destroy.
  ```

  Pythonコードの変更によってLambdaのZIPファイルのハッシュ値
  （`source_code_hash`）が変化し、Terraformがコードの変更を検知した。

  更新対象は `aws_lambda_function.chat` のみであり、
  リソースの新規作成や削除、IAM・認証・公開範囲等の変更が
  ないことを確認した上でapplyを実行した。

  **applyの結果**

  ```text
  aws_lambda_function.chat: Modifying... [id=simplechat-chat]
  aws_lambda_function.chat: Modifications complete after 7s [id=simplechat-chat]

  Apply complete! Resources: 0 added, 1 changed, 0 destroyed.
  ```

  **Lambdaの更新状態**

  ```json
  {
      "State": "Active",
      "LastUpdateStatus": "Successful",
      "Model": "us.amazon.nova-lite-v1:0"
  }
  ```

  Lambdaの更新が正常に完了し、使用モデルが変更されていない
  ことを確認した。

- 変更の前後の結果（同じ質問での違い）：

  #### 共通の質問

  > Terraformを用いてAWS上にWebアプリケーションを構築するメリットを3つ挙げ、それぞれの理由を説明してください。

  変更前後ともに新規会話で同じ質問を入力し、
  過去の会話履歴を含まない条件で比較した。

  #### 定量的な比較

  | 比較項目 | 変更前 | 変更後 |
  |---|---:|---:|
  | 実行日時（JST） | 2026-12-05 22:17 | 2026-12-05 22:25 |
  | 使用モデル | Nova Lite | Nova Lite |
  | maxTokens | 512 | 256 |
  | temperature | 0.7 | 0.7 |
  | topP | 0.9 | 0.9 |
  | 入力トークン数 | 25 | 25 |
  | 出力トークン数 | 512 | 256 |
  | 合計トークン数 | 537 | 281 |
  | stopReason | max_tokens | max_tokens |
  | Bedrock API呼び出し時間（ms・概算） | 3574 | 2136 |
  | Lambda実行時間（ms） | 5333.56 | 3811.98 |
  | 課金対象実行時間（ms） | 5666 | 4154 |
  | 初期化時間（ms） | 331.64 | 341.97 |
  | 割当メモリ（MB） | 128 | 128 |
  | 最大使用メモリ（MB） | 90 | 90 |

  | 評価指標 | 削減・短縮率 |
  |---|---:|
  | 最大出力トークン数 | 50.00% |
  | 実際の出力トークン数 | 50.00% |
  | 合計トークン数 | 47.67% |
  | Bedrock API呼び出し時間 | 40.23% |
  | Lambda実行時間 | 28.53% |
  | 課金対象実行時間 | 26.69% |

  #### 定性的な比較

  **変更前（maxTokens = 512）**

  以下の3つのメリットが提示された。

  1. インフラストラクチャの自動化と一貫性
  2. リソースの効率的な管理とコスト削減
  3. 変更の管理と復元の容易さ

  各項目について理由や具体例が説明されたが、
  3つ目のメリットの説明途中で生成が終了した。

  **変更後（maxTokens = 256）**

  以下の2つのメリットが提示された。

  1. インフラストラクチャのコード化
  2. 自動化と効率化

  2つ目のメリットの理由を説明する途中で生成が終了し、
  3つ目のメリットは提示されなかった。

  | 評価項目 | 変更前（512） | 変更後（256） |
  |---|---|---|
  | メリットを3つ提示 | できた | できなかった |
  | 理由の説明 | 3つとも説明あり | 2つ目の説明途中で終了 |
  | 説明の具体性 | 比較的高い | 生成量の制限により低下 |
  | 回答の網羅性 | 3項目を提示 | 3項目目が未生成 |
  | 文章の完結性 | 未完結 | 未完結 |
  | 応答終了理由 | max_tokens | max_tokens |

  #### 月額推論費用の比較

  基礎の宿題と同様に、以下の利用条件を仮定した。

  | 項目 | 設定値 |
  |---|---:|
  | 利用者数 | 100人 |
  | 1人1日当たりの質問数 | 10回 |
  | 月間利用日数 | 20日 |
  | 月間質問数 | 20,000回 |
  | 入力単価（100万トークン当たり） | 0.06 USD |
  | 出力単価（100万トークン当たり） | 0.24 USD |

  月額推論費用は以下の計算式で算出した。

  ```text
  月額推論費用（USD）
    = 月間質問数 ×
      (入力トークン数 × 入力単価
       + 出力トークン数 × 出力単価)
      ÷ 1,000,000
  ```

  | 項目 | 変更前（512） | 変更後（256） |
  |---|---:|---:|
  | 月間入力トークン数 | 500,000 | 500,000 |
  | 月間出力トークン数 | 10,240,000 | 5,120,000 |
  | 月額入力費用（USD） | 0.0300 | 0.0300 |
  | 月額出力費用（USD） | 2.4576 | 1.2288 |
  | 月額推論費用（USD） | 2.4876 | 1.2588 |

  - 月額推論費用の削減額：1.2288 USD
  - 月額推論費用の削減率：約49.40%

  料金参照先：
  [Amazon Bedrock Pricing](https://aws.amazon.com/bedrock/pricing/)

  ※無料利用枠適用前のBedrock推論費用のみを対象とし、
  Lambda、API Gateway、CloudFront、S3、CloudWatch Logs等の
  利用料金は含めていない。

  ※今回の実測値と同じトークン数の質問が月間20,000回
  発生することを仮定した試算である。

  #### 比較結果・考察

  - 変更前後で入力トークン数が25と一致しており、
    同一の入力条件で比較できた。

  - 変更前後ともに `stopReason` が `max_tokens` であり、
    出力トークン数が設定した上限値と一致した。
    これにより、maxTokensが生成量の上限として
    機能していることを確認できた。

  - maxTokensを512から256へ変更した結果、
    出力トークン数は50%減少した。
    また、Lambda実行時間は約28.5%短縮され、
    月額推論費用は約49.4%削減できると試算された。

  - 一方、maxTokensを減らしても回答全体が自動的に
    要約されるわけではなく、生成が途中で終了した。
    変更後は3つ目のメリットが提示されず、
    ユーザーの要求を十分に満たすことができなかった。

  - 推論費用や処理時間の削減と回答品質の維持には
    トレードオフがあることが分かった。
    実運用では最大出力トークン数だけでなく、
    プロンプトによる回答の長さや構成の制御も
    併せて検討する必要があると考えた。

  - 今回は変更前後それぞれ1回の測定であるため、
    処理時間や回答品質の差を一般化するには
    複数回の検証が必要である。

- 戻し方と、戻した結果：

  現時点では切り戻し未実施。

  実装によるソースコードの変更及び検証結果を
  Gitに登録した後、以下の手順で切り戻しを行う予定である。

  1. index.pyのmaxTokensを256から512へ戻す。
  2. git diffで変更内容を確認する。
  3. terraform planでLambdaのコードのみが更新対象となる
     ことを確認する。
  4. terraform applyで元のコードを再デプロイする。
  5. 同じ質問を入力し、Lambdaの実行ログからmaxTokensが
     512に戻っていることを確認する。
  6. terraform planで追加の変更がないことを確認する。
  7. 切り戻し結果をanswer.mdに追記し、Gitに登録する。

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：
- API の仕様（認証・リクエストとレスポンスの形）：
- API キーの渡し方：
- 観測した失敗と、その原因・修正の根拠：
- 動作の結果（Lambda のログなど）：
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：

### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：
- 2-1 Green の変更：
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：
- 2-1 切り替えたか、切り戻したか、その理由：
- 2-1 切り戻しにかかった時間：
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：
- 2-2 使った AI と、指示（貼り付け）：
- 2-2 ① デプロイの報告と、自分の判断：
- 2-2 ② カナリアの状況の報告と、自分の判断：
- 2-2 ③ 切り替えの報告と、自分の判断：
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：済 / 後で行う（予定の時期：　　）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：

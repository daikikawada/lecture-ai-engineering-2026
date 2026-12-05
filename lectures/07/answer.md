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

- どこまで進んだか：基礎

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

- 変更したところと理由：
- plan の差分（最後の行と、変わるリソース）：
- 変更の前後の結果（同じ質問での違い）：
- 戻し方と、戻した結果：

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

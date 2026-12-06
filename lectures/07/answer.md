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

- どこまで進んだか：発展1

### 基礎 の記録
- やったこと：
  - Terraformを用いてAWS上にチャットアプリをデプロイした。
  - アプリの動作、認証による公開範囲、
    AWSリソースの構成を確認した。
  - Lambdaの実行ログとBedrockの料金をもとに、
    月額推論費用を試算した。

- 基礎の記録（動作・公開範囲・構成・月額試算）：

  ### 動作

  - 実行時刻：2026年12月5日 18:36:12（JST）
    （2026年12月5日 09:36:12 UTC）
  - 使用モデル：us.amazon.nova-lite-v1:0
  - 入力トークン数：2
  - 出力トークン数：38
  - 合計トークン数：40
  - Lambdaの実行時間：2534.94 ms
  - Lambdaの最大使用メモリ：90 MB
  - チャットの動作結果：128 MB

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
  - 1質問当たりの入力トークン数：2
  - 1質問当たりの出力トークン数：38
  - 入力単価：0.06 USD / 100万トークン
  - 出力単価：0.24 USD / 100万トークン
  - 月額推論費用：0.1848 USD/月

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

  #### 切り戻しの目的

  maxTokensを256へ変更したソースコード及び検証結果を
  Gitに登録した後、変更前の設定へ切り戻した。

  実装と切り戻しを別々のコミットとして管理することで、
  ソースコードの変更履歴及び検証結果を保存し、
  過去の実装状態を参照できるようにした。

  #### ① ソースコードの復元

  `simplechat/lambda/index.py` の最大出力トークン数
  （`maxTokens`）を256から512へ戻した。

  git diffにより、変更箇所がmaxTokensの1行のみである
  ことを確認した。

  ```diff
  - "maxTokens": 256,
  + "maxTokens": 512,
  ```

  その他の生成設定及び使用モデルは変更していない。

  #### ② 切り戻し時のplan

  以下のコマンドにより、切り戻し用の変更計画を作成した。

  ```bash
  terraform plan -out=day7_rollback.tfplan
  ```

  **planの差分**

  ```text
  # aws_lambda_function.chat will be updated in-place
  ~ resource "aws_lambda_function" "chat" {
        id                             = "simplechat-chat"
      ~ last_modified                  = "2026-12-05T13:22:27.000+0000" -> (known after apply)
      ~ source_code_hash               = "YaS7RDMomU29YZh9z+0YuOgMtRt1MqcALycBqLjF1to=" -> "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM="
        tags                           = {}
        # (30 unchanged attributes hidden)

        # (4 unchanged blocks hidden)
    }

  Plan: 0 to add, 1 to change, 0 to destroy.
  ```

  **確認結果**

  | 確認項目 | 結果 |
  |---|---|
  | 新規作成リソース数 | 0 |
  | 更新リソース数 | 1 |
  | 削除リソース数 | 0 |
  | 更新対象 | aws_lambda_function.chat |
  | 更新方法 | update in-place |
  | source_code_hash | 変更前と同じ値へ復元 |
  | 使用モデル | 変更なし |
  | IAM・認証・公開範囲 | 変更計画なし |
  | S3・CloudFront等 | 変更計画なし |

  source_code_hashが、実装前のハッシュ値と完全に一致する
  ことを確認した。

  これにより、元のLambda用ZIPファイルと同じ内容に
  復元する変更計画が作成されたことを確認できた。

  #### ③ 切り戻し時に発生したエラーと対処

  ローカルのソースコードを元に戻し、切り戻し用のplanを
  作成した後、チャットアプリで同じ質問を入力したところ、
  maxTokensが256のままであることを確認した。

  これは、ソースコードの変更及びplanの作成のみでは、
  AWS上で稼働しているLambdaのコードが更新されないため
  であった。

  その後、誤って実装時に使用した古いplanファイルを
  適用しようとした。

  ```bash
  terraform apply day7.tfplan
  ```

  **発生したエラー**

  ```text
  Error: Saved plan is stale

  The given plan file can no longer be applied because the
  state was changed by another operation after the plan
  was created.
  ```

  実装時のapplyによってTerraformのstateが更新されていたため、
  古いplanファイルを再適用することができなかった。

  また、このエラーによって切り戻しは実行されなかったため、
  AWS上のLambdaはmaxTokensが256の設定のままであった。

  | 確認時刻（JST） | 状況 | maxTokens |
  |---|---|---:|
  | 2026-12-05 22:17 | 実装前 | 512 |
  | 2026-12-05 22:25 | 実装後 | 256 |
  | 2026-12-05 23:19 | 切り戻し用plan作成後・apply前 | 256 |
  | 2026-12-05 23:23 | 古いplanの適用エラー後 | 256 |
  | 2026-12-05 23:26 | 正しいplanの適用後 | 512 |

  エラーへの対処として、切り戻し用のplanを再作成し、
  更新対象及び変更差分を再確認した。

  ```bash
  terraform plan -out=day7_rollback.tfplan
  ```

  古いplanファイルではなく、最新のstateに基づいて
  作成した切り戻し用のplanファイルを適用することとした。

  #### ④ 切り戻し時のapply

  変更計画に問題がないことを確認した上で、
  正しいplanファイルを指定してapplyを実行した。

  ```bash
  terraform apply day7_rollback.tfplan
  ```

  **applyの結果**

  ```text
  aws_lambda_function.chat: Modifying... [id=simplechat-chat]
  aws_lambda_function.chat: Modifications complete after 7s [id=simplechat-chat]

  Apply complete! Resources: 0 added, 1 changed, 0 destroyed.
  ```

  既存のLambda関数のみが更新され、
  リソースの新規作成や削除を伴わずに
  切り戻しが完了した。

  #### ⑤ 切り戻し後の動作確認

  変更前・変更後と同様に、新規会話で以下の質問を入力した。

  > Terraformを用いてAWS上にWebアプリケーションを構築するメリットを3つ挙げ、それぞれの理由を説明してください。

  CloudWatch LogsからLambdaの実行ログを取得し、
  使用モデル、生成設定、トークン数及び実行時間を確認した。

  **使用モデル**

  ```text
  Using model: us.amazon.nova-lite-v1:0
  ```

  **Bedrockへのリクエストペイロード**

  ```json
  {
      "messages": [
          {
              "role": "user",
              "content": [
                  {
                      "text": "Terraformを用いてAWS上にWebアプリケーションを構築するメリットを3つ挙げ、それぞれの理由を説明してください。"
                  }
              ]
          }
      ],
      "inferenceConfig": {
          "maxTokens": 512,
          "stopSequences": [],
          "temperature": 0.7,
          "topP": 0.9
      }
  }
  ```

  ※実行ログのJSONを見やすく整形した。

  実際のBedrockへのリクエストにおいて、
  maxTokensが512へ復元されていることを確認した。

  **Bedrockの応答情報（抜粋）**

  ```json
  {
      "stopReason": "max_tokens",
      "usage": {
          "inputTokens": 25,
          "outputTokens": 512,
          "totalTokens": 537,
          "cacheReadInputTokenCount": 0,
          "cacheWriteInputTokenCount": 0
      }
  }
  ```

  **Lambdaの実行結果（REPORTから抜粋）**

  ```text
  Duration: 5728.16 ms
  Billed Duration: 6101 ms
  Memory Size: 128 MB
  Max Memory Used: 90 MB
  Init Duration: 371.87 ms
  ```

  **切り戻し後の回答内容**

  以下の3つのメリットが提示された。

  1. インフラストラクチャのコード化
  2. 再現性と自動化
  3. 柔軟性と拡張性

  各項目の理由が説明されたが、変更前と同様に
  3つ目のメリットの説明途中で最大出力トークン数に
  到達し、生成が終了した。

  変更後（maxTokens = 256）の最初の比較実験では
  3つ目のメリットが提示されなかったのに対し、
  切り戻し後は3つのメリットすべてが提示された。

  #### ⑥ 実装から切り戻しまでの比較

  | 比較項目 | 変更前 | 変更後 | 切り戻し後 |
  |---|---:|---:|---:|
  | 実行日時（JST） | 12/05 22:17 | 12/05 22:25 | 12/05 23:26 |
  | 使用モデル | Nova Lite | Nova Lite | Nova Lite |
  | maxTokens | 512 | 256 | 512 |
  | temperature | 0.7 | 0.7 | 0.7 |
  | topP | 0.9 | 0.9 | 0.9 |
  | 入力トークン数 | 25 | 25 | 25 |
  | 出力トークン数 | 512 | 256 | 512 |
  | 合計トークン数 | 537 | 281 | 537 |
  | stopReason | max_tokens | max_tokens | max_tokens |
  | Bedrock API呼び出し時間（ms・概算） | 3574 | 2136 | 3914 |
  | Lambda実行時間（ms） | 5333.56 | 3811.98 | 5728.16 |
  | 課金対象実行時間（ms） | 5666 | 4154 | 6101 |
  | 初期化時間（ms） | 331.64 | 341.97 | 371.87 |
  | 割当メモリ（MB） | 128 | 128 | 128 |
  | 最大使用メモリ（MB） | 90 | 90 | 90 |
  | 月額推論費用（USD・試算） | 2.4876 | 1.2588 | 2.4876 |

  ※変更後の値は、最初の変更前後の比較実験で取得した
  実測値を使用した。

  ※月額推論費用は、月間20,000回の質問を仮定した
  Bedrock推論費用の試算値である。

  **回答内容の比較**

  | 評価項目 | 変更前（512） | 変更後（256） | 切り戻し後（512） |
  |---|---|---|---|
  | メリットを3つ提示 | できた | できなかった | できた |
  | 理由の説明 | 3つとも説明あり | 2つ目の説明途中で終了 | 3つとも説明あり |
  | 回答の完結性 | 未完結 | 未完結 | 未完結 |
  | 応答終了理由 | max_tokens | max_tokens | max_tokens |

  切り戻し後は、変更前と同じ出力トークン数及び
  合計トークン数となり、月額推論費用の試算値も
  変更前と一致した。

  Lambdaの実行時間及び回答内容は変更前と完全には
  一致しなかったが、LLMの出力のランダム性や
  実行環境の変動があるためと考えられる。

  #### ⑦ 切り戻し後の最終確認

  Terraformの設定とAWS上のリソースの状態に
  差分が残っていないことを確認するため、
  以下のコマンドを実行した。

  ```bash
  terraform plan
  ```

  **最終planの結果**

  ```text
  No changes. Your infrastructure matches the configuration.

  Terraform has compared your real infrastructure against
  your configuration and found no differences, so no changes
  are needed.
  ```

  Terraformの管理対象について、設定と実際の
  AWSリソースの間に追加の変更が必要ないことを確認した。

  以上により、maxTokensを512へ戻す切り戻しが
  正常に完了したと判断した。

  #### ⑧ 切り戻しの結果・考察

  - ソースコードの復元、Terraformによる再デプロイ、
    Bedrockへのリクエストペイロード及び最終planの
    確認により、切り戻しが正常に完了したことを確認した。

  - ローカルのソースコードを元に戻しただけでは、
    AWS上で稼働しているアプリケーションは更新されない。
    また、terraform planは変更計画を作成する処理であり、
    実際のインフラ構成を変更する処理ではないことを、
    実際の動作を通して理解した。

  - 誤って古いplanファイルを適用した際に、
    Saved plan is staleというエラーが発生した。
    この経験から、planは作成時点のstateに依存しており、
    stateが更新された後には以前のplanを適用できない
    場合があることを理解した。

  - Terraformには、古い変更計画の適用を防止する
    安全機構が備わっていることを確認した。
    エラー発生時には原因を確認し、最新のstateに基づいて
    planを再作成し、内容を確認した上でapplyすることが
    重要であると学んだ。

  - terraform outputでモデルIDやURL等が正常に表示されても、
    Pythonコード内の生成設定が反映されたことまでは
    確認できない。CloudWatch Logsを用いて、実際にBedrockへ
    送信されたリクエストを確認することが重要である。

  - ソースコードの変更と切り戻しを別々にGitで管理し、
    Terraformによるインフラの変更管理と組み合わせることで、
    変更履歴の把握や過去の実装状態の再現が容易になると考えた。

  - IaCはインフラの初回構築だけでなく、
    既存システムの変更、影響範囲の確認、障害対応及び
    安全な切り戻しにも有効であることを理解した。


- AI ツールを使った箇所と、自分で確かめた範囲：

  **実装**

  - AIを利用して、設定変更の方針、再デプロイ及び
    切り戻しの手順、実行ログの分析、変更前後の
    比較方法及び推論費用の試算方法を検討した。

  - 講義資料のモデル利用制限を自身で確認し、
    使用モデルをNova Liteのままとして、
    maxTokensのみを変更する方針とした。

  - ソースコードの変更、git diffによる差分確認、
    terraform plan及びapply、ブラウザでの動作確認、
    CloudWatch Logsによる実行ログの取得を自身で実施した。

  - 切り戻し時に古いplanファイルを適用してしまい、
    エラーが発生したが、切り戻し用のplanを再作成し、
    正しいplanファイルを適用することで復旧した。

  - 最終的に、Bedrockへのリクエストペイロード及び
    terraform planの結果を確認し、元の設定へ
    正常に復元されたことを自身で確認した。

- 気づき・疑問：
  **実装版**

  - Pythonコードの1行の変更であっても、
    TerraformがZIPファイルのハッシュ値の変化を検知し、
    該当するLambda関数のみを更新することを理解した。

  - maxTokensは回答全体を要約するための設定ではなく、
    最大出力トークン数を指定する設定であることを、
    実際の回答及びstopReasonから確認できた。

  - 出力トークン数を削減することで、
    推論費用や実行時間を削減できる可能性がある一方、
    回答の網羅性や完結性が低下することが分かった。

  - AIアプリケーションの運用では、
    回答品質・応答時間・推論費用のトレードオフを
    考慮する必要があると考えた。

  - 切り戻し作業で古いplanを適用してエラーとなった
    経験から、Terraformの設定ファイル、planファイル、
    stateファイル及び実際のAWSリソースの状態を
    区別して理解することの重要性を学んだ。

  - デプロイや切り戻しの成功を判断する際には、
    applyの成功メッセージだけではなく、
    公開版のアプリケーションの動作及び実行ログを
    確認する必要があると感じた。

  - AIが提案した変更内容についても、技術的な実現可能性
    だけでなく、利用ルール、権限、費用及び影響範囲を
    人が確認した上で採用する必要があると感じた。



### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：

  Amazon BedrockからGoogleのGemini Developer APIへ
  LLMの接続先を変更した。

  | 項目 | 変更前 | 変更後 |
  |---|---|---|
  | 接続先 | Amazon Bedrock | Gemini Developer API |
  | モデル | Nova Lite | Gemini 3.5 Flash-Lite |
  | モデルID | us.amazon.nova-lite-v1:0 | gemini-3.5-flash-lite |
  | API | InvokeModel | generateContent |
  | 最大出力トークン数の設定 | 512 | 512 |
  | temperature | 0.7 | 0.7 |
  | topP | 0.9 | 0.9 |

  講義資料p.110及びproblem.mdに基づき、
  無料枠の対象として案内されているGeminiモデルを選択した。

  フロントエンド、Cognito、API Gateway等の既存構成は
  維持し、LambdaのLLM呼び出し処理及び関連する
  IAM権限・環境変数を変更した。

- API の仕様（認証・リクエストとレスポンスの形）：

  #### ① API仕様の比較

  | 比較項目 | Amazon Bedrock | Gemini API |
  |---|---|---|
  | API | InvokeModel | generateContent |
  | 呼び出し方法 | boto3 | HTTPS POST |
  | 認証 | AWS IAM | x-goog-api-key |
  | 会話履歴 | messages | contents |
  | ユーザーの役割 | user | user |
  | AIの役割 | assistant | model |
  | 本文の格納先 | content | parts |
  | 生成設定 | inferenceConfig | generationConfig |
  | 最大出力トークン数 | maxTokens | maxOutputTokens |
  | 応答本文 | output.message.content | candidates[].content.parts |
  | 応答終了理由 | stopReason | finishReason |
  | トークン使用量 | usage | usageMetadata |
  | 入力トークン数 | inputTokens | promptTokenCount |
  | 出力トークン数 | outputTokens | candidatesTokenCount |
  | 合計トークン数 | totalTokens | totalTokenCount |

  Gemini APIの接続先：

  ```text
  POST https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent
  ```

  #### ② リクエスト形式の比較

  **Amazon Bedrock**

  ```json
  {
      "messages": [
          {
              "role": "user",
              "content": [
                  {"text": "こんにちは"}
              ]
          }
      ],
      "inferenceConfig": {
          "maxTokens": 512,
          "stopSequences": [],
          "temperature": 0.7,
          "topP": 0.9
      }
  }
  ```

  **Gemini API**

  ```json
  {
      "contents": [
          {
              "role": "user",
              "parts": [
                  {"text": "こんにちは"}
              ]
          }
      ],
      "generationConfig": {
          "maxOutputTokens": 512,
          "temperature": 0.7,
          "topP": 0.9
      }
  }
  ```

  接続先やモデルIDを変更するだけではなく、
  API仕様に合わせてリクエストJSONの構造、
  会話履歴のrole及び生成設定の名称を変換する必要がある。

  #### ③ Pythonコードの変更内容

  `simplechat/lambda/index.py` を改修した。

  | 変更箇所 | 変更内容 |
  |---|---|
  | import文 | urllib.request、urllib.error、timeを追加 |
  | get_gemini_api_key() | Secrets ManagerからAPIキーを取得する処理を追加 |
  | invoke_gemini() | Gemini APIの呼び出し処理を追加 |
  | 会話履歴の変換 | assistantをmodelに、contentをpartsに変換 |
  | リクエスト生成 | contents及びgenerationConfigを生成 |
  | HTTP通信 | urllib.requestを使用したHTTPS POST |
  | タイムアウト | HTTP通信に20秒のタイムアウトを設定 |
  | レスポンス解析 | candidates[].content.partsから回答本文を取得 |
  | エラー処理 | HTTPステータス及びエラー種別をログ出力 |
  | ログ出力 | モデル名、メッセージ数、生成設定、応答終了理由、トークン数、API実行時間を記録 |
  | lambda_handler() | Bedrockの呼び出しをGeminiの呼び出しへ変更 |

  Python標準ライブラリを利用することで、
  新たな外部ライブラリを追加せずにGemini APIへ
  接続できるようにした。

  また、フロントエンドとの入出力形式を維持し、
  API仕様の違いをLambda側で吸収する構成とした。

  参照：
  [Gemini API generateContent](https://ai.google.dev/api/generate-content)

- API キーの渡し方：

  #### ① Secrets Managerへの登録

  APIキーをCodespacesの環境変数に非表示で入力し、
  アクセス権限を制限した一時ファイルを経由して
  AWS Secrets Managerへ登録した。

  | 項目 | 設定 |
  |---|---|
  | シークレット名 | simplechat/gemini-api-key |
  | リージョン | us-east-1 |
  | 登録方法 | AWS CLI（create-secret） |
  | APIキーの取得方法 | boto3によるget_secret_value |

  APIキー登録後は一時ファイルを削除する構成とし、
  Codespacesの環境変数もunsetした。

  #### ② TerraformによるIAM権限・環境変数の設定

  `simplechat/terraform/lambda.tf` に以下を追加した。

  ```hcl
  data "aws_secretsmanager_secret" "gemini_api_key" {
    name = "simplechat/gemini-api-key"
  }

  data "aws_iam_policy_document" "chat_lambda_gemini" {
    statement {
      actions = [
        "secretsmanager:GetSecretValue"
      ]

      resources = [
        data.aws_secretsmanager_secret.gemini_api_key.arn
      ]
    }
  }

  resource "aws_iam_role_policy" "chat_lambda_gemini" {
    name   = "gemini-secret-read"
    role   = aws_iam_role.chat_lambda.id
    policy = data.aws_iam_policy_document.chat_lambda_gemini.json
  }
  ```

  Lambdaの環境変数にはAPIキーそのものではなく、
  シークレットを特定するためのARNを設定した。

  ```hcl
  GEMINI_SECRET_ARN = data.aws_secretsmanager_secret.gemini_api_key.arn
  ```

  また、Lambdaのdepends_onにGemini用IAMポリシーを追加した。

  `terraform.tfvars` のモデルIDを以下のとおり変更した。

  ```diff
  - model_id = "us.amazon.nova-lite-v1:0"
  + model_id = "gemini-3.5-flash-lite"
  ```

  #### ③ Lambda実行時のAPIキー取得

  Lambdaの実行時にSecrets ManagerからAPIキーを取得し、
  Gemini APIへのHTTPリクエストの
  x-goog-api-keyヘッダーに設定した。

  取得したAPIキーはLambdaの実行環境内でキャッシュし、
  同じ実行環境を再利用する場合には、
  Secrets Managerへのアクセス回数を抑える構成とした。

  実際に以下のログからAPIキーの取得を確認した。

  ```text
  Gemini API key loaded from Secrets Manager
  ```

  APIキーをPythonコード、フロントエンド、
  terraform.tfvars等へ直接記載せず、
  TerraformではシークレットのARNのみを参照した。

  また、Secrets Managerへの読み取り権限を
  対象シークレットに限定した。

- 観測した失敗と、その原因・修正の根拠：

  #### ① Gemini APIのリクエスト形式に関するエラー

  API仕様の違いを確認するため、意図的にBedrock形式の
  JSONをGemini APIへ送信する異常系テストを実施した。

  **送信したJSON**

  ```json
  {
      "messages": [
          {
              "role": "user",
              "content": [
                  {"text": "桃太郎の話を3行で教えて"}
              ]
          }
      ]
  }
  ```

  **観測したエラー**

  ```text
  HTTP_STATUS=400
  ```

  ```json
  {
      "error": {
          "code": 400,
          "message": "Invalid JSON payload received. Unknown name \"messages\": Cannot find field.",
          "status": "INVALID_ARGUMENT"
      }
  }
  ```

  ※実際のエラーレスポンスから必要な項目のみ抜粋した。

  **原因**

  Gemini APIでは、Bedrockで使用するmessagesという
  フィールドが定義されていないため、
  リクエストJSONがAPIの入力仕様に適合していなかった。

  **修正の根拠**

  Gemini APIの公式仕様及び正常系の単体テスト結果を
  参考に、以下の形式変換を実装した。

  | 変更前 | 変更後 |
  |---|---|
  | messages | contents |
  | content | parts |
  | assistant | model |
  | inferenceConfig | generationConfig |
  | maxTokens | maxOutputTokens |

  **正しいリクエスト形式**

  ```json
  {
      "contents": [
          {
              "role": "user",
              "parts": [
                  {"text": "桃太郎の話を3行で教えて"}
              ]
          }
      ]
  }
  ```

  正しい形式による単体テストではHTTP 200が返り、
  正常な回答を取得できた。

  その後、Lambdaに同形式への変換処理を実装し、
  再デプロイ後の公開アプリからもGemini APIの
  HTTP 200及び回答生成を確認した。

  なお、異常系テスト直後に正しいcurlを再実行した
  記録はないため、先に実施した正常系テスト及び
  再デプロイ後の動作確認を成功の根拠とした。

  以上から、異なるLLM APIへ接続する際には、
  URLや認証方法だけでなく、入出力データの構造を
  API仕様に適合させる必要があることを確認した。

  #### ② Python構文チェック時のファイル参照エラー

  以下のコマンドを実行した際にエラーが発生した。

  ```bash
  python -m py_compile simplechat/lambda/index.py
  ```

  ```text
  [Errno 2] No such file or directory:
  'simplechat/lambda/index.py'
  ```

  pwd及びlsによって確認したところ、
  現在のディレクトリがsimplechat/terraformであり、
  指定した相対パスが適切ではないことが原因であった。

  以下のコマンドで対処した。

  ```bash
  cd ../
  python -m py_compile lambda/index.py
  ```

  修正後はエラーなく終了した。

  Pythonコードの構文エラーと、
  作業ディレクトリ・ファイルパスの問題を
  区別して原因を調べる必要があることを学んだ。

- 動作の結果（Lambda のログなど）：

  #### ① Gemini APIの単体テスト

  AWS側のコードや設定を変更する前に、
  Codespacesからcurlを利用してGemini APIを
  直接呼び出した。

  **質問**

  > 桃太郎の話を3行で教えて

  **回答**

  桃から生まれた桃太郎が、犬・猿・キジを仲間にして
  鬼ヶ島へ行き、見事に鬼を退治しました。

  宝物を手に入れて村へ戻り、おじいさんと
  おばあさんと幸せに暮らしました。

  めでたし、めでたし。

  **実行結果**

  | 項目 | 結果 |
  |---|---|
  | HTTPステータス | 200 |
  | modelVersion | gemini-3.5-flash-lite |
  | finishReason | STOP |
  | promptTokenCount | 9 |
  | candidatesTokenCount | 64 |
  | totalTokenCount | 73 |

  AWS上のLambda等を経由せずに、
  Gemini APIへの接続、認証、JSONの入力形式、
  応答形式が正常であることを事前に確認できた。

  #### ② Python・Terraformの構文チェック

  Pythonの構文チェック：

  ```bash
  python -m py_compile lambda/index.py
  ```

  結果：正常終了。

  Terraformの構文チェック：

  ```bash
  terraform fmt lambda.tf
  terraform validate
  ```

  ```text
  Success! The configuration is valid.
  ```

  #### ③ Terraform plan

  発展1専用のplanファイルを作成した。

  ```bash
  terraform plan -out=day7_advanced1_gemini.tfplan
  ```

  **新規作成・更新対象**

  ```text
  # aws_iam_role_policy.chat_lambda_gemini will be created
  + resource "aws_iam_role_policy" "chat_lambda_gemini"

  # aws_lambda_function.chat will be updated in-place
  ~ resource "aws_lambda_function" "chat"

  Plan: 1 to add, 1 to change, 0 to destroy.
  ```

  **主な変更差分**

  ```diff
  + IAM policy: gemini-secret-read
  + Action: secretsmanager:GetSecretValue
  + Resource: 対象シークレットのARN

  ~ source_code_hash:
      97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM=
      -> Gj25GWxPc8mHrPhf22h5SuSlA+2rg0IHcWPQ/y5QLfE=

  + GEMINI_SECRET_ARN

  ~ MODEL_ID:
      us.amazon.nova-lite-v1:0
      -> gemini-3.5-flash-lite
  ```

  ※実際のplanから主要な変更点のみ整理した。

  IAMポリシーの追加及び既存Lambdaの更新のみが
  予定されており、その他のリソースの削除・再作成が
  ないことを確認した。

  APIキーそのものがplanの変更内容に含まれていない
  ことも確認した。

  #### ④ Terraform apply

  ```bash
  terraform apply day7_advanced1_gemini.tfplan
  ```

  **実行結果**

  ```text
  aws_iam_role_policy.chat_lambda_gemini: Creating...
  aws_iam_role_policy.chat_lambda_gemini: Creation complete after 1s

  aws_lambda_function.chat: Modifying...
  aws_lambda_function.chat: Modifications complete after 14s

  Apply complete! Resources: 1 added, 1 changed, 0 destroyed.
  ```

  **モデルIDの確認**

  ```text
  "gemini-3.5-flash-lite"
  ```

  **Lambdaの更新状態**

  ```json
  {
      "State": "Active",
      "LastUpdateStatus": "Successful",
      "Model": "gemini-3.5-flash-lite"
  }
  ```

  想定どおり、IAMポリシーの追加とLambdaの更新が
  正常に完了した。

  #### ⑤ 公開アプリからのGemini API接続確認

  再デプロイ後、既存のチャットアプリを利用し、
  短い質問及びTerraformに関する質問を入力した。

  **Lambdaの実行ログ（Terraformに関する質問から抜粋）**

  ```text
  Using model: gemini-3.5-flash-lite

  Calling Gemini API:
  {
      "model": "gemini-3.5-flash-lite",
      "messageCount": 1,
      "generationConfig": {
          "maxOutputTokens": 512,
          "temperature": 0.7,
          "topP": 0.9
      }
  }

  Gemini HTTP status: 200

  Gemini API duration: 2709.69 ms

  Gemini response metadata:
  {
      "modelVersion": "gemini-3.5-flash-lite",
      "finishReason": "STOP",
      "usageMetadata": {
          "promptTokenCount": 23,
          "candidatesTokenCount": 451,
          "totalTokenCount": 474
      }
  }

  Duration: 2717.56 ms
  Billed Duration: 2718 ms
  Memory Size: 128 MB
  Max Memory Used: 92 MB
  ```

  ※実際のログから主要な項目を抜粋し、
  JSON部分を見やすく整形した。

  ブラウザからAPI Gateway、Lambdaを経由して
  Gemini APIへ接続し、回答を取得できた。

  また、Secrets ManagerからAPIキーを取得する処理が
  正常に動作したことをログから確認できた。

  #### ⑥ Nova LiteとGeminiの比較

  実装レベルの切り戻し後に取得したNova Liteの
  実測値を利用し、Geminiの結果と比較した。

  **共通の質問**

  > Terraformを用いてAWS上にWebアプリケーションを構築するメリットを3つ挙げ、それぞれの理由を説明してください。

  両モデルとも会話履歴なし、最大出力トークン数の
  設定を512、temperatureを0.7、topPを0.9とした。

  **定量的な比較**

  | 比較項目 | Nova Lite | Gemini 3.5 Flash-Lite |
  |---|---:|---:|
  | 実行日時（JST） | 12/05 23:26 | 12/06 11:40 |
  | 最大出力トークン数の設定 | 512 | 512 |
  | temperature | 0.7 | 0.7 |
  | topP | 0.9 | 0.9 |
  | 入力トークン数 | 25 | 23 |
  | 出力トークン数 | 512 | 451 |
  | 合計トークン数 | 537 | 474 |
  | 応答終了理由 | max_tokens | STOP |
  | API呼び出し時間（ms） | 3914（概算） | 2709.69 |
  | Lambda実行時間（ms） | 5728.16 | 2717.56 |
  | 課金対象実行時間（ms） | 6101 | 2718 |
  | 初期化時間（ms） | 371.87 | 記録なし |
  | 割当メモリ（MB） | 128 | 128 |
  | 最大使用メモリ（MB） | 90 | 92 |

  | 評価指標 | Geminiへの変更による減少・短縮率 |
  |---|---:|
  | 出力トークン数 | 11.91% |
  | 合計トークン数 | 11.73% |
  | API呼び出し時間 | 30.77% |
  | Lambda実行時間 | 52.56% |
  | 課金対象実行時間 | 55.45% |

  **定性的な比較**

  Nova Liteでは以下の3つのメリットが提示された。

  1. インフラストラクチャのコード化
  2. 再現性と自動化
  3. 柔軟性と拡張性

  Geminiでは以下の3つのメリットが提示された。

  1. インフラのコード化（IaC）による環境構築の再現性と効率化
  2. 変更管理とバージョン管理（履歴の追跡）の容易さ
  3. クラウドベンダーに依存しないマルチクラウド・プロバイダーの活用

  | 評価項目 | Nova Lite | Gemini |
  |---|---|---|
  | メリットを3つ提示 | ○ | ○ |
  | 各メリットの理由を説明 | ○ | ○ |
  | 説明の具体性 | ○ | ○ |
  | メリット間の重複の少なさ | △ | ○ |
  | AWS以外のサービスへの言及 | 少ない | 多い |
  | 回答の完結性 | 未完結 | 回答メモでは未完結 |

  GeminiはHCL、Gitのコミットログ、Google Cloud、
  Microsoft Azure、Cloudflare、Datadog等の
  具体的な技術やサービスに言及した。

  また、環境構築、変更管理、マルチクラウドという
  異なる観点でメリットを整理しており、
  今回の回答では説明の重複が比較的少なかった。

  一方、Nova Liteは最大出力トークン数への到達により
  3つ目のメリットの説明途中で生成が終了した。

  GeminiはfinishReasonがSTOPであったが、
  ブラウザの回答メモでは末尾が完結していなかった。
  APIの応答本文全体をログへ記録していないため、
  未完結の原因までは特定できなかった。

  **比較結果・考察**

  - 同じ質問でもモデルによって入力トークン数が
    異なることを確認した。

  - 今回の測定では、GeminiのAPI呼び出し時間が
    Nova Liteより約30.8%短かった。

  - Lambda実行時間は約52.6%短縮されたが、
    Nova Liteはコールドスタート時の実行であり、
    Geminiは直前のLambda実行環境を再利用している
    とみられるため、単純な性能比較はできない。

  - モデルによってトークナイザーや生成処理が異なるため、
    トークン数だけで回答の情報量や品質の優劣を
    判断することはできない。

  - 各モデルの比較は1回分の測定を用いているため、
    処理時間や回答品質の差を一般化するには
    複数回の測定が必要である。

  #### ⑦ 会話履歴を含む質問への対応確認

  公開アプリから以下の質問を連続して入力した。

  **Q1**

  > Terraformを用いてAWS上にWebアプリケーションを構築するメリットを3つ挙げ、それぞれの理由を説明してください。

  **Q2**

  > 先ほど挙げた3つのメリットのうち、1つ目について具体例を1つ挙げてください。

  Q2に対し、GeminiはQ1の回答で提示した
  「インフラのコード化（IaC）による環境構築の
  再現性と効率化」を正しく参照した。

  具体例として、本番環境と同様のステージング環境を
  構築する場合について、VPC、EC2、RDS、
  セキュリティグループの設定及びHCLの例を提示した。

  ただし、Q2では最大出力トークン数の制限により
  回答の途中で生成が終了した。

  **Q2のLambda実行ログ（抜粋）**

  ```text
  Using model: gemini-3.5-flash-lite

  Calling Gemini API:
  {
      "model": "gemini-3.5-flash-lite",
      "messageCount": 3,
      "generationConfig": {
          "maxOutputTokens": 512,
          "temperature": 0.7,
          "topP": 0.9
      }
  }

  Gemini HTTP status: 200

  Gemini API duration: 2181.54 ms

  Gemini response metadata:
  {
      "modelVersion": "gemini-3.5-flash-lite",
      "finishReason": "MAX_TOKENS",
      "usageMetadata": {
          "promptTokenCount": 497,
          "candidatesTokenCount": 508,
          "totalTokenCount": 1005
      }
  }

  Duration: 2188.26 ms
  Billed Duration: 2189 ms
  Memory Size: 128 MB
  Max Memory Used: 92 MB
  ```

  **Q1とQ2の比較**

  | 比較項目 | Q1 | Q2 |
  |---|---:|---:|
  | messageCount | 1 | 3 |
  | 入力トークン数 | 23 | 497 |
  | 出力トークン数 | 451 | 508 |
  | 合計トークン数 | 474 | 1005 |
  | finishReason | STOP | MAX_TOKENS |
  | Gemini API実行時間（ms） | 2709.69 | 2181.54 |
  | Lambda実行時間（ms） | 2717.56 | 2188.26 |

  Q2では、Q1の質問、Q1への回答及びQ2の質問の
  3メッセージがGemini APIへ送信された。

  これにより、既存アプリの会話履歴をGemini APIの
  仕様に変換する処理が正常に機能していることを
  確認できた。

  また、会話履歴を含めることで入力トークン数が
  23から497へ増加した。

  複数ターンの会話では、過去の質問と回答を
  再送信するため、入力トークン数が増加することを
  実測値から理解できた。

  実運用では、会話履歴の件数制限や要約等によって
  コンテキスト長を管理することが重要と考えた。

  #### ⑧ 認証されていない利用者からのアクセス確認

  認証トークンを付与せずに、API Gatewayの
  チャットAPIをcurlで呼び出した。

  ```bash
  curl -i -X POST "$(terraform output -raw chat_api_endpoint)" \
    -H 'Content-Type: application/json' \
    -d '{"message":"hello","conversationHistory":[]}'
  ```

  **実行結果**

  ```text
  HTTP/2 401
  ```

  ```json
  {
      "message": "Unauthorized"
  }
  ```

  Cognitoによる利用者認証が変更後も維持されており、
  未認証の利用者からのチャットAPIへのアクセスが
  拒否されることを確認した。

  #### ⑨ 発展1の結果・考察

  - Gemini APIへの単体テスト、API仕様の確認、
    Secrets ManagerへのAPIキー登録、
    Python及びTerraformの設定変更、
    再デプロイ及び公開アプリの動作確認を実施した。

  - BedrockとGeminiのAPI仕様の違いを
    Lambda側で吸収することで、
    フロントエンドを変更せずにLLMの接続先を
    変更できることを確認した。

  - Secrets ManagerとIAMを利用することで、
    APIキーをソースコードやフロントエンドに
    直接記載せずに外部APIを利用できることを理解した。

  - API仕様に適合しないJSONを送信した際に、
    HTTP 400及びINVALID_ARGUMENTが返ることを
    実際に確認し、エラーの原因と修正方法を理解した。

  - 最初にCodespacesから直接APIを呼び出し、
    その後にLambdaへ組み込むことで、
    API自体の問題とAWS側の実装の問題を
    切り分けられると考えた。

  - 会話履歴を含む質問に正常に応答できたことから、
    単発のAPI呼び出しだけでなく、
    複数ターンのチャットにも対応できた。

  - 未認証アクセスがHTTP 401で拒否されることから、
    外部APIへの接続変更後も既存の利用者認証を
    維持できていることを確認した。

  - Gemini APIの利用料金は無料枠の適用状況に依存し、
    Secrets Manager等のAWS利用料金は別途発生し得る。
    今回は実際の請求額の確認までは行っていない。

- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：

  今回は発展1までを取り組みの対象とし、
  発展2には取り組まないため、
  発展2に向けた切り戻しは実施していない。

  最終的な動作確認ではGemini APIに接続した状態で
  正常に回答を生成できることを確認した。

  ```text
  Using model: gemini-3.5-flash-lite
  Gemini HTTP status: 200
  ```

- AI ツールを使った箇所と、自分で確かめた範囲：

  **発展1版**

  - AIを利用して、Gemini APIへの接続変更方針、
    BedrockとGeminiのAPI仕様の比較、
    Secrets ManagerによるAPIキーの管理方法、
    Python及びTerraformの改修方法を検討した。

  - AIが提示したコード及び設定変更案を参考に、
    実際のソースコードとTerraform設定を改修した。

  - Gemini APIの正常系・異常系テスト、
    Secrets ManagerへのAPIキー登録、
    Python及びTerraformの構文チェック、
    terraform plan及びapplyを自身で実施した。

  - planの差分を自身で確認し、IAMポリシーの追加と
    Lambdaの更新のみが変更対象であることを確認した。

  - ブラウザによる質問・回答の確認、
    CloudWatch Logsの取得、会話履歴の動作確認、
    未認証アクセスの確認を自身で実施した。

  - AIを利用して実行ログの整理及びNova Liteと
    Geminiの比較を行った。ただし、モデル間の
    トークン数の違いやコールドスタートの影響を考慮し、
    単純な性能比較とならないよう留意した。


- 気づき・疑問：
  **発展1版**

  - LLMの接続先を変更する際には、モデルIDやURLの
    変更だけでなく、認証方法、リクエスト形式、
    レスポンス形式及びエラー処理を変更する
    必要があることを理解した。

  - API仕様の異なるLLMを利用する場合でも、
    アプリ内部の入出力形式を統一し、
    Lambda側で変換処理を実装することで、
    フロントエンドを変更せずに対応できると分かった。

  - APIキーのような秘密情報は、ソースコードや
    フロントエンドと分離して管理する必要があり、
    Secrets ManagerとIAMを組み合わせた
    管理方法を学習できた。

  - 外部APIへの接続時には、最初に単体テストを
    実施することで、API仕様や認証の問題と、
    AWS側の構成・実装の問題を切り分けられると考えた。

  - 同じ質問でもモデルによってトークン数が異なるため、
    異なるLLMの性能やコストを比較する際には、
    トークナイザーや生成処理の違いを考慮する必要がある。

  - 会話履歴を含む質問では入力トークン数が
    大幅に増加することを実測値から確認した。
    実運用ではコンテキスト長や推論費用を考慮した
    会話履歴の管理が重要であると考えた。

  - Lambdaの実行時間にはLLMの推論時間だけでなく、
    初期化、外部APIへの通信、認証情報の取得等の
    時間も含まれるため、性能評価ではそれぞれの
    処理時間を区別する必要があると考えた。

  - AIアプリケーションの開発では、回答品質だけでなく、
    API仕様、認証、秘密情報管理、可観測性、
    障害対応及び運用コストを総合的に考慮する
    必要があることを理解した。


  #### Terraformの最終確認

  再デプロイ及び動作確認後にterraform planを実行した。

  ```text
  No changes. Your infrastructure matches the configuration.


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

- 片付けの状況：済（2026年12月6日）
- `terraform destroy` の最後の行：Destroy complete! Resources: 37 destroyed.
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：バケット simplechat-tfstate-<ACCOUNT_ID>-us-east-1 を削除しました。
 
【補足コメント】
- AWS Secrets Managerに保存したGemini APIキー（simplechat/gemini-api-key）を、復旧期間を設けずに削除した。
- 削除後に describe-secret を実行し、以下の結果が返ることから、シークレットが存在しないことを確認した。
ResourceNotFoundException:
Secrets Manager can't find the specified secret.
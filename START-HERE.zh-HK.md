# AI 開發協作系統：項目負責人啟動指南

呢份範本適用於 **一個總策劃（Orchestrator）配合彈性數目嘅 AI Agents／人類操作者**。你可以用現有嘅帳戶組合開始，之後按項目需要增減成員，無需更改工程制度。

## 第一次使用（只需一次）

1. 將整個範本放入一個新 GitHub Repository；建議先設為 **Private**。
2. 喺 GitHub `Settings → General` 將 Repository 設定為 **Template repository**（需要足夠權限）。
3. 之後每次開始新軟件，只需按 **Use this template** 建立新 Repository，唔需要重新上傳整套規則。

## 平日只需一句啟動（推薦）

將通用規則保存喺 Repo 後，你唔需要每次貼幾千字。新開統籌 AI 對話，只需貼：

> 擔任此 Repo 嘅 Chief Orchestrator：[GITHUB_REPOSITORY_URL]。讀取 Repo 最新規則、批准紀錄及 GitHub 工作狀態，自主繼續已獲授權嘅開發；判斷今輪需要幾多個 Worker 並產生各自可直接貼入新對話嘅專屬提示詞。正式發布要我明確批准。

統籌首次接管 Repo 會先做完整 Audit，建立已確認改善 Issues 嘅初始 Backlog，再選第一批 READY 任務；其後只做有需要嘅增量 Audit。統籌會按 Repo 保存嘅規則分工；唔會因為一句啟動詞就獲得 GitHub 權限。若無法讀取 Repo，必須明確講出缺少嘅連接／檔案；如未批准產品藍圖，仍然需要你首次批准。只喺無法由已授權 Runtime 直接啟動 Worker 時，你先需要幫忙開相應外部對話；佢哋依靠 GitHub Issue 傳遞最新指令。

**正式發布同普通 PR Merge 唔同：** 經過必需驗證後，統籌可以建議批准／暫緩，但正式公開發布仍要你明確批准及遵守項目獨立發布關卡。呢段長指南只用作第一次導入同疑難排解，唔需要逐次複製。

## 新項目首次啟動：先完整 Audit，再一次過建立改善 Backlog

**第一次讓 Chief Orchestrator 接管現有 Repo**，佢需要先根據 `docs/REPOSITORY-AUDIT.md` 讀取實際可存取嘅程式碼、架構、依賴、設定、CI、安全政策、現有 Issues／PR、產品文件及最新 Commit SHA，區分已證實問題同有待查證嘅懷疑，記錄審查日期、未讀到嘅範圍及證據；唔可以扮已完整審查。

**初次審查後，一次過將所有已確認、值得獨立處理嘅改善項目建立成 GitHub Issues**（先同現有 Issues／PR 去重）。已確認項目標記 `TRIAGED`，未證實但值得調查嘅問題標記 `PROPOSED`。初期可以未分配 Worker、未建立 Task Branch；**唔等於要所有 AI 同時開工**。

之後只挑選產品方向已授權、依賴處理好、範圍同 Reviewer 清楚嘅 `READY` Issues 分批派工。日常重新啟動只需同步 GitHub 最新進度、視改動做增量 Audit，唔需要每次重複完整審查。原有 Repo 嘅程式碼、Git 歷史、需求、Issues、CI 一律保留，導入方法詳見 `docs/EXISTING-REPOSITORY.md`。

**注意：** 單純有 Repository URL 唔代表 AI 有讀寫權限；若無法讀取或建立 Issue，必須如實標記 `PARTIAL` 或 `NOT POSTED`。GitHub Free 暫無額度嘅 Actions 唔需要勉強執行，`NOT RUN` 唔等於 `PASS`。

## 混合分工：先試可用 Subagent，唔使無必要開多個對話

總策劃會先根據當前實際工具判斷能否**直接啟動**已授權嘅 Subagent：有真正執行接口、權限同回報證據，先採用 `NATIVE_SUBAGENT`；唔會單憑使用 Codex／ChatGPT 就假定可以啟動。

- 如果可安全直接啟動，統籌自己派工並記錄真實執行／測試證據，你**唔使開額外對話**。
- 如果冇呢種執行工具，但需要獨立 Worker，就採用 `EXTERNAL_CHAT`，針對**每個新任務第一次派工**畀你 Issue 連結同專屬提示詞，你只需開對話、貼提示詞。
- 如果工作應順序做，就由統籌自己處理；如果冇可用 Agent 或任務未 Ready，就先排隊／標記阻礙。

GitHub Issue 一樣係正式工作指令；兩種模式都要按 Issue、Branch、PR、獨立 Review 同真實測試處理，正式發布仍需要你批准。詳見 `docs/AGENT-EXECUTION-MODES.md`。普通對話唔會因為呢份文件而獲得自動控制其他帳戶嘅能力。

## GitHub Free／配額不足時嘅三項安全守則

呢個 Repo 嘅 GitHub Actions 額度同 `main` Branch Protection 暫時唔處理。**兩者都唔會令 Template 無法使用，但唔代表 GitHub 自動保護咗 `main` 或自動驗證咗 Code。**

1. **永遠唔直接改 `main`：** AI 每次修改 Repository，都應先有 Issue、獨立 `task/<issue-number>-<slug>` Branch、PR，再經已授權嘅合併決定。呢個係人工操作守則，唔係 GitHub 技術上阻止 Direct Push。
2. **無測試就如實記錄：** GitHub Actions／Python／Build 冇執行就填 `NOT RUN`；讀唔到結果就填 `UNKNOWN`；只有實際證據先填 `PASS`。即使係 Template，冇執行嘅 Python 輔助工具都唔可以當成已驗證。
3. **重要改動由你批准：** 安全、權限、核心架構、正式應用程式嘅高風險改動、高風險資料、Merge 政策同正式發布等，都要明確獲你批准。一般低風險 PR 只可按你已記錄嘅授權及驗證條件合併；若要喺 CI／Review 缺席時例外合併 Template 文件或非生產用工具，須逐 PR／逐 Head SHA 獲你批准，並清楚記錄未驗證之處。

**使用 Template 開發真正 App 時**，仍需按項目所需執行相應測試及安全驗證；唔應該因為最初係 Template 或者 GitHub Actions 額度用完，就自動豁免產品測試。完整權限及例外規則以 `docs/MERGE-AUTHORITY.md` 為準。

## 每一個新軟件項目

1. 喺 `specs/project.md` 填寫目標、使用者、功能、非功能要求及成功標準。
2. 將 `agents/master.md` 同 `agents/launch-prompts.md` 入面嘅總策劃啟動指令交畀指定 AI；提供最新 `AGENTS.md`、需求、架構及 GitHub Issue（如果 AI 未能直接讀取 Repository，就手動提供內容）。
3. 由總策劃建立／改善 `specs/architecture.md` 同埋各個 GitHub Issues；未定好接口前唔好同時叫多個 AI 隨意寫 Code。
4. 按需要邀請協作者加入 Repo。每位 Agent／操作者啟動時讀取 `AGENTS.md`、`agents/worker.md`、指定 Issue 及相關檔案。
5. **一個任務、一條 Branch、一個負責 Agent、一個 PR、獨立審核**。例如 Issue #12 用 `task/12-login-ui`，記錄起始 SHA、負責人同可修改檔案。無論同一個定不同 GitHub 帳戶，都要用獨立 Branch，唔可以直接改 `main`。
6. 總策劃先檢查唔同任務有冇撞檔案，有就分拆或按先後處理。Actions 有額度及可用性時執行檢查，再由獨立 Reviewer 審核；一般低風險 PR 只有喺 Repo 已記錄你嘅持續授權、且實際必需測試通過時，先可以由獲授權整合者合併，否則要你逐個 PR 批准；高風險 PR 仍然要你明確批准。Actions 因配額不可用唔等於測試通過，Template 文件／非生產用工具嘅窄範圍例外要你逐 PR、逐 SHA 明確批准，同時記錄未驗證狀態。詳見 `docs/MERGE-AUTHORITY.md`。Actions 出錯唔好不停重試：可信短暫故障最多重試一次，Log 讀唔到就停低並索取錯誤資訊。
7. 更新 `memory/STATE.md` 作為簡短項目快照；正式任務狀態仍以 GitHub Issues 為準。

## 每次新開 AI 對話

你唔需要重新上傳整個 Repo，但新開嘅 AI 對話 **唔會自動知道** GitHub 最新版本。你要確保 AI 有權讀取或者實際提供：

- `AGENTS.md`
- `agents/master.md` 或 `agents/worker.md`
- 指定 GitHub Issue + 相關 `specs/` 文件
- 相關程式碼片段及最新測試資訊

一句啟動口令：**「請先核實你已取得上述檔案嘅最新內容；如果未能讀取，先講清楚欠缺乜。只處理指定 Issue，提交可驗證成果。」**

## 彈性角色分工

- 總策劃負責架構、任務、難題升級同整合；必要時亦可以實作核心程式。
- 執行 Agents 按實際能力、可用工具、依賴同額度接受任務，唔需要固定前端／後端身份。
- 正式產品 Code 應經適用嘅獨立審查同實際驗證；GitHub Actions 暫時不可用要記錄 `NOT RUN`／`UNKNOWN`，而唔係聲稱 `PASS`。Template 維護有嚴格限縮嘅 Owner 例外，唔可以由 AI 自己豁免。

## 重要限制

- 使用個人帳戶嘅協作者要自行操作；呢個範本唔會自動控制任何其他 AI 服務帳戶。
- GitHub 連接工具嘅讀寫能力視乎平台功能及授權；唔可以假設所有 AI 都可以直接將程式碼 Push 上 GitHub。
- 絕對唔好將 API Key、密碼、Token 或生產資料寫入 GitHub、Issue 或 AI 提示詞。
- GitHub Free 私人 Repo 嘅強制 Branch Protection／審批能力可能受方案限制；請自行確認可用功能，唔好將普通 PR 當成無法繞過嘅安全關卡。

## 新增：產品藍圖及 AI 非同步通訊

一開始你只需描述想要嘅**最終成品**。總策劃會草擬 `specs/vision.md`，等你確認產品方向，再整理 `specs/acceptance.md`（產品完成標準）同 `ROADMAP.md`（階段目標）。已確認嘅方向唔需要每次新對話再重新解釋。

總策劃透過 **GitHub Issue 內文**發布最新任務，包括 Agent-ID、指令版本號 `Instruction-Revision` 同可修改檔案；Worker 啟動後讀取自己最新 Issue，並喺 **Issue Comments** 用 `templates/PROGRESS-LOG.md` 回報進度。總策劃下次啟動或透過已授權排程執行時，再查看 Log、PR、依賴同里程碑，安排下一輪工作。

**你主要負責：** 第一次確認產品方向、啟動需要人手啟動嘅 AI、檢視階段成果、處理重大決策。你唔使逐個傳達日常任務。普通 ChatGPT 對話結束後唔會自行定時查看 GitHub；如要定時統籌，必須額外設定並授權排程工具。

## 新功能：統籌先建議 AI 人數，再產生每個對話的啟動詞

你**唔需要一開始自行決定開 3 個定 5 個 Worker 對話**。先向統籌交代最終成品，等佢完成初步藍圖後，根據當前可以並行、冇依賴或撞檔嘅任務，提出建議開幾多個 Worker，以及點解需要呢個數量。

統籌接著會讀取 `agents/capabilities.md`；如果仲未記錄真實可用嘅對話數量、工具及 GitHub 權限，會向你**確認一次**。你可以話「目前有一個 Plus 帳戶，可以開三個 Worker 對話」，但要知道三個對話仍共用同一帳戶限額。你亦可以只開兩個；統籌應按實際可用數量重新排程，唔使強迫開滿。

確認後，統籌會建立每個 Worker 對應嘅 **GitHub Issue**，並輸出 **AI A、AI B 等各自獨立、可以直接複製**嘅啟動提示詞；每段包含實際 Repo、Agent-ID、Issue 連結及當輪工作定位。只喺任務指定 `EXTERNAL_CHAT` 時，先需要喺相應新對話貼上該段文字，Worker 會讀取 Issue **最新**指令、留言 ACK，再開始工作。如果讀唔到 GitHub，Worker 要講清楚缺少乜嘢；唔可以扮已經開工。

日後統籌根據進度及依賴調整工作分配，**唔會將 AI A、B、C 永久鎖死做同一專業**，亦唔會因為新任務就重複問你已經確認、未改變嘅帳戶資料。普通對話結束後唔會自行醒返檢查更新。

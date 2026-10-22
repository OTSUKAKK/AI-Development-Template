# AI 開發協作系統：項目負責人啟動指南

呢份範本適用於 **一個總策劃（Orchestrator）配合彈性數目嘅 AI Agents／人類操作者**。你可以用現有嘅帳戶組合開始，之後按項目需要增減成員，無需更改工程制度。

## 第一次使用（只需一次）

1. 將整個範本放入一個新 GitHub Repository；建議先設為 **Private**。
2. 喺 GitHub `Settings → General` 將 Repository 設定為 **Template repository**（需要足夠權限）。
3. 之後每次開始新軟件，只需按 **Use this template** 建立新 Repository，唔需要重新上傳整套規則。

## 每一個新軟件項目

1. 喺 `specs/project.md` 填寫目標、使用者、功能、非功能要求及成功標準。
2. 將 `agents/master.md` 同 `agents/launch-prompts.md` 入面嘅總策劃啟動指令交畀指定 AI；提供最新 `AGENTS.md`、需求、架構及 GitHub Issue（如果 AI 未能直接讀取 Repository，就手動提供內容）。
3. 由總策劃建立／改善 `specs/architecture.md` 同埋各個 GitHub Issues；未定好接口前唔好同時叫多個 AI 隨意寫 Code。
4. 按需要邀請協作者加入 Repo。每位 Agent／操作者啟動時讀取 `AGENTS.md`、`agents/worker.md`、指定 Issue 及相關檔案。
5. **一個任務、一條 Branch、一個負責 Agent、一個 PR、獨立審核**。例如 Issue #12 用 `task/12-login-ui`，記錄起始 SHA、負責人同可修改檔案。無論同一個定不同 GitHub 帳戶，都要用獨立 Branch，唔可以直接改 `main`。
6. 總策劃先檢查唔同任務有冇撞檔案，有就分拆或按先後處理。Actions 執行檢查，再由另一個人／AI 審核，最後由你批准合併。Actions 出錯唔好不停重試：可信短暫故障最多重試一次，Log 讀唔到就停低並索取錯誤資訊。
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
- 無論邊個 AI 寫嘅 Code，都要經獨立審查同實際 CI，唔可以自己豁免。

## 重要限制

- 使用個人帳戶嘅協作者要自行操作；呢個範本唔會自動控制任何其他 AI 服務帳戶。
- GitHub 連接工具嘅讀寫能力視乎平台功能及授權；唔可以假設所有 AI 都可以直接將程式碼 Push 上 GitHub。
- 絕對唔好將 API Key、密碼、Token 或生產資料寫入 GitHub、Issue 或 AI 提示詞。
- GitHub Free 私人 Repo 嘅強制 Branch Protection／審批能力可能受方案限制；請自行確認可用功能，唔好將普通 PR 當成無法繞過嘅安全關卡。

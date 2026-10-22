# 五 AI 開發系統：項目負責人啟動指南

呢份範本係為 **1 個 ChatGPT Plus（總策劃）+ 4 個由朋友操作嘅 ChatGPT Free** 而設計。

## 第一次使用（只需一次）

1. 將整個範本放入一個新 GitHub Repository；建議先設為 **Private**。
2. 喺 GitHub `Settings → General` 將 Repository 設定為 **Template repository**（需要足夠權限）。
3. 之後每次開始新軟件，只需按 **Use this template** 建立新 Repository，唔需要重新上傳整套規則。

## 每一個新軟件項目

1. 喺 `specs/project.md` 填寫目標、使用者、功能、非功能要求及成功標準。
2. 將 `agents/master.md` 同 `agents/launch-prompts.md` 入面 Master 啟動指令交畀你嘅 Plus；提供最新 `AGENTS.md`、需求、架構及 GitHub Issue（如果 AI 未能直接讀取 Repository，就手動提供內容）。
3. 由 Plus 建立／改善 `specs/architecture.md` 同埋各個 GitHub Issues；唔好一次過叫四個 AI 隨意寫 Code。
4. 邀請朋友加入新 Repo，每位朋友用自己嘅 ChatGPT Free，啟動時讀取 `AGENTS.md`、自己角色檔案、指定 Issue 及相關檔案。
5. 每個人用獨立 Git 分支，例如 `agent-a/issue-12-login-ui`，提交 Pull Request。
6. GitHub Actions 執行檢查；另一個人／AI 審核，必要時返工。最後由你批准合併。
7. 更新 `memory/STATE.md` 作為簡短項目快照；正式任務狀態仍以 GitHub Issues 為準。

## 每次新開 ChatGPT 對話

你唔需要重新上傳整個 Repo，但 ChatGPT **唔會自動知道** GitHub 最新版本。你要確保 AI 有權讀取或者實際提供：

- `AGENTS.md`
- 指定 `agents/*.md` 角色檔案
- 指定 GitHub Issue + 相關 `specs/` 文件
- 相關程式碼片段及最新測試資訊

一句啟動口令：**「請先核實你已取得上述檔案嘅最新內容；如果未能讀取，先講清楚欠缺乜。只處理指定 Issue，提交可驗證成果。」**

## 五個帳戶分工

- Plus 係總策劃兼首席工程師，優先做架構、難題、整合；必要時可以自己寫核心 Code。
- Free A–D 唔需要永久固定前端／後端；由總策劃按實際能力、依賴同限額分配。
- Plus 自己寫嘅 Code 都要經獨立審查同 CI，唔可以自己豁免。

## 重要限制

- 朋友要用各自帳戶親自操作；呢個範本唔會自動操控其他 ChatGPT 帳戶。
- GitHub Connector 嘅讀寫能力視乎可用功能及授權；唔可以假設 ChatGPT 一定能直接將程式碼 Push 上 GitHub。
- 絕對唔好將 API Key、密碼、Token 或生產資料寫入 GitHub、Issue 或 AI 提示詞。
- GitHub Free 私人 Repo 嘅強制 Branch Protection／審批能力可能受方案限制；請自行確認可用功能，唔好將普通 PR 當成無法繞過嘅安全關卡。

# AI Agent 開發與維護指南 (AGENTS.md)

本文件旨在提供給未來參與本專案開發、維護與重構的 AI Agent 參考，說明專案目的、分支管理規範，以及進行代碼變更時的注意事項。

---

## 1. 專案目的 (Project Purpose)
- 本專案為 **Flask 18小時教學課程範例庫** (`flask_18hr_YWT`)。
- 專案包含各式 Flask 章節教學範例、單元測試、模板及課堂練習檔。
- 目的在於提供學生實作練習（`practice`）以及講師參考解答（`ans`）。

---

## 2. 專案管理與架構規範 (Project Governance & Architecture)

### 雙分支管理機制
本專案採用 **雙分支同步** 架構：
- **`student` 分支**：學生練習專用分支。僅保留練習檔與基礎框架，解答檔（如 `*_ans.py`）已移除。
- **`ans` 分支**：講師解答分支。包含完整解答檔案（`*_ans.py`）與練習檔案。

### 命名規範 (Naming Conventions)
- **禁止使用括號**：所有檔名一律**禁止使用半角括號 `(` 或 `)`**，統一使用底線 `_` 連接。
  - 正確範例：`dynamic_routes_practice.py`
  - 錯誤範例：`dynamic_routes(practice).py`
- **拼寫正確性**：嚴禁出現 `parctice` 拼寫錯誤，統一使用 `practice`。
- **解答與練習檔對應**：
  - 練習檔：`*_practice.py` / `*_practice.html`
  - 解答檔：`*_ans.py` / `*_ans.html`

### 練習區塊標籤規範 (Practice Delimiters)
練習區塊邊界需使用統一格式之註解標籤（注意維持原有縮排）：
- **Python 程式檔 (`.py`)**：
  ```python
  # ========== practice start ==============
  # (學生實作區域)
  # ========== practice end ==============
  ```
- **HTML / Jinja2 模板檔 (`.html`)**：
  ```html
  <!-- practice start -->
  <!-- (學生實作區域) -->
  <!-- practice end -->
  ```

---

## 3. 修改專案時的注意事項 (Precautions for Modification)

1. **雙分支同步更新 (Dual-Branch Synchronization)**：
   - 任何系統性的修訂（如：註解標籤統一、前端 Bootstrap 6 規範更新、檔名重命名、文件更新等），**必須同時作用並提交於 `student` 與 `ans` 兩個分支**。

2. **切勿修復「故意留給學生的練習錯誤」**：
   - **`*_practice.py` 檔案**：裡面的空區塊、缺失程式碼或縮排屬故意留給學生的練習題，**切勿自動補齊或修復**。
   - **教學意圖的斷言或範例**：例如 `assert res == 21` 等故意保留的測試案例，屬於教學演示範例，**不得自行修正**。

3. **前端與 UI 規範 (Bootstrap 6 Standards)**：
   - 專案前端元件採用 **Bootstrap 6 (`v6.0.0-alpha.1`)** 規範。
   - 表單下拉選單 `<select class="form-select">` 必須包覆於 Bootstrap 6 新版 Field 元件 `<div class="form-field">` （或 `<div class="form-field mb-3">`）中。

4. **代碼變更與 Git 歷程**：
   - 重新命名檔案時，**必須使用 `git mv`** 以保存 Git 歷程。
   - 更新檔名時，需同時搜尋並更將程式碼中對應之字串與參照（如 `render_template`）一併更新。

# Stuck After Two Failures Template
# 用途：Worker 連續兩次失敗時，停下來向 ChatGPT 請教診斷
# ⚠️ 如果卡關原因已涉及任務類型切換（如 coding → OS / deployment / permissions / auth / session management），
#    應改用 strategy_shift_review.md，不要繼續只用此模板。

Worker 在同一個 subgoal 上連續失敗兩次，已停止執行，請協助診斷。

## 原始任務

{{原始任務描述}}

## 目前 Subgoal

{{目前嘗試達成的目標}}

## 是否涉及任務類型切換

{{是否涉及任務類型切換}}

## 第一次嘗試

- 做了什麼：{{第一次做法}}
- 結果：{{第一次結果}}
- 錯誤訊息：{{第一次錯誤}}

## 第二次嘗試

- 做了什麼：{{第二次做法}}
- 結果：{{第二次結果}}
- 錯誤訊息：{{第二次錯誤}}

## 目前已修改的檔案或狀態

{{變更清單}}

## Worker 目前假設

{{Worker 認為的原因}}

## 具體問題

{{Worker 想問的問題}}

---

請回覆：
1. 最可能的原因是什麼？
2. 應該先驗證什麼？
3. 下一步 1-3 個安全行動是什麼？
4. 哪些事情不要做？
5. 是否需要 rollback 或改變方向？

# Strategy Shift Review Template
# 用途：任務邊界或策略已改變，需要 supervisor 決策時使用

Worker 發現問題已從原始任務類型轉變為另一類問題，需要 supervisor 重新評估策略。

## 原始任務

{{原始任務描述}}

## 目前已完成的部分

{{目前已完成的部分}}

## 問題類型轉變

- 原本問題類型：{{原本問題類型}}
- 現在問題類型：{{現在問題類型}}

## 觸發停損的原因

{{觸發停損的原因}}

## 已嘗試的診斷

{{已嘗試的診斷}}

## 目前觀察到的現象

{{目前觀察到的現象}}

## Worker 的根因假設

{{Worker 的根因假設}}

## 可選策略

{{可選策略}}

## Worker 建議的下一步

{{Worker 建議的下一步}}

## 需要 supervisor 決策的問題

{{需要 supervisor 決策的問題}}

---

請回覆：
1. 是否同意這已經是 strategy shift / category shift？
2. 最可能的 root cause 類別是什麼？
3. 哪個策略應該優先？
4. 哪些事情不要再試？
5. 是否需要 rollback / freeze current working config？
6. 下一步 1-3 個安全行動是什麼？

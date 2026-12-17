---
max_turns: 8
tags: [modes, style, fidelity]
allowed_tools: [Skill]
---

幫我把這段 PR 說明改寫成精簡、工程師口吻的繁體中文：

本次更新全面梳理了相關邏輯，進行了若干優化，並確保不影響既有功能。針對結帳頁面重複送出訂單的問題，已完成相應的調整：送出按鈕點擊後即鎖定狀態，避免使用者重複下單。詳見 PR #418，相關設定見 config/checkout.ts。如有需要可再調整。

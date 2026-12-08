# Robbins & Cotran PBoD 精讀筆記

Robbins & Cotran *Pathologic Basis of Disease* 10th ed.（Kumar, Abbas, Aster, 2020）29 章的繁體中文精讀網站，英文術語保留，附原書圖片。

網站：<https://b101108063-ops.github.io/robkins/>

## 目錄結構

```
content/robkins/chapter_NN.md   各章筆記（NN = PBoD 章號）
data/parts.yaml                 首頁的 11 個系統分組
data/figures/chNN.json          原書圖片清單（檔名＋圖說），供 fig shortcode 使用
static/images/chNN/             從章節 PDF 裁切的原書圖片（WebP）
layouts/                        首頁、章節導覽、fig shortcode
assets/css/extended/            自訂樣式
themes/PaperMod/                主題（直接放在 repo，不是 submodule）
tools/                          圖片裁切與一次性整理腳本
docs/unplaced-figures.md        尚未放進正文的原書圖片清單
PROGRESS.md                     進度與待辦（新對話先讀這份）
```

## 各章寫作格式

- Front matter：`title`、`description`、`zh_title`、`chapter`、`weight`、`ShowToc`、`TocOpen`。
- 開頭 `## 章節導讀`，結尾 `## Summary`（或各節 `### Summary: …`）。
- H2 一律用「English（中文）」雙語標題，順序依原書；H3 以下自由，但不跳層（H2 下面直接接 H3）。
- 表格標題寫 `**表：標題**`，不標原書表號（舊版 Basic 的表號已移除）。
- 圖：`{{< fig "N.M" >}}`，放在相關段落的結尾。找不到對應段落的圖放在 `## 原書圖片` 區。
- 用台灣慣用字（睪丸、動脈…），不要簡體字。

## 本機建置

```bash
hugo server            # Hugo extended 0.146
hugo --panicOnWarning  # 跟 PR 檢查一樣；圖號找不到會失敗
```

push 到 `main` 會由 GitHub Actions 自動部署；PR 會先跑建置檢查。

## 工具

| 腳本 | 用途 |
|---|---|
| `tools/figures.py <pdf> <章號> <圖檔夾> <json>` | 從章節 PDF 偵測「Figure N.M」並裁切成 WebP |
| `tools/place_figs.py` | 依關鍵字自動把圖插進段落（**一次性**，已手動調整過，不要再整章重跑） |
| `tools/fix_bold.py` | 把 CommonMark 無法解析的中文粗體改成 `<strong>` |
| `tools/restructure.py` | Basic 24 章 → PBoD 29 章的拆分（一次性，已完成） |

章節 PDF 放在使用者電腦 `~/Downloads/Robbins Pathology (2020)_chapters/`，不進 repo。

# 這攤我的！

搶著付帳的手機網頁遊戲。九個親友輪流跟你搶帳單，把帳搶過來付掉。直式畫面、單手滑動。

有劇情九攤和結局、無盡的「續攤」，還有兩個人用一支手機玩的「雙人對搶」。

## 檔案

| 位置 | 內容 |
|---|---|
| `index.html`、`g.js`、`ui.css`、`a/` | 遊戲本體，直接放網站就能玩 |
| `source/src/` | 遊戲程式 |
| `source/art/` | 人物、場景、道具、海報、字型的產生程式 |
| `source/voice/` | 台詞和配音的產生程式 |
| `source/snd/` | 音樂和音效的產生程式 |
| `source/t/` | 自動測試（操作整關、量難度、檢查穿模） |

## 改完程式怎麼打包

```
cd source
npm install
npm run build
```

會直接更新外面的 `g.js`、`ui.css`、`index.html`。`g.js` 是打包出來的，不要直接改它。

主要程式：

- `acts.js`：九攤的玩法
- `play.js`：每一攤共用的計分、提示、卡片
- `foes.js`：對手資料
- `actor.js`、`mine.js`、`rig.js`、`avoid.js`：人物動作、你的手、骨架、避免穿模
- `duo.js`、`endless.js`、`ending.js`：雙人、續攤、結局

`source/art`、`voice`、`snd`、`t` 裡的程式寫死了原本電腦上的路徑（`/home/claude/...`），也需要另外準備人體模型資料、字型原檔和配音模型，不能直接執行。只改玩法用不到它們。

畫面上如果出現新的字，字型檔 `a/kt.woff2`、`a/nb.woff2`、`a/rg.woff2` 也要重做（`source/art/fonts.py`），不然新字會變成手機內建的字型。

## 改的時候要守的規矩

- 不可以穿模。手、手腕不能折成 90 度。
- 易玩難精。看不懂怎麼玩、沒有提示，都算壞掉。

## 用到的東西

- [three.js](https://threejs.org/)（MIT）
- 人物底模：[MakeHuman](http://www.makehumancommunity.org/)（CC0）
- 字型：Reggae One、Noto Sans TC、霞鶩文楷 TC（SIL Open Font License 1.1），只留遊戲用到的字
- 配音：VoxCPM2 合成
- 工讀生的站姿、阿姨的跑步：[CMU Graphics Lab Motion Capture Database](http://mocap.cs.cmu.edu/)，真人動作捕捉

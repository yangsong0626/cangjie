# 仓颉 · Cangjie (活字消消乐)

> A Neo-Chinese ceramic movable-type Hanzi puzzle game — play classic **radical-to-character match** or the new two-stage **radical → character → compound word** synthesis mode.

一盘现代瓷玉活字，支持两种玩法自由切换：
- **拼字组词（新玩法）**：相邻偏旁先合二为一化作**金玉成字砖**留在格中（如 `氵` + `可` → `河`），再把两枚成字砖按顺序滑到一起组成双字词语（如 `杏` + `花` → `杏花`）方能消除，并支持自动连成词与词卷收集。
- **拼字消除（经典）**：相邻两枚偏旁按**左前右后 / 上前下后**拼出真字即刻消除，字落五行字卷。

**▶ 在线玩 / Play Now：** https://yangsong0626.github.io/cangjie/  
**⚔️ 姊妹作（动作接字版）：** [接字斩妖 · Radical Strike](https://yangsong0626.github.io/jiezi/)  
（支持 PWA 安装到手机/平板主屏幕，零追踪、离线可玩）

---

## 核心特色

- **新中式青瓷 / 曜石双主题**：现代白玉瓷砖键帽、宋瓷雅色五行底标与一键日夜切换（`随系统 / 墨夜 / 素瓷`）。
- **双阶组词玩法**：内置 3,744 个精选现代汉语双字词，拼字后化作带朱砂印点的金玉成字砖留在盘中；按住成字砖自动高亮盘面可搭档字，系统智能补给搭档所需偏旁并支持重力自动连成词。
- **结构顺序严谨**：横拼左先右后，竖拼上先下后（`氵` 在 `可` 左边或上边 → `河`，倒过来不成字；成词同理）。
- **无血条、纯节奏博弈**：字盘不断从底部升行，消词还可回退压力条；连消最高 8× 分数，卡住 7 秒自动轻点提示一步可走。
- **五档进阶字池与双页图鉴**：蒙学 / 童试 / 乡试 / 会试 / 殿试五级递进，随时翻阅 **字卷** 与 **词卷** 进度。
- **洁净室字表（无 GPL）**：全部拆字数据原创手写并经 Unicode Unihan 笔画守恒与康熙部首校验，详见 [NOTICE.md](NOTICE.md)。

---

## 本地运行

```bash
python3 -m http.server 8735
```

打开 http://localhost:8735/ 即可游玩。

## 授权 / License

本项目代码与原创拆字表采用 [MIT License](LICENSE) 开源；第三方数据与字体说明见 [NOTICE.md](NOTICE.md)。

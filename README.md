# 仓颉 · Cangjie (活字消消乐)

> A woodblock movable-type Chinese character match-puzzle game — slide adjacent radicals to forge authentic Hanzi before the rising tray reaches the top.

一盘活字。偏旁从底下不断顶上来，划一下换位置——只要相邻两枚偏旁**按正确顺序（左前右后、上前下后）**正好拼成一个真字，它们就立刻化掉，字落进你的五行字卷。

**▶ 在线玩 / Play Now：** https://yangsong0626.github.io/cangjie/  
**⚔️ 姊妹作（动作接字版）：** [接字斩妖 · Radical Strike](https://yangsong0626.github.io/jiezi/)  
（支持 PWA 安装到手机/平板主屏幕，零追踪、离线可玩）

---

## 核心特色

- **活字印刷手感**：程序烘焙的木活字肌理与宣纸案面（自适应浅色宣纸 / 深色乌金双主题），字身沾墨、刀口留光。
- **结构顺序严谨**：横拼左先右后，竖拼上先下后（`氵` 在 `可` 左边或上边 → `河`，倒过来不成字）。
- **无血条、纯节奏博弈**：字盘不断从底部升行，消得比顶得快就能活下去；连消最高 8× 分数，卡住 7 秒自动轻点提示一步可走。
- **五档进阶字池**：蒙学 / 童试 / 乡试 / 会试 / 殿试，从 100% 一级常用字逐步深入到 560+ 字的高难度活字盘。
- **洁净室字表（无 GPL）**：全部拆字数据原创手写并经 Unicode Unihan 笔画守恒与康熙部首校验，详见 [NOTICE.md](NOTICE.md)。

---

## 本地运行

```bash
python3 -m http.server 8735
```

打开 http://localhost:8735/ 即可游玩。

## 授权 / License

本项目代码与原创拆字表采用 [MIT License](LICENSE) 开源；第三方数据与字体说明见 [NOTICE.md](NOTICE.md)。

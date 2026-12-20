"""《仓颉》自动试玩。

    pip install playwright && python -m playwright install chromium
    python tests/playtest.py              # 冒烟 + 截图 + 每档机器人 12 局
    python tests/playtest.py --games 30 --think 2.0

机器人用游戏自己的 allMoves() 当大脑：每步「想」--think 秒（这段时间偏旁照样往上顶），
挑一次能消最多的那步走，没步可走就洗牌。跳过画面直接跑逻辑，几分钟能打几十局。
它不是人：看各档之间的落差、看改动前后的变化，别把绝对数当玩家体验。
有脚本报错时退出码非 0。报告写在 tests/out/report.md。
"""
import argparse, asyncio, functools, http.server, json, pathlib, sys, threading

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "tests" / "out"
NAMES = ["蒙学", "童试", "乡试", "会试", "殿试"]

SIM = r"""
async ({lv, games, thinkSec, maxMoves, mode}) => {
  const st = window.setTimeout; window.setTimeout = (f) => { f(); return 0; };
  MODE = mode;
  /* 组词模式里，成字砖之间挪一下凑成词也是一步 */
  const wordMoves = () => {
    const out = [];
    if (G.mode !== "word" || typeof findBoardWords !== "function") return out;
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) for (const d of [[1,0],[0,1]]) {
      const bx = x+d[0], by = y+d[1], A = at(x,y), B = at(bx,by);
      if (!A || !B || (A.kind !== "char" && B.kind !== "char")) continue;
      put(x,y,B); put(bx,by,A);
      const n = findBoardWords().length;
      put(x,y,A); put(bx,by,B);
      if (n) out.push({a:{x,y}, b:{x:bx,y:by}, got:new Array(2*n)});
    }
    return out;
  };
  const res = [];
  try {
    for (let g = 0; g < games; g++) {
      newGame(lv); cancelAnimationFrame(raf);
      let moves = 0, sec = 0, stuck = 0;
      while (!G.over && moves < maxMoves) {
        G.riseT += thinkSec; sec += thinkSec;
        G.riseEvery = Math.max(7, G.L.rise - G.score/1400);
        while (G.riseT >= G.riseEvery && !G.over) { G.riseT -= G.riseEvery; riseRow(); }
        if (G.over) break;
        const ms = allMoves().concat(wordMoves());
        if (!ms.length) { stuck++; if (G.shuf > 0) shuffle(); continue; }
        ms.sort((a, b) => b.got.length - a.got.length);
        swap(ms[0].a, ms[0].b); moves++;
      }
      res.push({moves, min: +(sec/60).toFixed(1), score: G.score, made: G.made.length, stuck, cap: G.over ? 0 : 1});
    }
  } finally { window.setTimeout = st; }
  return res;
}
"""

def serve():
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}"

def summ(rows, k):
    v = sorted(r[k] for r in rows); return sum(v)/len(v), v[len(v)//2]

async def main(a):
    from playwright.async_api import async_playwright
    OUT.mkdir(parents=True, exist_ok=True)
    srv, base = serve(); errs = []; rep = {}
    async with async_playwright() as p:
        br = await p.chromium.launch()
        pg = await br.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(base + "/?notut"); await pg.wait_for_timeout(1000)
        await pg.screenshot(path=OUT / "title.png")
        await pg.evaluate("newGame(0)"); await pg.wait_for_timeout(800)
        await pg.screenshot(path=OUT / "board.png")
        for lv in range(5):
            for mode in a.modes.split(","):
                rows = await pg.evaluate(SIM, {"lv": lv, "games": a.games, "thinkSec": a.think, "maxMoves": 400, "mode": mode})
                rep[f"{'组词' if mode=='word' else '单字'} · {NAMES[lv]}"] = rows
        await br.close()
    srv.shutdown()
    md = [f"# 仓颉自动试玩\n\n每档 {a.games} 局，机器人每步想 {a.think} 秒，挑消得最多那步。\n",
          "| 玩法 · 难度 | 撑住分钟中位 | 撑住步数中位 | 得分均值 | 拼字均值 | 无步可走次数均值 | 打满 400 步 |",
          "|---|---|---|---|---|---|---|"]
    for n, rows in rep.items():
        md.append(f"| {n} | {summ(rows,'min')[1]} | {summ(rows,'moves')[1]} | {summ(rows,'score')[0]:.0f} | "
                  f"{summ(rows,'made')[0]:.1f} | {summ(rows,'stuck')[0]:.1f} | {summ(rows,'cap')[0]*100:.0f}% |")
    md.append("\n## 问题\n\n" + ("\n".join("- " + e for e in errs) if errs else "没有脚本报错。"))
    (OUT / "report.md").write_text("\n".join(md) + "\n", "utf-8")
    (OUT / "report.json").write_text(json.dumps(rep, ensure_ascii=False), "utf-8")
    print("\n".join(md)); return 1 if errs else 0

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--games", type=int, default=12)
    ap.add_argument("--think", type=float, default=2.5)
    ap.add_argument("--modes", default="word,char", help="word=组词（默认玩法），char=单字")
    sys.exit(asyncio.run(main(ap.parse_args())))

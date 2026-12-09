# 工作流 · 一格一推

## 一　写一格

1. `book/MZ###-<卷名>·<篇名>.md`：十四节，`## ` 恰 14 行，`**` 必成对，不用弯引号，不用外文。
2. 图一：`assets/story/mz###a.html`（论式图或故事图），`DATA["mz###a"]=dict(...)` 插入 `scripts/build_story_mz.py` 的 DATA 区（在 `if __name__ == "__main__":` 之前）。
3. 图二：`assets/fig/mz###b-<slug>.svg`，由 `scripts/gen_mz_fig.py` 的 `fig()` 生成。

## 二　出图

```bash
python3 scripts/build_story_mz.py mz###a          # 故事图／论式图
python3 - <<'P'                                   # 义理图（在仓根）
import sys; sys.path.insert(0,'scripts')
from gen_mz_fig import fig
fig("mz###","<slug>","<题>","<导读>",[("<h>","<t>")]*3,"<列表题>",["<行>"]*4,["<h>","<t>","<s>"],"<注>","<断语>","<章号>")
P
```

`fig()` 自写 SVG 并打印字节、返回 None；渲 PNG 目检须读回 SVG 再 `cairosvg.svg2png(output_width=1140)`。

## 三　发布一格

```bash
python3 scripts/mz_publish.py --cid mz### --ver 0.1.N --name "<篇名>" \
  --duan "<断语>" --slug "<slug>" --acts <段数> --note "要点；要点"
```

脚本做：前置校验（母本 14 节／两图在）→ 写 VERSION → CHANGELOG 幂等插条 → 构建四件套 → 门禁 `gate.py` ＋ `check_layout.py` → commit → push。

## 四　回链接（五类，缺一不可）

1. 单篇页 `https://q1z2q3-debug.github.io/daokedao-mozi/ch/mz###.html`
2. 图一 `…/fig/mz###a.html`
3. 图二 `…/assets/fig/mz###b-<slug>.svg`
4. GitHub 源文 `https://raw.githubusercontent.com/q1z2q3-debug/daokedao-mozi/main/book/ascii/MZ###.md`
5. 卷本页 `…/book.html`

Pages 首发常 503，等 90–150 秒再复核。

## 五　总站同步

总站仓 `/home/user/Doubao/chats/38450693190946306/runze-daokedao`：`build.py` 加墨子条目（`key="mozi"`、`no="19"`、ver／chars／extra），`python3 build.py` 后 commit＋push。

`scripts/mz_sync_site.py` 为同机脚本，参数 `--ver --chars-num --xiang --entry --cid [--tail]`；换书后其「extra 末条」定位须按墨子题串调整。

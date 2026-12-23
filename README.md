<!-- mcp-name: io.github.tanbopiao/zongyuan-chronicle -->
# 宗源编年史 · 时序记事册 · zongyuan-chronicle

> 铭文：编年有序，事件不湮

## English

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
**Event Chronicle** (`zongyuan-chronicle`) is a lightweight MCP (Model Context Protocol) server from the Daotong tool family. An append-only event log for agents — query by time range, get chronological summaries. 事件按序入册，追加不改；按起止期取事；编年摘要归并。 Pure Python standard library, zero dependencies, stdio transport.

### Install

```bash
pip install zongyuan-chronicle
```

### Run as MCP server (stdio)

```bash
zongyuan-chronicle-mcp
```

### Use as a library

```python
from zongyuan_chronicle.core import chronicle, timeline, annal
```

### Tools

| Tool | Input | Output |
| --- | --- | --- |
| `chronicle` | event payload | appended entry |
| `timeline` | start, end | events in period |
| `annal` | — | chronological summary |

## 逻辑本体

事件带时序入册，追加不改；按期取事；编年摘要按序归并。

## 架构

```
编年册（append-only 事件流）
  ├─ 记事 chronicle：事件按序入册
  ├─ 取事 timeline：按起止期取事
  └─ 摘要 annal：按序归并成编年摘要
```

## 算子注册

- `chronicle`
- `timeline`
- `annal`

<!-- ECOSYSTEM:START -->
---
**生态导航**：本作品属于 [元枢工具货架](https://github.com/tanbopiao)（32 件 MCP，自动聚合）。
同门：[tanze](https://github.com/tanbopiao/tanze)（深研） · [pialuo](https://github.com/tanbopiao/pialuo)（网页提取） · [wengu](https://github.com/tanbopiao/wengu)（跨会话记忆） · [jiwei](https://github.com/tanbopiao/jiwei)（像素特效） · [constraint-runtime](https://github.com/tanbopiao/constraint-runtime)（约束治理） · [agent-eval-engine](https://github.com/tanbopiao/agent-eval-engine)（可验证评测） · [全部作品](https://github.com/tanbopiao)
<!-- ECOSYSTEM:END -->

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is zongyuan-chronicle?**
宗源编年史 · 时序记事册 · zongyuan-chronicle (zongyuan-chronicle) — bash pip install zongyuan-chronicle. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
pip install zongyuan-chronicle
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)

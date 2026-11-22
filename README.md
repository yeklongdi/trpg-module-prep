# 读模组与带团资料整理

把 DND、COC 等跑团模组原文一次加工成互联、具名、可朗读、数值可追溯的五目录带团资料。默认主技能：`skills/trpg-module-prep`（已升级为成稿版，与 `skills/trpg-campaign-docs` 同步）。

它包含五条硬规则、按需阅读的参考规范，以及原文抽取、术语台账、白板双向互链和只读校验脚本。实际内容整理与语境判断由调用技能的 AI 完成；脚本负责抽取、机械替换、白板建链与结构/数值验收。

## 最近更新

### 2026-11-23｜`skills/trpg-module-prep` 升级替换为最新成稿版
- **替换升级 `skills/trpg-module-prep`**：将原早期版本的 `skills/trpg-module-prep` 全面替换为最新成稿版（整合 `intake.py`、`terms.py`、`canvas_link.py`、`check_campaign.py` 与完整 6 份 `references/`、17 项自动化测试），并将技能名与安装/调用示例统一为 `$trpg-module-prep`。
- **保留兼容别名 `skills/trpg-campaign-docs`**：继续保留 `skills/trpg-campaign-docs/`（内容与 `skills/trpg-module-prep` 同步，仅供已安装 `$trpg-campaign-docs` 的用户平滑兼容）。
- **同步仓库测试与文档**：更新根目录 `README.md` 与 `tests/test_repo_skills.py`，统一从根目录运行全部技能测试。

### 2026-11-13｜`trpg-campaign-docs` 正式合入 `main` 并新增白板与文字流程双向互链
- **合入成稿版与白板互链**：合并 [PR #1](https://github.com/yeklongdi/trpg-module-prep/pull/1) 至 `main`，新增 `scripts/canvas_link.py` 支持从《流程（文字）》的 Mermaid 或缩进大纲生成 `.canvas` 白板（`--create`）、在卡片顶部写入大号 Obsidian 双链并补齐正文回链，支持 `--tidy-layout` 防遮挡排版。

## 使用

安装后，在 Codex 输入：

```text
使用 $trpg-module-prep 整理我提供的模组。
原文路径：填写实际路径
输出位置：填写模组根目录
规则与版本：DND 5e 2014 / COC 7e / 其他
整理范围：全部模组，或指定章节／资料类别
保留已有手工修改，完成五目录资料、来源追溯、数值与引用核对。
```

继续更新时说明要修改的章节、对象或资料类别，技能会同步受影响的索引与引用，并按 `模组/加工进度.json` 续跑。

## 安装

可以在 Codex 中让内置安装技能处理这个仓库：

```text
使用 $skill-installer 从 https://github.com/yeklongdi/trpg-module-prep 安装 skills/trpg-module-prep。
```

也可以将本仓库的 `skills/trpg-module-prep` 文件夹复制到项目的 `.agents/skills/trpg-module-prep`（或本地技能目录），保留整个目录。如果原有工作流已使用 `$trpg-campaign-docs`，也可继续安装 `skills/trpg-campaign-docs`（两者功能与规范同步）。

## 五条硬规则与固定结构

1. **表达层可写，信息层禁止**：只写可观察的感官层与口语台词，不新增事实、动机、秘密、能力、线索。
2. **原文只读**：`模组/原文/` 由 `scripts/intake.py` 生成，此后不动。
3. **保留规则数值**：按整理范围保留原文骰式、DC、属性、价格与次数，新增数值必须在总索引【新增数值】写明来源。
4. **正文不改句**：`模组/正文.md` 只做术语替换；口语润色写在 CG 和台词里，并保留标题锚点与链接目标。
5. **结构不动**：固定五目录加 `模组总索引.md`，不新增顶层目录，不按单个实体拆文件。

```text
模组名/
├─ 带团文档/第01章 章名/
│  ├─ 模组名 第01章 章名 流程（文字）.md（含 Mermaid / 缩进路线与场景速查）
│  ├─ 模组名 第01章 章名 流程（白板）.canvas（可选，可用 canvas_link.py 生成或互链）
│  └─ 模组名 第01章 章名 主持CG.md
├─ 怪物/   模组名 怪物数据.md · 模组名 怪物描述.md
├─ 模组/   原文/（只读）· 正文.md · 术语表.md · 术语台账.json · 加工进度.json
├─ 资料附件/  地图 · 立绘 · 备份 · 外部资料
├─ npc/    模组名 NPC人设.md · NPC数据.md · NPC任务与地点.md
└─ 模组总索引.md
```

## 仓库内容

| 路径 | 用途 |
| --- | --- |
| `skills/trpg-module-prep/SKILL.md` | 主技能执行入口、五条硬规则、分步流程与交付要求 |
| `skills/trpg-module-prep/README.md` | 技能简明说明、脚本速查与边界说明 |
| `skills/trpg-module-prep/agents/openai.yaml` | 技能名称、简介与默认调用提示 |
| `skills/trpg-module-prep/references/intake-and-extraction.md` | 原文抽取、PyMuPDF 版面还原与降级路径 |
| `skills/trpg-module-prep/references/terms.md` | 术语台账规范与可念性要求 |
| `skills/trpg-module-prep/references/structure-and-index.md` | 五目录、总索引、具名标题与内部引用 |
| `skills/trpg-module-prep/references/chapters-and-cg.md` | 章节路线、白板双向互链与逐场景主持 CG |
| `skills/trpg-module-prep/references/npc-and-monsters.md` | NPC 六字段、五场景台词、各形态外貌、怪物及遭遇 |
| `skills/trpg-module-prep/references/fidelity-and-check.md` | 数值保真、来源追溯与验收口径 |
| `skills/trpg-module-prep/scripts/intake.py` | 原文抽取与版面清洗，产出 `模组/原文/` |
| `skills/trpg-module-prep/scripts/terms.py` | 术语台账管理、跨产物替换（自动备份/可 `undo`）与长句扫描 |
| `skills/trpg-module-prep/scripts/canvas_link.py` | 按文字路线新建 `.canvas` 白板并建立双向 Obsidian 跳转双链 |
| `skills/trpg-module-prep/scripts/check_campaign.py` | 只读验收：结构、规则数值、术语、字段、引用（支持 `--chapter`） |
| `skills/trpg-module-prep/tests/test_pipeline.py` | 全流程自动化测试用例（抽取、术语、白板、分章校验） |
| `skills/trpg-campaign-docs/` | 兼容同步版本（与 `skills/trpg-module-prep` 内容一致，保留 `$trpg-campaign-docs` 名称） |
| `workflow/读模组工具流.canvas` | 去掉个人机器路径的可视工作流 |
| `tests/test_repo_skills.py` | 仓库根测试入口，运行技能全流程测试 |

## 校验与测试

在仓库根目录执行校验脚本或单元测试（Python 3.9+；PDF 版面还原可选安装 `pymupdf`）：

```powershell
python skills/trpg-module-prep/scripts/check_campaign.py "实际模组根目录"
python skills/trpg-module-prep/scripts/check_campaign.py "实际模组根目录" --chapter "第01章 雾港" --source-lines 12-30 --json
python -m unittest discover -s tests -v
```

`check_campaign.py` 退出码：0 为通过，1 为发现问题，2 为输入或读取失败。脚本只输出到终端，不修改模组文件。

仓库只包含通用技能、格式示例、虚构测试和工作流，不包含任何模组正文、个人笔记或个人机器绝对路径。

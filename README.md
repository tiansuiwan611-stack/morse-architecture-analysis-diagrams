# 摩斯建筑分析图 Skill

把建筑项目前期分析从“临场写提示词”变成一条可追溯的工作流：先收集项目资料，再匹配一个有来源的分析图母版，最后生成并留存完整提示词与验收记录。

它不做建筑概念、形体、立面或材料方案；只服务于建筑、城市设计、景观与空间研究的前期分析图。

> 核心规则：**没有精确母版，不生成；母版固定结构，不因项目重写。**

## 你会得到什么

- 一套从任务书、场地与参考资料出发的项目分析图工作流。
- 一组自带输入契约的分析图母版：每张图都能回查来源、允许替换的变量与固定构图。
- 每个项目的一份上下文、最终提示词与生成记录，方便复盘和继续迭代。
- 明确的拒绝机制：当“到达流线”“三层步行空间”等需求没有对应母版时，Skill 会停在路由阶段，而不是拼凑出一张貌似合理但无来源的图。

## 适合谁

建筑学、城市设计、景观与空间研究的学生和设计师：手上有任务书、场地资料、图纸或截图，需要在方案设计前完成区位、历史、人群、交通、生态、界面等分析表达。

## 第一次怎么用

安装后，在 Codex 对话框直接说：

```text
使用 $morse-architecture-analysis-diagrams，带我开始一个新项目。
```

Skill 不会立刻出图，而会先引导你补齐资料。准备这些内容即可：

| 优先级 | 上传内容 | 用途 |
| --- | --- | --- |
| 必需 | 任务书、设计要求或项目说明 | 确定分析范围与硬约束 |
| 必需 | 区位图、卫星图、总图或红线范围之一 | 锁定场地与空间对象 |
| 建议 | 图纸、模型截图、现状照片、已有汇报页 | 识别真实场地条件与已有判断 |
| 可选 | 希望靠近的分析图参考图 | 反推或匹配可复用的视觉母版 |

随后补一句本轮问题，例如“先做历史和人群分析”或“只判断交通可达性”。Skill 会先告诉你哪些内容存在精确母版；只有任务书、场地资料和母版同时成立，才进入生成。

## 一次完整工作流

```text
项目资料 → 项目上下文 → 精确母版匹配 → 适配合同 → 最终提示词 → 生成与结构验收
```

1. 读取任务书、场地资料、图纸、截图、文字说明和参考图。
2. 区分已知事实、视觉证据、合理推断与缺失信息。
3. 从统一母版目录按分析判断、证据类型、核心构图和硬约束进行精确匹配。
4. 只替换母版 YAML 合同中允许的项目变量；不改比例、阅读顺序、构图骨架、线条语言、图层关系和标注语法。
5. 在生成前保存母版来源、适配合同与逐字执行提示词；生成后按合同验收，只保留通过的图。

## 使用示例

```text
使用 $morse-architecture-analysis-diagrams：
我上传了任务书、卫星图和总图。当前只做前期分析，不进入建筑概念和形体设计。
请先判断“历史演进”和“人群”各自是否有精确母版；只有有来源的内容才生成。
```

深圳湾虚拟项目的完整资料、提示词、生成记录与结果图见：[示例](examples/shenzhen-bay-history/README.md)。

## 安装

把下面这句话发给支持 Agent Skills 的 Codex 或其他 AI Agent：

```text
请安装这个 Skill：https://github.com/tiansuiwan611-stack/morse-architecture-analysis-diagrams
```

也可以手动安装。

Windows PowerShell：

```powershell
git clone https://github.com/tiansuiwan611-stack/morse-architecture-analysis-diagrams.git
Set-Location .\morse-architecture-analysis-diagrams
.\scripts\install.ps1
```

macOS / Linux：

```bash
git clone https://github.com/tiansuiwan611-stack/morse-architecture-analysis-diagrams.git
cd morse-architecture-analysis-diagrams
./scripts/install.sh
```

安装到 Codex Skills 目录后，重启 Codex 即可使用 `$morse-architecture-analysis-diagrams`。

## 目录与质量检查

| 位置 | 内容 |
| --- | --- |
| `references/prompt-library/` | 唯一正式母版目录、输入契约与预览图 |
| `examples/` | 可复现的虚拟项目示例 |
| `tests/` | 母版路由与拒绝生成的回归案例 |
| `scripts/` | 项目初始化、安装与母版目录校验 |

提交前运行：

```bash
python scripts/quick_validate.py
python -m unittest discover -s tests -v
```

GitHub Actions 会对每次提交执行同样的校验。

## 母版贡献规则

新母版不能以“主题相似”为由加入。请同时提交：母版正文、YAML 输入合同、预览图、目录登记和回归案例。项目化生成的提示词不能覆盖或替代母版原文。

## 授权

本仓库采用 [MIT License](LICENSE)。使用或改编母提示词时，请保留原仓库链接与署名说明。

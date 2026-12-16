# 个人工作台工厂 · personal-workplace-builder

在 Codex 里说一句你想解决的问题，先看可操作的原型，确认后再开发、验证并加入本地工作台中心。子智能体按任务分工。小修复可以直接处理。

## 开始使用

已安装时，直接在 Codex 发消息。

```text
$personal-workplace-builder 帮我做一个学习工作台，把教材、随堂笔记、错题和复习进度放在一起。
```

打开预览后回复“按方案做”，或者“把目录移到左边，其他按方案做”。需要时补充自己的资料。实际的专业结论应附来源，无法核实的内容标明待核实。

[中文使用说明](使用说明.txt) · [Skill 入口](skills/personal-workplace-builder/SKILL.md) · [工作台中心](skills/personal-workplace-builder/references/center.md)

## 换电脑安装

在有 skill-installer 的 Codex 里发送以下消息，安装后从下一轮使用。

```text
$skill-installer 请从 GitHub 仓库 07wen07-arch/personal-workplace-builder 的 skills/personal-workplace-builder 目录安装 Skill。
```

也可将仓库中 skills/personal-workplace-builder 整个目录放入本机 Codex 的 skills 目录。保留已有同名目录，先比较版本再更新。中心脚本只用 Python 3.10+ 标准库。

## 维护

仓库只分发工作流、模板和脚本。项目、偏好和备份保存在用户本地。中心为静态索引，在线服务和桌面程序按各自的启动说明使用。运行 `python -m unittest discover -s tests` 可在临时目录测试登记、更新和备份。

工作流依据本仓库中的 [分工规则](skills/personal-workplace-builder/references/workflow.md) 和 [验收清单](skills/personal-workplace-builder/references/acceptance.md)。平台文档参见 [Codex Skills](https://developers.openai.com/codex/skills/) 和 [Subagents](https://developers.openai.com/codex/subagents/)。

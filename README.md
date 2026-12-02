# Lucy's Skills

用于存放和沉淀个人零散的 AI Agent Skills（适配 Antigravity、Claude Code、Codex 等遵循 `SKILL.md` 规范的 Agent）。

## 目录结构

```text
lucys-skills/
├── README.md
└── skills/
    └── <skill-name>/
        ├── SKILL.md          # 必需：包含 YAML frontmatter (name, description) 与完整指令
        ├── scripts/          # 可选：辅助脚本
        ├── references/       # 可选：参考文档
        └── assets/           # 可选：模板或静态资源
```

## 使用方式

将某个 skill 软链到本机 Agent 的全局 skills 目录即可生效（示例）：

```bash
# Antigravity
ln -s "$(pwd)/skills/<skill-name>" ~/.gemini/config/skills/<skill-name>

# 通用 Agent skills 目录
ln -s "$(pwd)/skills/<skill-name>" ~/.agents/skills/<skill-name>
```

## 已收录 Skills

| Skill | 简介 |
| --- | --- |
| *(待添加)* | - |

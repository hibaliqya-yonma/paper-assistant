# Paper Assistant

🧠 AI 驱动的科研论文分析与复现助手

从论文发现 → 深度分析 → 代码生成 → 辅助写作，全流程自动化。

## ✨ 功能特性

- 📄 **论文解析**：支持 PDF/URL，提取结构化信息
- 🔍 **智能分析**：识别核心创新、方法细节、实验设计
- 💻 **代码生成**：将论文方法转换为可运行代码
- 📝 **写作辅助**：生成文献综述、LaTeX 模板
- 🌐 **多模型支持**：OpenAI、Claude、本地模型

## 🚀 快速开始

### 安装

```bash
git clone https://github.com/hibaliqya-yonma/paper-assistant.git
cd paper-assistant
pip install -r requirements.txt
```

### 配置

复制 `.env.example` 为 `.env`，填入你的 API Key：

```bash
cp .env.example .env
# 编辑 .env 文件
```

### 使用

```bash
# 分析单篇论文
python -m src.analyzer.cli --pdf path/to/paper.pdf

# 分析 arXiv 论文
python -m src.analyzer.cli --arxiv 2401.12345
```

## 📁 项目结构

```
paper-assistant/
├── src/
│   ├── fetcher/      # 论文获取模块
│   ├── analyzer/     # 论文分析核心
│   ├── generator/    # 代码生成器
│   ├── writer/       # 写作辅助
│   └── web/          # Web 界面（可选）
├── config/           # 配置文件
├── tests/            # 测试
├── docs/             # 文档
└── examples/         # 示例
```

## 🎯 路线图

- [x] MVP：PDF 论文分析器
- [ ] 支持更多论文源（PubMed、IEEE、ACL）
- [ ] 代码生成与验证
- [ ] 文献综述自动生成
- [ ] Web 界面

## 📄 License

MIT

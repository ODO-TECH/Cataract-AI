# Cataract AI

面向问题的多模态视觉路由 Skill，在 OCR、视觉语言模型和文档解析之间选择最准确且成本最低的处理链路。

Cataract AI 不会把每张图片都交给通用视觉模型，而是根据用户问题选择合适的工具：使用 PaddleOCR v6 处理精确文字，使用 MinerU 处理复杂文档，使用 Qwen3-VL 或其他 OpenAI 兼容视觉接口处理场景理解和视觉推理。

English documentation: [README.md](README.md)

## 功能

- 将精确转写、字段提取和数字识别交给 OCR。
- 将 PDF、扫描件、表格、公式和阅读顺序交给 MinerU。
- 将目标检测、计数、颜色、空间关系、界面和构图分析交给 VL。
- 对需要文字和视觉上下文的问题组合使用 OCR 与 VL。
- 保留边界框、置信度、实体关系和不确定项，方便后续复核。
- 支持可配置的 OpenAI 兼容 `base_url`，包括硅基流动接口。

## 默认服务

- VL：硅基流动 `Qwen/Qwen3-VL-30B-A3B-Instruct`（模型 ID 可修改）。
- OCR：本地 PaddleOCR v6。
- 文档解析：安装 MinerU 后自动接入或通过命令配置。

## 安装与配置

将此 Skill 复制到 Codex 的 skills 目录，或在开发时直接使用仓库目录。运行配置向导：

```powershell
python scripts/configure.py
```

配置向导会询问 VL 接口地址、模型名、API Key、PaddleOCR 命令和 MinerU 命令。本地配置默认写入 `~/.noCataract.json`，不会提交到 Git。也可以使用配置向导指定的环境变量提供 API Key。

直接调用 VL 接口：

```powershell
$env:SILICONFLOW_API_KEY = "your-key"
python scripts/openai_vision.py .\image.png "请统计黑板上的青蛙数量，只返回数量和置信度。"
```

只要服务实现 OpenAI Chat Completions 的图片输入格式，就可以通过修改 `base_url` 和 `model` 接入。

## 路由示例

| 用户问题 | 使用链路 |
| --- | --- |
| “图片上写了什么？” | PaddleOCR |
| “扫描表格中谁不及格？” | MinerU/OCR + 表格结构解析 |
| “女孩画了几只青蛙？” | VL 目标检测与计数 |
| “她手里的笔是什么颜色？” | 场景索引 + VL 局部识别 |
| “这张图适合做表情包吗？” | VL 全局构图分析 |

## 项目结构

```text
SKILL.md                 Skill 说明和路由规则
agents/openai.yaml       Codex 界面元数据
scripts/configure.py     交互式本地配置脚本
scripts/openai_vision.py OpenAI 兼容 VL 请求脚本
references/providers.md  服务商和集成说明
```

## 安全说明

不要提交 API Key、本地服务配置或 Python 缓存文件。`.gitignore` 已排除这些内容。如果密钥意外公开，请立即撤销并重新生成。

## 许可证

MIT License，详见 [LICENSE](LICENSE)。

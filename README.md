# UI Design Skills Kit

**把参考选型、视觉探索、图像素材和 GSAP 动效整理到一个可安装、可复用的 UI / HTML 设计工具包。**

适合个人网站、作品集、产品页面和业务原型：先明确任务，选定视觉方向，做出可操作页面，再通过浏览器精修与交付。中文说明，保留上游技能文件与许可。

## 四项能力

| 能力 | 包内内容 | 用途 |
| --- | --- | --- |
| 设计参考 | `design-md-selector` | 从 awesome-design-md 中筛选布局、配色和字体参考 |
| 视觉探索 | `ui-ideation` → 官方 `product-design:ideate` | 比较视觉方案；官方插件需另外安装 |
| 图像素材 | `imagegen` | 制作封面、背景、主视觉与图片变体 |
| 页面动效 | `gsap-core` + `gsap-react` | 页面过渡、鼠标反馈和 React 动画管理 |

另含 `ui-design-kit` 统一调用入口。四项能力共对应六个技能目录。

**包内包含四个原始技能目录、一个官方插件连接入口及一个组合入口。Product Design 标注为 Proprietary，因此不复制其源码；安装本包不会自动安装该插件。**

## 安装

下载仓库 ZIP 并解压，在仓库目录中运行：

```powershell
# 先查看计划安装的内容
.\install.ps1 -DryRun
# 安装到 CODEX_HOME/skills，默认 ~/.codex/skills
.\install.ps1
```

已有同名技能会跳过；存在内置 imagegen 时复用内置版本。也可把 `skills/` 下所需目录手动复制到 Codex 技能目录。安装后在新聊天中使用。

其他系统可直接复制所需技能目录；PowerShell 安装脚本用于 Windows。

## 运行依赖

- **设计参考库**：另外获取 [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)，通过项目配置、用户指定路径或 `CODEX_DESIGN_MD_REPO` 指定仓库位置。包中不包含整个参考库。
- **Product Design**：通过宿主应用的插件界面安装并启用官方插件。包内连接入口会读取已安装的 `product-design:ideate`。
- **图像生成**：需要宿主提供图像生成工具。技能文档本身不会增加模型或工具权限；API 模式按 imagegen 说明另行配置。
- **GSAP**：在实际前端项目中安装 `gsap`；React 项目按需安装 `@gsap/react`。需要滚动联动或复杂编排时，可另外安装官方其他 GSAP skills。
- **HTML 实现与验收**：使用当前环境可用的代码与浏览器工具。此包不捆绑 Sites/Figma 或额外发布权限。

## 使用示例

```text
用 $ui-design-kit 帮我做一个产品原型。
用户是企业经办人，核心任务是提交并跟踪申请。
先看现有规则与参考，给我视觉方案，选定后做可操作 HTML，
补全加载、空数据和失败状态，最后在浏览器里检查。
```

已有截图或确定方案时：

```text
用 $ui-design-kit 按这张已确认的设计图完成 HTML，
复用现有组件，加入克制的交互反馈，并检查跳转与回填逻辑。
```

## 常用设计流程

![常用设计流程](docs/design-flow.svg)

```mermaid
flowchart TD
    A[明确目标与业务规则] --> B[找参考，选风格]
    B --> C[看示例，定方案]
    C --> D[做 HTML，接素材和动效]
    D --> E[浏览器检查，逐处精修]
    E -. 需要调整 .-> C
    E --> F[同步 PRD，整理交付]
```

[查看步骤说明](docs/design-flow.md) · [下载可编辑 Mermaid 源文件](docs/design-flow.mmd)

作品展示类重点在第一印象、素材和浏览体验；业务产品类重点在业务规则、异常状态和页面联动。已有明确方向或只需局部修改时，直接进入对应阶段。

## 来源与许可

见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) 和 [bundle.json](bundle.json)。本仓库不包含聊天原文、个人素材、账号令牌或 API 密钥。

---
name: ui-design-kit
description: Coordinate UI, web-page and HTML prototype design through reference selection, visual exploration, image assets and GSAP motion. Use for a complete design-to-prototype workflow or an explicit request for this bundle.
---

# UI Design Kit

组合四类能力：设计参考、视觉探索、图像素材、页面动效。按当前阶段读取所需模块，避免一次加载整包。

## 路由

| 当前需要 | 读取 |
| --- | --- |
| 没有明确视觉方向，需要筛选设计参考 | [design-md-selector](../design-md-selector/SKILL.md) |
| 比较界面示例、探索视觉方案 | [ui-ideation](../ui-ideation/SKILL.md)，连接官方 Product Design 插件 |
| 制作主视觉、封面、背景或编辑图片 | [imagegen](../imagegen/SKILL.md) |
| 页面入场、悬停反馈、过渡 | [gsap-core](../gsap-core/SKILL.md) |
| React 项目中的动效 | 同时读取 [gsap-react](../gsap-react/SKILL.md) |

## 工作方式

- 先明确用户、核心操作、交付形式和已有业务规则；信息够用时直接前进。
- 有已选参考、现成界面或明确方案时沿用；不要为局部修改重新发起整站选风格。
- 需要探索时用示例对齐方向，再实现可操作 HTML。用户明确委托选型时尊重其授权。
- 复用现有组件与素材；让视觉层级、交互入口和页面联动围绕用户任务展开。
- 数据驱动界面覆盖加载、成功、空数据、失败及必要的恢复操作。
- 在真实浏览器里检查呈现和操作。不能完成的验证要说明，不能把代码修改当作已验证的效果。
- 业务规则确认后按请求同步 PRD；交付最新原型、素材和使用入口。发布遵循用户指定范围。

默认偏好：简洁文案、清晰层级、统一模板、有回应而克制的动效。配色和技术根据项目选择，不把个人网站偏好套到全部产品。

组件与技能不能替代真实运行环境：图像生成需要宿主图像工具；Product Design 需要官方插件；GSAP 包需在目标项目中安装。

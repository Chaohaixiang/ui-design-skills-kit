---
name: ui-ideation
description: Connect UI visual exploration requests to the installed official Product Design ideate skill. Use when the user wants interface alternatives or visual concepts before implementation.
---

# UI Ideation · 官方插件连接入口

此文件由本技能包编写，仅负责路由，不是官方 Product Design 源码，也不包含其专有实现。

1. 从当前会话的可用技能目录查找 `product-design:ideate`，读取并遵循其当前安装版本及实际依赖。
2. 将用户目标、页面端、已有截图、设计参考和硬性约束传给该工作流；保留用户已选的视觉方向。
3. 依官方插件流程展示视觉方案，用户选定后再进入实现。
4. 若未安装或不可用，明确说明缺少 Product Design 插件，请用户通过宿主插件界面安装/启用。不要宣称仅复制本文件就获得官方能力。
5. 用户明确同意普通视觉探索替代流程后，才使用现有图像工具执行该替代任务，并清楚标明它不等同于官方插件。

实现 HTML、发布网站和连接外部服务属于后续任务，按用户请求和当前工具能力执行。

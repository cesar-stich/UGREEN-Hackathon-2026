## Skill Catalog

These skills are not loaded yet. To use one, first run , then follow the text it returns to call {"ok":false,"error":{"code":"ACTION_INPUT_INVALID","reason":"cli: missing required option --cli; action: missing required option --action"}}. Do not guess commands from , and do not treat uid=1000(knowledge-agent) gid=1000(knowledge-agent) groups=1000(knowledge-agent) as a CLI name.
 skills ship with this agent and cannot be uninstalled;  skills were installed by the user and can be removed via skill.uninstall. Anything not listed here is not installed.

### ug-kn-audio-transcription (built-in)
- id: ug-kn-audio-transcription
- status: loaded
- description: 处理当前音频或旁车转写，输出逐字稿、会议纪要、总结、决策、待办和关键知识点。
- load: skill.read --id ug-kn-audio-transcription

### ug-kn-diagrams-and-study (built-in)
- id: ug-kn-diagrams-and-study
- status: unread
- description: 生成 Mermaid 图、思维导图（mindmap）、知识图谱和关系图；同时要求提取、问答或总结时，一次取材交付图和文字。也用于学习计划、考试复习规划和每日学习安排，仅有目标与期限、没有附件也可使用。另用于术语表、卡片和题目。
- load: skill.read --id ug-kn-diagrams-and-study

### ug-kn-document-inspect (built-in)
- id: ug-kn-document-inspect
- status: unread
- description: 查询文档页数、文件大小、创建修改时间、扫描件状态和目录概览。
- load: skill.read --id ug-kn-document-inspect

### ug-kn-official-product-qa (built-in)
- id: ug-kn-official-product-qa
- status: unread
- description: 回答未要求读取本地资料的 UGREEN/NAS 官方产品配置、功能、故障排查和机型支持问题，只使用官方服务返回的答案。
- load: skill.read --id ug-kn-official-product-qa

### ug-kn-save-text (built-in)
- id: ug-kn-save-text
- status: loaded
- description: 把上一轮已有的知识产物、一个或多个完整转写，或用户直接提供的正文保存到 NAS；不负责重新读取或生成内容。
- load: skill.read --id ug-kn-save-text

### ug-kn-text-processing (built-in)
- id: ug-kn-text-processing
- status: unread
- description: 提取资料正文并完成纯文字问答、总结、比较、分析、整理和改写。适用于本地文件、目录、当前附件或用户正文；请求包含图表生成、学习或复习规划、卡片或题目时，使用 ug-kn-diagrams-and-study。
- load: skill.read --id ug-kn-text-processing

## Skill Gate
Unread: ug-kn-diagrams-and-study, ug-kn-document-inspect, ug-kn-official-product-qa, ug-kn-text-processing
Loaded: ug-kn-audio-transcription, ug-kn-save-text
本回合要用未读 skill 时，首个 script 只能是：
skill.read --id <id>
禁止 cli.invoke，禁止 cat/echo/ls，禁止回答。
已加载的 skill 按历史正文执行，不要重读。
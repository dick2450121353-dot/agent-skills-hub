# Changelog

## 2026-12-11 — 首版发布

将既有 26 个自定义技能整合为 10 个主技能，全部并入主技能，无遗留辅助技能。

### 主技能与合并来源

| 主技能 | 合并来源技能 |
| --- | --- |
| 01 信息核实 | source-four-checks、verify_before_recommending |
| 02 找信息与爬虫 | lightpanda-fetch、x-reader、last30days、dataset-selection |
| 03 监控巡逻 | monitor-patterns、channel-patrol-sources |
| 04 赚钱评估 | customer-validation、method-validity-check、free-tier-cost、project-radar |
| 05 内容增长 | geo-article-writer、geo-doctor、seo-on-page、seo-title-optimization、seo-internal-linking |
| 06 内容生产 | content-pipeline、service-product-template |
| 07 节点与服务器 | client_server_compatibility、account_claim_execution |
| 08 问题处理 | active-learning、autonomous-problem-solving、agent-state-diagnostics |
| 09 自动化交付 | n8n-delivery |
| 10 对话总结 | conversation-summary |

### 整合处理

- 每技能统一为"定位/触发场景/核心方法/检查清单/来源"五段结构。
- 重复方法去重：如"核实"在四查法与推荐前核实中重叠部分合并为一条流水线；SEO 三件套的工具适配说明合并去除。
- 脱敏：清除全部账号、密钥、UUID、订阅链接、具体服务器与个人标识；本地路径与环境专属工具名改为通用表述；具体服务个案改为类别示例。
- 保留全部关键步骤、阈值与检查项（如验证两轮硬停、t 值 < 2 不成立、标题 40–55 字符、内链锚文本规则）。

## 2026-12-11 修订（Hark 复核入账）
- 01 信息核实：检查清单新增验证顺序项（先开验证、再取码）。
- 02 找信息与爬虫：last30days 补前置条件（免 Key 可用源与完整版要求）。

## 2026-12-11 修订（用户拍板）
- 08 问题处理：新增方法主题改为自动写入、每轮报告列出新增（原为先问用户）。

## 2026-12-11 修订（技能雷达首轮）
- 01 信息核实：新增 GitHub 仓库星标可信度速查（fork 比、watcher 脉冲、增速悬崖、元数据、计数比例五信号，源自 gh-star-audit 并注明启发式边界）。
- 02 找信息与爬虫：新增工具/技能榜单自建排名法（log 缩放复合分、集合仓库折扣、每日快照、单一事实源渲染，源自 awesome-web-scraping-skills）；记录 ui-harness 观察结论（仅 macOS、凭据边界不合，不采用）。

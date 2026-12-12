# Changelog

## 2026-12-12 — xkit 实测整合（用户发帖核实）

- 02：X 读取新增 xkit 多通道补充路线（status 通道健康矩阵、Nitter 搜索补位、trends 趋势榜、中文平台热榜；真调用实测后写入）。

## 2026-12-12 — 技能雷达 05:20 轮整合

- 05：新增 SEO 自驱闭环治理（四轨分类、品牌/非品牌分离、每日滚动草稿、永不静默写零、发布后 14 天回归盯守）。
- 04：免费层新增轮换治理（使用顺序表钉死、禁用 auto、测量入替、省成本周测、宣布≠可用）。

## 2026-12-11 — 技能雷达 23:20 轮整合

- 02：X 读取新增 syndication 路线（官方公开嵌入接口读单帖/thread，镜像降级时兜底）。
- 01：星标速查新增 Trending 速度地板（公开数据集的入围地板与中位）。
- 08：新增批量采样盲审迭代法（调人设/提示词/技能输出）；新增浏览器验证两个诊断点（会话判 bot 与 IP 无关、点击后耐心轮询以服务端证据为准）。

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

## 2026-12-11 修订（八技能帖与雷达吸收）
- 02 找信息与爬虫：新增 Parallel MCP 结构化搜索路线（官方托管免 Key、只读工具与传输注意）；新增 Scrapling 普通抓取（解析/HTTP/浏览器渲染三档，明确禁用其反检测绕过功能）；新增技能仓库互动评分与红旗扫描（赞≥20/收藏≥5 阈值、log 缩放排序思路、SKILL.md 红旗清单，Cookie 搜 X 路线不用）。
- 05 内容增长：新增设计系统生成法（十类决策优先级、整套生成+页面覆盖、设计令牌导出、三调节钮、无匹配诚实降级）。
- 06 内容生产：新增六段式视频提示词法（六段模板、逐字复用人物描述、多段拼接、抽帧验收、用户终验边界）。
- 07 节点与服务器：新增 WireGuard 标准部署路线（真 VPS 一键脚本，定位备用并注明抗 DPI 弱于 VLESS+ECH）。
- 08 问题处理：新增人物思维框架蒸馏法（先验快照、六路采集、封存验证、三重验证提炼、窄桥规则）；新增技能合并升级法（挖审装测合升记账七步、包装不替换、验收三测、5+2 记账）。

## 2026-12-12 修订（信源三件套吸收）

- 02 新增国内信源路线（Agent Reach 方法：V2EX/B站字幕/小宇宙转写/小红书登录态边界，用户指示国内资讯优先走此）
- 02 新增国外信源雷达（Horizon 方法：HN/RSS 补线、Profile 打分去重、分类配额）
- 02 新增 Exa 语义搜索腿（官方托管 MCP 匿名实测接入，custom.exa 连接器）

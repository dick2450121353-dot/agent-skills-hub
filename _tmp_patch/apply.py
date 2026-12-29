import hashlib
import subprocess

def get_blob(rev, path):
    return subprocess.check_output(["git", "show", f"{rev}:{path}"], text=True)

s05_old = get_blob("d51d24a", "skills/05-内容增长.md")
styleseed_marker = "## 渲染后看图验收与跨屏漂移实测（2026-12-29 雷达，源 bitjaru/styleseed MIT 1121星fork104 只借方法）"
styleseed_block = s05_old[s05_old.index(styleseed_marker):].rstrip("\n")

s06_old = get_blob("d51d24a", "skills/06-内容生产.md")
koubou_marker = "## 口播剪辑 plan 单文件、复听核字与段间景别（2026-12-29 雷达，源 lishanglong90/koubou-video-edit MIT 只借方法）"
s06_restored_block = s06_old[s06_old.index(koubou_marker):].rstrip("\n")

cl_old = get_blob("d51d24a", "CHANGELOG.md")
cl_1220_marker = "## 2026-12-29 雷达修订（12:20轮，技能线）"
cl_restored_block = cl_old[cl_old.index(cl_1220_marker):].rstrip("\n")

# 05
with open("skills/05-内容增长.md", "r", encoding="utf-8") as f:
    s05_cur = f.read()
ai_site_marker = "## 上线前被动体检与死后端/假表单排查（2026-12-29 雷达，源 kenblack322/ai-site-check 许可证口径冲突只借方法）"
impeccable_block = """## 前端界面去 AI 味：四面定调、改/重做边界与确定性体检（2026-12-29 技能线，源 pbakaus/impeccable Apache-2.0 只借方法）
整包未装、代码未运行，只借方法；与上文 `deslop-ui`、`styleseed` 去重，只补四面定调与确定性 CI 门：
- **四面定调（按界面用途而非产品名）**：动笔前先定当前页面属哪一面——Persuade（说服页/落地页，敢用强视觉主张）、Operate（应用/后台，重扫读密度与一致性）、Read（文档/文章，阅读理解优先）、Experience（作品集/展示，作品为主角退隐边框）；同一产品不同页面不硬套同一视觉野心。
- **精修（Refinement）与重做（Redesign）不折中**：精修保留既有品牌识别、行为与事实文案，动实证文案先问；重做把旧外观仅作反面参考、换新视觉体系并重落 `DESIGN.md`，绝不在废弃底子上折中抛光；缺 `DESIGN.md` 不等于可以从零推翻既有约束。
- **UX 评审（critique）与技术审计（audit）分两张表**：`critique` 按可用性启发打分并排先修顺序；`audit` 按可访问性（含 `prefers-reduced-motion`、RTL 逻辑属性与居中例外、触控目标 24/44px 与手势）、性能、主题 token、响应式与实现完整性 5 维各打 0–4 分，桌面应用仅绑本地 `127.0.0.1` DevTools 端口扫渲染态，不暴露调试端口。
- **确定性 slop 检测与失效豁免清理**：63 条确定性规则既扫源码，也扫本地渲染页（含本地背景图文字像素对比度，绝不抓远程图片）；CI 输出 SARIF 或 Code Quality，并用 `--report-unused-ignores` 揪出已不再匹配却会吞掉下一条违规的过期行内豁免注释。
- **风险与隔离**：新设计默认向其目录接口拉方向并带匿名选题遥测，且命令钩子在模型审批外执行、Live 模式可运行项目 `package.json` 的手动校验脚本；只借方法不装钩子不接未知仓，隔离试测须开 `IMPECCABLE_OFFLINE=1` 与 `DO_NOT_TRACK=1`。"""

if styleseed_marker not in s05_cur and ai_site_marker in s05_cur:
    before, rest = s05_cur.split(ai_site_marker, 1)
    s05_cur = before.rstrip("\n") + "\n\n" + styleseed_block + "\n\n" + ai_site_marker + rest
if "## 前端界面去 AI 味：四面定调、改/重做边界与确定性体检" not in s05_cur:
    s05_cur = s05_cur.rstrip("\n") + "\n\n" + impeccable_block + "\n"
with open("skills/05-内容增长.md", "w", encoding="utf-8") as f:
    f.write(s05_cur)

# 06
with open("skills/06-内容生产.md", "r", encoding="utf-8") as f:
    s06_cur = f.read()
anim3d_marker = "## 代码绘制 3D 循环镜头与静帧迭代环（2026-12-29 雷达，源 codesiddhant/3d-animator-lite 许可证禁再分发只借方法）"
if koubou_marker not in s06_cur and anim3d_marker in s06_cur:
    before, rest = s06_cur.split(anim3d_marker, 1)
    s06_cur = before.rstrip("\n") + "\n\n" + s06_restored_block + "\n\n" + anim3d_marker + rest
with open("skills/06-内容生产.md", "w", encoding="utf-8") as f:
    f.write(s06_cur)

# 08
with open("skills/08-问题处理.md", "r", encoding="utf-8") as f:
    s08_cur = f.read()
srt_block = """## 轻量 OS 级双隔离与配置失灵即停（2026-12-29 技能线，源 anthropics/sandbox-runtime Apache-2.0 只借方法）
整包未装、代码未运行，只借轻量沙盒与配置防呆设计；上游为 beta 研究预览，Windows WFP 不跟踪线程切换 token 或系统服务代发流量，开启 `enableWeakerNestedSandbox` / `allowAppleEvents` 会削弱或直接破坏执行隔离。
- **文件系统+网络双隔离缺一不可**：无文件隔离则进程可通过允许域名外泄 `.ssh`/`.env`，无网络隔离则文件锁不住外部隧道；用 OS 原生原语（macOS `sandbox-exec`、Linux `bubblewrap` 去网络命名空间+宿主机 Unix socket 代理、Windows SID 绑定 WFP 围栏）替代重型容器。
- **读/写优先级不对称与解析后 IP 复验**：读权限走 deny-then-allow（`allowRead` 可重开大范围 `denyRead`，但更具体的 `**/.env` 仍锁死），写权限走 allow-only（`denyWrite` 压过 `allowWrite`，空列表即全禁写）；代理拨号前把允许域名解析后的 IP 再过回环/链路本地/云元数据/本机网卡地址/内网保留段黑名单，防 DNS 重绑定绕过。
- **存在但损坏的配置绝不静默回退**：无配置文件按内置严档（断网禁写）跑；若文件存在却为空、不可读或校验失败必须报错退出，绝不回落默认（否则会静默丢掉 `denyRead` 与脱敏规则）。
- **审批回调严格真值与热更新边界**：询问回调只认 `=== true` 放行，防任意真值对象被当成允许；`--control-fd`（只读 fd≥3，子进程置 `/dev/null`）仅热切换每请求代理域名表，启动时固化的内核文件规则与凭证掩码不变；按命令临时放行列表须绑不可猜的 ≥128 位随机 `commandId` 并在退出/出错即注销。"""
if "## 轻量 OS 级双隔离与配置失灵即停" not in s08_cur:
    s08_cur = s08_cur.rstrip("\n") + "\n\n" + srt_block + "\n"
with open("skills/08-问题处理.md", "w", encoding="utf-8") as f:
    f.write(s08_cur)

# 09
with open("skills/09-自动化交付.md", "r", encoding="utf-8") as f:
    s09_cur = f.read()
noca_block = """## 隔离靶机凭证不出沙盒与直连冒烟验收（2026-12-29 技能线，源 NVIDIA/NOCA Apache-2.0 只借方法）
整包未装、代码未运行，只借跨端隔离执行与直连冒烟验收流程；上游属研究工具包，自报基准分数基于前沿闭源模型且 trace 数据集受限，不作本地能力背书。
- **靶机、沙盒与凭证三分离**：CLI 编排目标 VM 与隔离 agent 沙盒，模型请求经宿主机路由代理转发，API Key 与 OS 保护凭证（Secret Service / `systemd-creds`，`doctor` 做真实加解密往返自检且不静默降级后端）留在宿主机侧，绝不注入沙盒环境；一台 VM 同时只绑一个沙盒，解绑/销毁前须确认。
- **Lite 直连冒烟与状态代次过期门**：跳过大模型规划直接验证桌面/浏览器/终端控制器——截屏取 `state_id`（默认 30 秒过期，界面变化或报 `state_stale` 即刷新）；浏览器取回执 ID 等大小写敏感字段看 `get_current_state` 交互元素或截图，不用会丢大小写的归一化 `get_page_content`；终端阻塞命令不止看 HTTP 200，须双核 `body.success` 与 `body.return_code`；会话收尾显式传 `--status succeeded|failed|interrupted`（省略会误记成功）。
- **直连轨迹与截图脱敏防线**：控制器日志会记录请求体与查询参数，自动脱敏可能漏掉自由文本——密码与令牌严禁放进 `--json`、`--param`、URL 或键入文本，遇登录暂停让人工接管、敏感画面清出屏幕再恢复截图，沙盒内留存截图视同敏感件不入共享日志。"""
if "## 隔离靶机凭证不出沙盒与直连冒烟验收" not in s09_cur:
    s09_cur = s09_cur.rstrip("\n") + "\n\n" + noca_block + "\n"
with open("skills/09-自动化交付.md", "w", encoding="utf-8") as f:
    f.write(s09_cur)

# CHANGELOG
with open("CHANGELOG.md", "r", encoding="utf-8") as f:
    cl_cur = f.read()
cl_1920_entry = """## 2026-12-29 — 技能线 19:20 轮整合（含恢复 12:20/13:20 被并发覆盖片段）
- 并发恢复：补回被 `0d16bb9`（17:20 雷达轮）误覆盖的今日 12:20 与 13:20 两轮内容——`05` 恢复 `bitjaru/styleseed`、`06` 恢复 `koubou-video-edit` / `claymation` / `transitions.dev` / `ghost-editor`、`CHANGELOG.md` 末尾补回 12:20 与 13:20 记录，同时完整保留 17:20 轮 `05`/`06`/`08` 新增与 12:20 已在 `02` 的 `magic-scraper`。
- 05 新增前端界面去 AI 味四面定调、精修/重做边界与确定性体检（pbakaus/impeccable Apache-2.0 132454星fork8125：Persuade/Operate/Read/Experience 四面按用途定调、精修与重做不折中、critique/audit 5 维分账、63 条确定性规则+`--report-unused-ignores` 防过期豁免吞错、离线/禁遥测与钩子/Live 脚本风险边界）；08 新增轻量 OS 级双隔离与配置失灵即停（anthropics/sandbox-runtime Apache-2.0 8693星fork778：文件+网络双隔离、读 deny-then-allow 与写 allow-only 不对称优先级、拨号前 IP 黑名单防 DNS 重绑定、损坏配置报错退出不静默回退、`=== true` 严格审批与 `--control-fd` 热更新边界）；09 新增隔离靶机凭证不出沙盒与直连冒烟验收（NVIDIA/NOCA Apache-2.0 14202星fork1279：靶机/沙盒/凭证三分离、Lite 直连 `state_id` 30s 过期与 `body.success`/`return_code` 双核、会话显式 `--status`、轨迹截图防密钥入参）。三仓整包未装、代码未运行。
- 筛除/线索：GitHub Trending 日榜/周榜其余条目多为已收录（agent-sprite-forge/Horizon/agent-wechat/Agent-Reach/mattpocock skills/reverse-api-engineer/cinetic/ui-ux-pro-max-skill/anarlog/linkedin-skills/or-tools/MinerU）或红队/深度伪造/交易类（BitterSecurity/Decepticon、hacksider/Deep-Live-Cam、HKUDS/Vibe-Trading）；shinyobjectz/raea（★7025 FSL-1.1-ALv2 含竞品限制且 README 含 `curl|sh` 管道安装红旗）记线索未入库；infiniflow/ragflow、mlflow/mlflow、google/GNM、NousResearch/hermes-agent、HeyPuter/everything、Gamer92000/echo-dot-assist 属引擎/平台/非方法类未入库；HN Front Page 头部无合格新技能方法（claymation 12:20 已收，Umber-Finch-check 为 Claude Desktop 本地检测脚本，gpucc/32Silicon 为编译器/兼容层）；Product Hunt feed 为产品动态线索无免卡可领新技能方法。
- 免费资源腿：本轮为技能线，未跑。

"""
if "## 2026-12-29 — 技能线 19:20 轮整合" not in cl_cur:
    cl_cur = cl_1920_entry + cl_cur
if cl_1220_marker not in cl_cur:
    cl_cur = cl_cur.rstrip("\n") + "\n\n" + cl_restored_block + "\n"
with open("CHANGELOG.md", "w", encoding="utf-8") as f:
    f.write(cl_cur)

for path in ["CHANGELOG.md", "skills/05-内容增长.md", "skills/06-内容生产.md", "skills/08-问题处理.md", "skills/09-自动化交付.md"]:
    with open(path, "rb") as fh:
        print(path, hashlib.sha256(fh.read()).hexdigest())

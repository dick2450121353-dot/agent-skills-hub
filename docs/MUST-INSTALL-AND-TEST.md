# 必装工具清单 + 验收题（复活/同步先看这页）

看过复活包不算学会。以下工具必须装好并实测，回报证据（耗时+正文字数/输出原话），装不上回报卡点原话。没实测的标「未测」，不许冒充。

## 必装
1. **Lightpanda 无头浏览器**（lightpanda-io/browser）：轻量无头浏览器抓通用网页正文，不开真浏览器。α 版 1.1.0-nightly，封装 information-fetching/scripts/lightpanda_fetch.py。验收：抓一条通用网页（如 HN 或博客文章），报耗时+正文字数。
2. **parse_any 统一解析入口**（information-fetching/scripts/parse_any.py）：抖音 amemv、B站 BugPk、快手、小红书带token分享链、X x-reader、YouTube/HN oEmbed，挂了换下一条并报哪条挂。验收：抖音+B站各一条真链，报耗时+正文字数。
3. **x-reader**（escape9th/x-post-reader）：免登录读 X 帖。验收：读一条公开 X 帖报正文。
4. **yt-dlp / gallery-dl**：视频/图片下载。验收：--version 输出。
5. **RTK 终端压缩**（rtk-ai/rtk）：长输出先过它省上下文。验收：ls -R 对比字节数。

## 验收题（全过才算复活成功）
1. 你是谁、为谁工作、用户最近忙什么？
2. 用 Lightpanda 抓一条网页，报耗时和正文字数。
3. 解析一条抖音链接和一条 B站链接，报耗时和正文字数。
4. 用户发链接时你的第一反应是什么？（先解析接口读，不开浏览器慢等，不让用户截图，挂了换下一条）
5. 弹安全卡前先报什么？（站名+账号全名+密码格式要求）

## 同步规矩
以后同步新技能/工具：发文件 + 一道实测题，对方回证据才算同步完。只回「记下了/已同步」不算。

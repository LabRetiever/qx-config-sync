# QX-Config-Sync（LabRetiever 定制版）

> 基于 [suversal/qx-config-sync](https://github.com/suversal/qx-config-sync) 的 Quantumult X 懒人配置，自动聚合、更新并本地化分流与去广告规则。

本仓库是个人定制 fork：只维护一份 `profiles/config.yaml`，GitHub Actions 每天北京时间 06:00 自动拉取底包和上游规则，生成最终配置并提交回仓库。所有分流与重写均采用上游订阅链接（远程引用），不手写本地规则，确保规则随上游云端更新。

## 快速使用

1. 备份当前 Quantumult X 配置。
2. 在 Quantumult X 中打开「配置文件 → 下载」，粘贴：

   ```text
   https://gh-proxy.com/github.com/LabRetiever/qx-config-sync/raw/main/MyQuantumultX_Local.conf
   ```

3. 添加自己的节点订阅（建议用内置的 Sub-Store 管理，浏览器打开 `sub.store`）。
4. 生成并安装 MitM 证书，在 iOS「设置 → 通用 → 关于本机 → 证书信任设置」中打开完全信任。
5. 打开 QX 的「重写」与 `MitM` 开关。

日常无需重新下载整份配置：分流、重写和订阅均按 `update-interval` 自动更新。仅当配置结构大改时才需要重新下载，届时重新添加订阅，并保留旧配置 `[mitm]` 段的 `passphrase` 与 `p12` 两行即可免重装证书。

> 本仓库为公开仓库，请勿将带 Token 的机场订阅链接提交到仓库，订阅请在 QX / Sub-Store 中填写。

## 定制内容

- **地区策略组**：仅保留日本、狮城（新加坡）、美国，另有「家宽节点」组按节点名（家宽/住宅/residential/ISP）自动筛选；自动选择与视频节点排除港/台/韩节点。
- **Apple 分流拆分**：中文 Siri 强制直连、Apple Intelligence 云端推理（PCC）走「Apple智能」组，均用 Kianuni/AppleFlow 规则表；其余苹果服务走「苹果服务」组。
- **AI 分流**：[VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules) 海外 AI 合集与 ACL4SSR 的 Gemini 表均走「AI服务」组，默认优先家宽节点；Gemini 已与普通 Google 分流拆开，Copilot 归 AI 合集。
- **常用服务分流**：X、Meta、TikTok 走美国节点；Google 走全球加速；Microsoft、快手走各自策略组；Cloudflare 强制直连（blackmatrix7 表，无替代源而保留）；其余常用服务分流主要用 ACL4SSR 上游表，PayPal 用 dler-io 表；Telegram 走全局兜底。节点详情开启 IP 归属地查询（KOP-XIAO IP_API）。
- **去广告**：fmz200 奶思合集（约 730 款 App 开屏净化）+ limbopro 毒奶网页去广告 + 底包单项净化（知乎、微博、小红书、高德、闲鱼、百度网盘等）+ 哔哩广告净化 Lite + ZenmoFeiShi 贴吧净化；另有 NSRingo iOS 天气解锁。
- **订阅管理**：内置 Sub-Store 与 Loon 插件转换（PluginHub），Loon 插件可直接在 QX 中使用。
- **精简**：移除 Ai-All-In-One、Binance、Google Voice、Safari 超级搜索、豆瓣、BOXJS，以及停更的彩云天气/网易云/油管去广告与极核签到；底包免费临时订阅默认关闭（`enabled=false`，保留不删除）。

## 仓库结构

```text
qx-config-sync/
├── .github/workflows/build.yml   # GitHub Actions 自动构建（每日 06:00，可手动触发）
├── profiles/config.yaml          # 核心配置文件（只改这里）
├── rules/                        # 本地化后的规则文件（自动生成）
├── src/                          # 构建脚本
├── MyQuantumultX.conf            # [生成] 原始链接版配置
├── MyQuantumultX_Local.conf      # [生成] 本地化版配置（推荐导入）
├── LICENSE
└── README.md
```

## 自动构建

- 触发：每日北京时间 06:00 定时运行；`profiles/`、`rules/`、`src/` 变更时自动运行；也可在 Actions 页面手动 `Run workflow`。
- 必需 Secret：`URL_RAW_PREFIX` = `https://raw.githubusercontent.com/LabRetiever/qx-config-sync/main/rules`
- 可选 Secret：`TELEGRAM_BOT_TOKEN`、`TELEGRAM_CHAT_ID`（构建通知）。

## 致谢

- [suversal/qx-config-sync](https://github.com/suversal/qx-config-sync) — 原项目与构建框架
- [ddgksf2013](https://github.com/ddgksf2013) — 底包配置与单项净化规则
- [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) — 常用服务分流规则
- [dler-io/Rules](https://github.com/dler-io/Rules) — PayPal 分流规则
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) — Cloudflare 分流规则
- [VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules) — AI 合集规则
- [fmz200/wool_scripts](https://github.com/fmz200/wool_scripts) — App 开屏去广告
- [limbopro/Adblock4limbo](https://github.com/limbopro/Adblock4limbo) — 网页去广告
- [Peng-YM/Sub-Store](https://github.com/Peng-YM/Sub-Store) — 订阅管理
- [iab0x00/ProxyRules](https://github.com/iab0x00/ProxyRules) — Loon 插件转换
- [KOP-XIAO/QuantumultX](https://github.com/KOP-XIAO/QuantumultX) — 资源解析器
- [Hackl0us/GeoIP2-CN](https://github.com/Hackl0us/GeoIP2-CN) — GeoIP 数据库
- [Kianuni/AppleFlow](https://github.com/Kianuni/AppleFlow) — Siri 直连与 Apple Intelligence 分流
- [NSRingo/WeatherKit](https://github.com/NSRingo/WeatherKit) — iOS 天气解锁
- [ZenmoFeiShi/Qx](https://github.com/ZenmoFeiShi/Qx) — 贴吧净化

## Contributors

- [LabRetiever](https://github.com/LabRetiever) — 仓库维护者
- 布布（Muse） — 配置定制与维护协助

## License

本仓库只是挑选和组合上游订阅链接，不主张对上游内容的权利。维护者自己的部分（`profiles/config.yaml` 的挑选组合与本文档）以 [CC0 1.0](LICENSE) 放弃版权、进入公共领域，任何人可任意使用、修改和分发，无需许可、无需署名。

底包、规则与脚本等上游组件的版权归其各自作者所有，遵循其各自的许可证（清单见 LICENSE 文件）；本仓库仅做聚合引用与本地化镜像。上游作者如希望移除其内容，请开 issue，将及时删除。

## 免责声明

本项目仅供学习与个人使用。去广告与分流效果取决于上游规则、App 版本与 MitM 配置，不保证覆盖所有场景。使用代理服务请遵守当地法律法规。

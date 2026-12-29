# 开源防护工具目录

[返回首页](../README.md) · [先完成三个基础实验](../docs/opensource.md) · [如何补充项目](../CONTRIBUTING.md)

**18 个领域，72 个上游项目。** 2026 年 12 月检查了项目入口。这里只按用途收录，未逐项部署或审计。部分项目包含商业版、不同组件许可或依赖收费服务，选择前核对所用版本的 LICENSE、维护状态、安全公告、平台支持和退出路径。镜像仓库要回上游看发布公告。企业合规和生产可靠性不能从 Star 数判断。

建议把这句话交给 AI：

> 我只有一名兼职 IT。先用现有工具解决风险。确有缺口再从本目录选最多两个候选，解释必需人力、数据流向、授权成本、最近维护证据、试用如何验证和退出。对查不到的版本或许可写未知，未经允许不要安装。

**快速选路**　纯 SaaS 团队先看密码、身份、备份和通知。自有 ERP 团队加上主机审计、运维权限与边界。研发团队再看供应链、策略和 AI。Kubernetes、流量留存、取证平台和全量日志分析通常需要专人维护。只在获准环境中处理本单位数据。

[资产与设备](#s01) · [密码与多因素认证](#s02) · [身份与登录](#s03) · [备份恢复](#s04) · [运维与业务可用性](#s05) · [终端与主机](#s06) · [日志与监控](#s07) · [远程办公与网络隔离](#s08) · [边界与域名防护](#s09) · [网站与证书](#s10) · [邮件与办公](#s11) · [密钥与工作负载](#s12) · [AI数据与行为](#s13) · [策略与审批](#s14) · [研发安全](#s15) · [软件供应链](#s16) · [网络观测](#s17) · [事件响应](#s18)

<a id="s01"></a>

## 01　资产与设备

先摸清设备归属，只有云服务的小团队可从现有控制台导出记录。

- [Snipe-IT](https://github.com/grokability/snipe-it) · 设备领用和归还
- [NetBox](https://github.com/netbox-community/netbox) · 网络与机房资产关系
- [GLPI](https://github.com/glpi-project/glpi) · 资产关联工单
- [osquery](https://github.com/osquery/osquery) · 受管终端状态查询

**验收场景**　随机选一台已报废设备，能追到销账人。

<a id="s02"></a>

## 02　密码与多因素认证

小团队先给管理员分配独立身份并保管恢复方式。

- [KeePassXC](https://github.com/keepassxreboot/keepassxc) · 本地密码库
- [Bitwarden](https://github.com/bitwarden/clients) · 客户端密码管理
- [privacyIDEA](https://github.com/privacyidea/privacyidea) · 多因素认证管理
- [Ente-Auth](https://github.com/ente/ente) · 动态口令管理

**验收场景**　丢失一台测试设备仍能通过审批恢复。

<a id="s03"></a>

## 03　身份与登录

需要统一多个业务系统的登录，先评估现有身份平台。

- [Keycloak](https://github.com/keycloak/keycloak) · 统一登录与角色
- [authentik](https://github.com/goauthentik/authentik) · 应用身份代理
- [Authelia](https://github.com/authelia/authelia) · 反向代理前的身份验证
- [Dex](https://github.com/dexidp/dex) · 连接现有身份源

**验收场景**　撤销一名测试用户并验证旧会话。

<a id="s04"></a>

## 04　备份恢复

先选择一个备份工具，另配独立存储与凭据。

- [restic](https://github.com/restic/restic) · 加密和去重备份
- [Borg](https://github.com/borgbackup/borg) · 归档与版本管理
- [Kopia](https://github.com/kopia/kopia) · 文件快照和策略
- [Velero](https://github.com/velero-io/velero) · Kubernetes资源和卷备份

**验收场景**　恢复到空目录并让业务人员核对内容。

<a id="s05"></a>

## 05　运维与业务可用性

管理外包或多个门店，单独保留恢复账号。

- [JumpServer](https://github.com/jumpserver/jumpserver) · 运维访问审计
- [Uptime-Kuma](https://github.com/louislam/uptime-kuma) · 服务可用性通知
- [Healthchecks](https://github.com/healthchecks/healthchecks) · 计划任务心跳
- [Zabbix](https://github.com/zabbix/zabbix) · 基础设施监控

**验收场景**　验证会话审计、任务超时和备用联系人。

<a id="s06"></a>

## 06　终端与主机

先在非关键终端试运行，核对性能及隐私。

- [Wazuh](https://github.com/wazuh/wazuh) · 主机审计与告警
- [Falco](https://github.com/falcosecurity/falco) · 容器运行时事件
- [AIDE](https://github.com/aide/aide) · 文件完整性基线
- [ClamAV](https://github.com/Cisco-Talos/clamav) · 文件恶意代码检查

**验收场景**　测试文件变更或模拟事件有可追溯记录。

<a id="s07"></a>

## 07　日志与监控

需要跨系统还原事件，优先打通通知链路。

- [Loki](https://github.com/grafana/loki) · 日志聚合
- [OpenSearch](https://github.com/opensearch-project/OpenSearch) · 搜索和分析
- [Prometheus](https://github.com/prometheus/prometheus) · 系统指标与告警规则
- [Alertmanager](https://github.com/prometheus/alertmanager) · 告警分组与路由

**验收场景**　发送虚构告警，核对接收人和超时升级。

<a id="s08"></a>

## 08　远程办公与网络隔离

需要异地运维，先试一组应用，不给整网权限。

- [Headscale](https://github.com/juanfont/headscale) · 自管组网控制面
- [NetBird](https://github.com/netbirdio/netbird) · 远程接入及策略
- [Nebula](https://github.com/slackhq/nebula) · 跨网络设备组网
- [OpenVPN](https://github.com/openvpn/openvpn) · 远程加密隧道

**验收场景**　外包账号只被授权到指定测试应用。

<a id="s09"></a>

## 09　边界与域名防护

办公与访客需隔离，另有经批准的域名过滤需求。

- [OPNsense](https://github.com/opnsense/core) · 防火墙与分区
- [Pi-hole](https://github.com/pi-hole/pi-hole) · DNS域名过滤
- [AdGuard-Home](https://github.com/AdguardTeam/AdGuardHome) · 内部DNS策略
- [Unbound](https://github.com/NLnetLabs/unbound) · 本地递归域名解析

**验收场景**　验证访客隔离规则，处理误拦截并保留回退路径。

<a id="s10"></a>

## 10　网站与证书

有面向客户的网站，先在预发布环境验证。

- [OWASP-CRS](https://github.com/coreruleset/coreruleset) · Web防护规则
- [ModSecurity](https://github.com/owasp-modsecurity/ModSecurity) · Web请求过滤引擎
- [Caddy](https://github.com/caddyserver/caddy) · HTTPS反向代理
- [Certbot](https://github.com/certbot/certbot) · 证书申请和续期

**验收场景**　证书续期有记录，正常下单不被误拦。

<a id="s11"></a>

## 11　邮件与办公

自建邮件或处理外部附件时使用。

- [Rspamd](https://github.com/rspamd/rspamd) · 邮件过滤
- [SpamAssassin](https://github.com/apache/spamassassin) · 垃圾邮件判定
- [OpenDKIM](https://github.com/trusteddomainproject/OpenDKIM) · 邮件域签名
- [parsedmarc](https://github.com/domainaware/parsedmarc) · DMARC报告分析

**验收场景**　合成邮件能追到过滤结果并可申诉误判。

<a id="s12"></a>

## 12　密钥与工作负载

有自动化任务或智能体使用长期密钥。

- [OpenBao](https://github.com/openbao/openbao) · 集中管理机密
- [SOPS](https://github.com/getsops/sops) · 配置文件加密
- [SPIRE](https://github.com/spiffe/spire) · 工作负载身份签发
- [External-Secrets](https://github.com/external-secrets/external-secrets) · 把密钥服务接入Kubernetes

**验收场景**　测试身份到期后不能继续访问。

<a id="s13"></a>

## 13　AI数据与行为

AI已接入文档和业务工具，测试仅用合成数据。

- [Presidio](https://github.com/data-privacy-stack/presidio) · 敏感信息识别及脱敏
- [NeMo-Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) · 对话流程约束
- [OpenTelemetry](https://github.com/open-telemetry/opentelemetry-collector) · 遥测采集与过滤
- [Evals](https://github.com/openai/evals) · 模型行为评估

**验收场景**　越权请求被业务服务拒绝，追踪数据不含原文。

<a id="s14"></a>

## 14　策略与审批

有云原生环境或多套授权规则再引入。

- [OPA](https://github.com/open-policy-agent/opa) · 策略判定
- [Kyverno](https://github.com/kyverno/kyverno) · Kubernetes资源策略
- [OpenFGA](https://github.com/openfga/openfga) · 关系型授权
- [Cedar](https://github.com/cedar-policy/cedar) · 细粒度权限策略

**验收场景**　测试操作因缺少授权而被拒绝并留痕。

<a id="s15"></a>

## 15　研发安全

只检查自有代码和依赖，避免把仓库内容传外部。

- [Gitleaks](https://github.com/gitleaks/gitleaks) · 仓库机密检测
- [detect-secrets](https://github.com/Yelp/detect-secrets) · 提交前机密检查
- [OSV-Scanner](https://github.com/google/osv-scanner) · 依赖公告匹配
- [Trivy](https://github.com/aquasecurity/trivy) · 自有镜像与依赖检查

**验收场景**　测试分支的模拟机密被阻止提交。

<a id="s16"></a>

## 16　软件供应链

有研发或外包交付，先要求提供依赖清单。

- [Syft](https://github.com/anchore/syft) · 软件物料清单
- [Dependency-Track](https://github.com/DependencyTrack/dependency-track) · 组件风险台账
- [Cosign](https://github.com/sigstore/cosign) · 容器制品签名验证
- [in-toto](https://github.com/in-toto/in-toto) · 供应链步骤证明

**验收场景**　从测试制品生成清单并追到负责团队。

<a id="s17"></a>

## 17　网络观测

有镜像流量和专人维护才考虑部署。

- [Zeek](https://github.com/zeek/zeek) · 协议与会话日志
- [Suricata](https://github.com/OISF/suricata) · 网络异常告警
- [Arkime](https://github.com/arkime/arkime) · 流量索引与复盘
- [Wireshark](https://github.com/wireshark/wireshark) · 离线网络排错

**验收场景**　用批准的离线样本核对时间和流量记录。

<a id="s18"></a>

## 18　事件响应

有内部取证能力或外部顾问时选用。

- [DFIR-IRIS](https://github.com/dfir-iris/iris-web) · 事件协作
- [Timesketch](https://github.com/google/timesketch) · 时间线分析
- [pySigma](https://github.com/SigmaHQ/pySigma) · 解析检测规则
- [MISP](https://github.com/MISP/MISP) · 威胁情报管理

**验收场景**　用虚构事件串起工单、时间线与复盘。

## 搭配与取舍

- 有现成身份源，先用现有多因素认证和单点登录。密码库、统一身份、服务密钥管理解决的问题不同，不能互相代替。
- 证书、DNS、Web 防火墙各有作用。解析器本身不自动等于恶意域名过滤服务。网站入口保护也不能替代应用修复。
- 自动告警需要明确的检测信号、传递渠道和人工确认。日志平台或指标系统单独安装并不能覆盖整条链路。
- AI 内容过滤和隐私识别可能漏判。模型评估可能涉及外部调用与费用。只用合成样本，审批和访问限制由业务端独立执行。
- 不在目录中捆绑第三方代码或二进制文件。更多替代项可参考 [Awesome Selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted)。欢迎持续补充能维护、有明确用途和验收办法的项目。

# Bettbox 托管模式直连规则

在托管模式的「默认选项 → 分流管理」中新增或编辑分流组（例如 Tailscale），添加下列两个自定义规则集地址。打开分流组开关并保存，将策略组选为「直连」，排在有冲突的分流组之前。

| 类型 | URL |
|---|---|
| 域名 | https://raw.githubusercontent.com/toookamak/Net-routing/main/bettbox/direct-domain.yaml |
| IP / 掩码 | https://raw.githubusercontent.com/toookamak/Net-routing/main/bettbox/direct-ip.yaml |

域名表覆盖家庭域名及 Tailscale 相关域名。IP 表覆盖家庭子网、Tailscale 虚拟地址段和官方 DERP 节点的单个地址。适用于使用系统 Tailscale 客户端的设备。直连规则不会安装子网路由或配置家庭 DNS，也不改变 Fake-IP 过滤。

先将指向失效策略组的高优先级覆写改成 DIRECT 或移除，避免覆盖新规则。若同时使用社区列表，验证新组后可停用重复订阅。每台设备首次配置一次，之后使用同一地址获取更新。

## 加载与验证

2026-12-17 使用 Bettbox 1.20.4 Windows 托管模式验证。只保存地址但关闭分流组时，内核不会加载这两张表。开启后，首版的 direct-domain 加载 4 条，direct-ip_ip 加载 189 条。后续数量以实际文件为准。

- 检查内核中的规则集条数、更新时间和目标策略。若存在同名或已删除的组，复核高优先级覆写的实际目标。
- 域名和 IP 分别查看命中增量。系统路由可能直接处理 Tailscale 流量，IP 表零命中不能单独判定加载失败。
- 使用系统 Tailscale 客户端时，通过 tailscale ping 区分直连和中继。另行测试 DNS 解析，尤其是开启 Fake-IP 的设备。

## 更新地址

在仓库根目录执行 `python bettbox/update_derp.py` 可刷新 [官方 DERP 地址](https://controlplane.tailscale.com/derpmap/default)。检查差异并提交发布后客户端才能获取新内容。脚本只生成 IP 表，固定网段在脚本的 NETWORKS 中维护。域名表直接编辑即可。

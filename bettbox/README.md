# Bettbox 托管模式直连规则

在托管模式的「默认选项 → 分流管理」中新增 HomeNet，添加下列两个自定义规则集地址。保存后将 HomeNet 策略组选为「直连」，排在有冲突的分流组之前。

| 类型 | URL |
|---|---|
| 域名 | https://raw.githubusercontent.com/toookamak/Net-routing/main/bettbox/direct-domain.yaml |
| IP / 掩码 | https://raw.githubusercontent.com/toookamak/Net-routing/main/bettbox/direct-ip.yaml |

域名表覆盖家庭域名及 Tailscale 相关域名。IP 表覆盖家庭子网、Tailscale 虚拟地址段和官方 DERP 节点的单个地址。适用于使用系统 Tailscale 客户端的设备。直连规则不会安装子网路由或配置家庭 DNS，也不改变 Fake-IP 过滤。

先将指向失效策略组的高优先级覆写改成 DIRECT 或移除，避免覆盖新规则。若同时使用社区列表，验证新组后可停用重复订阅。每台设备首次配置一次，之后使用同一地址获取更新。

在仓库根目录执行 `python bettbox/update_derp.py` 可刷新 [官方 DERP 地址](https://controlplane.tailscale.com/derpmap/default)。检查差异并提交发布后客户端才能获取新内容。脚本只生成 IP 表，固定网段在脚本的 NETWORKS 中维护。域名表直接编辑即可。

# Skills Update 修复（2026-10-26）

## 根因与处理

2026-10-22、23、26的批量Update均有55项、12项失败、0项审计拦截。
单项复现返回 `subdirectory 'skills/brandkit' does not exist in repository`。
12项均为Taste上游已撤下的旧路径；本地技能仍存在，不能为了消除更新错误删除它们，
也不能未经选择自动迁移到功能不同的替代技能。

另发现UI普通技能更新未先使用原生Check，连已是最新的技能也重新安装；
重新安装会丢弃额外的根LICENSE/NOTICE附件。此次恢复61份附件及对应文件摘要基线，
从当前元数据commit获取8种上游声明，与许可清单SHA256全部核对一致。
技能正文、本地修改、上游版本和历史来源均保留。

## 补丁与部署

- 补丁：`tooling/patches/skillshare-v0.25.13-update-preflight.patch`。
- 基于上游commit `a7adb69e527c9f48eff154dce0b01c233da53004`，先应用既有可信域名与隐藏目标补丁。
- 普通UI Update使用原生 `check.Plan` 预检：最新项返回 `up-to-date`；
  已撤下路径返回 `skipped` 并说明保留本地；网络检查错误仍报错；
  有真实更新时继续走原安装和审计流程。显式Force仍可重装最新项，但不重试不存在的上游路径。
- 新UI：`/opt/ai/skillshare/ui-releases/0.25.13+fwd3/skillshare-ui`。
  `build-manifest.json`记录二进制、补丁SHA256及构建信息。
- 仅更新用户服务drop-in中的ExecStart；复制fwd2前端缓存到fwd3，保留MCP默认不选、
  审计文案及其他既有前端修正。官方CLI/current链接、全局配置、MCP/hooks/plugins、
  网络和域名信任策略不变。

## 验证与边界

新增状态表和真实本地Git上游回归测试，覆盖最新／已删除路径不修改技能正文、LICENSE或元数据。
完整 `go test ./internal/server` 与 `go vet ./internal/server` 通过；仓库50项维护测试通过。
上线后通过生产Update API和Update SSE验收，不以HTTP200代替检查逐项结果。
真实批量结果：55项中43项 `up-to-date`、12项 `skipped`、0项错误、0项审计拦截；
完整Source（含元数据）更新前后逐文件SHA256相同。

这不是将12项标成“最新”，也没有切断来源：上游以后恢复原路径仍可继续检查。
新版本真实替换整个目录的既有语义没有改变，后续真实升级仍须外置备份及许可校验；
此补丁不承诺自动合并本地修改或自动审核未来的新许可证。
浏览器桥扩展未连接，本次不宣称已操作页面按钮。

## 回退

备份与验收证据：`~/.local/state/skillshare-onboarding/update-repair-20261026/`。
包含修复前完整Source、原用户服务drop-in、上游声明摘要和真实Update结果。
若回退UI，仅将当前drop-in的ExecStart从fwd3改回fwd2，再运行
`systemctl --user daemon-reload` 和 `systemctl --user restart skillshare.service`。
不要整体覆盖全局配置、Source或Git；许可附件恢复无须随UI回退。

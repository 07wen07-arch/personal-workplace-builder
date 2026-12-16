# 个人工作台中心

用 Python 3.10+ 运行本 Skill 内的 scripts/hub.py，无需第三方库。Windows 可用 py -3。下文 hub.py 均使用实际脚本绝对路径。默认根目录为用户主目录下的 PersonalWorkplaces。已设置的 PWB_HOME 或显式传入的 --home 路径优先。测试使用隔离目录。中心放在 Skill 和代码仓库之外，私人数据不随 Skill 分发。

## 定位与接续

1. 优先沿用用户指定的项目、已有根目录和当前会话。读 preferences.json、registry.json 和目标项目记录。初次使用在专用空目录执行 `py -3 hub.py init`，后续可用 refresh 重新生成 index.html。自定义路径写在子命令之前，例如 `py -3 hub.py --home "D:/MyApps" init`。中心无法写入时继续可做的项目工作，明确未登记状态。
2. 新项目在 projects/<id>/ 下保存 app/、docs/plan.md、docs/preview.html 和 workbench.json。用户已有项目留在原处。id 用简短稳定的小写英文标识。记录 name、id、项目路径、阶段、确认范围、入口、版本、保存位置、验证结果与待办。阶段从待确认、已确认、开发中、待验收至已交付，按任务跳过不适用阶段。确认记录应基于用户原话。跨会话优先找对应项目，无法区分多个候选才询问。
3. preferences.json 的 personal 与 domains 分别保存用户明确要求沿用的个人、领域偏好，合并时保留未知字段。项目特例只写入项目记录。不要写入密钥和原始业务数据。

## 操作示例

```text
py -3 hub.py register study --name "学习工作台" --category "学习" --version 1.0 --entry "D:/Projects/study/index.html" --data "浏览器本地保存，设置中导出 JSON"
py -3 hub.py backup study "D:/Projects/study/data"
py -3 hub.py refresh
```

- 登记使用已验证的 HTML 文件或 HTTP(S) 入口。更新时用相同 id、完整参数和 --update。由主智能体串行登记。入口中不包含凭据、临时令牌或敏感查询参数。登记前实际测试地址可达，脚本只检查地址格式或本地文件存在性。
- 中心为静态 HTML。桌面工具和需启动服务的项目要额外交付独立启动器、停止方法及本地 HTML 启动说明页，中心指向说明页或已常驻的可用地址。浏览器不会代为执行本地程序。收藏和最近打开记录在当前浏览器，清理站点数据或切换浏览器可能失效。
- backup 仅打包指定的静态数据目录至 backups/<id>/ 并检查 ZIP 完整性。数据库应先按对应机制导出一致快照，浏览器数据先从应用导出。恢复时解压到新目录并验证，不覆盖原件。已存在的注册表损坏时先保留原件并核查，不自动重置。

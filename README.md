# PI Manager System

PI Manager 的桌面客户端和后端服务。`client/` 使用 PySide6，`backend/` 使用 FastAPI 和 SQLite。Web 界面见 [PI Manager Vue Frontend](https://github.com/AraiShia/PI-Manager-Vue-Frontend)。

## 本地配置

| 配置项 | 默认行为 |
| --- | --- |
| `PI_API_URL` | 桌面客户端连接 `http://127.0.0.1:8000` |
| `PI_FRONTEND_URL` | 内嵌页面使用 `http://127.0.0.1:5173`，可在本地设置中覆盖 |
| `PI_UPDATE_SERVER` | 留空时关闭自动检查更新 |

请在启动客户端前设置环境变量。部门名称和数据库配置均为示例。请勿在客户端源码、安装包或版本库中写入数据库密码。`client/config/local_settings*.json` 是本机设置，首次运行时会生成。

## 单据与数据

公开版本只包含示例数据和空白表格。导出前请在本地配置公司信息、收款资料及单据映射。不要将填写后的工作簿、客户订单、个人签章、上传文件或生产配置提交到 Git。采购单的内部型号字段使用 `internal_code`。

## 许可

本项目原创代码采用 [MIT + NO CLAUDE License（MITNC-1.0）](LICENSE)。该许可证对部分使用方设有限制，完整条款见许可证正文。第三方组件和依赖保留各自的许可证。

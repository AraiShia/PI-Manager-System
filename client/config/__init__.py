# 配置模块
"""
client/config - 本地配置管理

包含：
- config.py (父级): API配置、数据库配置 (Config类)
- local_settings_manager.py: 本地设置文件读写
- product_categories.py: 产品类目定义
"""

# 导入 Config 类（从父级 config.py）
import sys
import os

# 获取 client 目录的父目录路径
_client_dir = os.path.dirname(os.path.dirname(__file__))
_config_py_path = os.path.join(_client_dir, 'config.py')

# 动态导入 Config 类
if os.path.exists(_config_py_path):
    import importlib.util
    spec = importlib.util.spec_from_file_location("parent_config", _config_py_path)
    parent_config_module = importlib.util.module_from_spec(spec)
    sys.modules['parent_config'] = parent_config_module
    spec.loader.exec_module(parent_config_module)
    Config = parent_config_module.Config
else:
    # 如果不存在，创建一个默认的 Config 类
    class Config:
        API_BASE_URL = os.environ.get("PI_API_URL", "http://127.0.0.1:8000")
        WEB_FRONTEND_URL = os.environ.get("PI_FRONTEND_URL", "http://127.0.0.1:5173")
        APP_VERSION = "v1.0.1.5"
        UPDATE_SERVER_URL = os.environ.get("PI_UPDATE_SERVER", "").rstrip("/")
        AUTO_CHECK_UPDATE = bool(UPDATE_SERVER_URL)
        # 2026-06-29 修复：兜底 Config 缺少 MACHINE_DEPT_MAP / DEPARTMENT_DB_CONFIG，
        # 防止打包后 utils.machine_id 调用 Config.MACHINE_DEPT_MAP、
        # auth.py 读取 Config.DEPARTMENT_DB_CONFIG 填充部门下拉时崩溃/为空
        MACHINE_DEPT_MAP = {}
        DEPARTMENT_DB_CONFIG = {
            "S": {
                "name": "S - 部门 S",
                "db_name": "pi_manager_S",
                "db_host": "localhost",
                "db_port": 3306,
                "db_user": "",
                "db_password": ""
            },
            "W": {
                "name": "W - 部门 W",
                "db_name": "pi_manager_W",
                "db_host": "localhost",
                "db_port": 3306,
                "db_user": "",
                "db_password": ""
            },
            "M": {
                "name": "M - 部门 M",
                "db_name": "pi_manager_M",
                "db_host": "localhost",
                "db_port": 3306,
                "db_user": "",
                "db_password": ""
            },
            "D": {
                "name": "D - 部门 D",
                "db_name": "pi_manager_D",
                "db_host": "localhost",
                "db_port": 3306,
                "db_user": "",
                "db_password": ""
            }
        }
        DB_HOST = "localhost"
        DB_PORT = 3306
        DB_USER = "pi_user"
        DB_PASSWORD = os.environ.get("PI_DB_PASSWORD", "")
        DB_NAME = "pi_manager"

# 导入本地设置管理器
from .local_settings_manager import (
    load_local_settings,
    save_local_settings,
    get_setting,
    set_setting,
    get_profit_margin,
    get_exchange_rate,
    save_profit_margin,
    save_exchange_rate,
    load_system_config
)

__all__ = [
    # Config 类（从父级 config.py 导入）
    'Config',
    
    # 本地设置管理器
    'load_local_settings',
    'save_local_settings',
    'get_setting',
    'set_setting',
    'get_profit_margin',
    'get_exchange_rate',
    'save_profit_margin',
    'save_exchange_rate',
    'load_system_config'
]

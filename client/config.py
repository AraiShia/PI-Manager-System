# -*- coding: utf-8 -*-
import os

class Config:
    API_BASE_URL = os.environ.get("PI_API_URL", "http://127.0.0.1:8000")
    WEB_FRONTEND_URL = os.environ.get("PI_FRONTEND_URL", "http://127.0.0.1:5173")

    # 自动更新配置
    APP_VERSION = "v1.0.1.5"  # 客户端版本号
    UPDATE_SERVER_URL = os.environ.get("PI_UPDATE_SERVER", "").rstrip("/")
    AUTO_CHECK_UPDATE = bool(UPDATE_SERVER_URL)

    # 机器码 → 部门（租户）映射表
    # 用于客户端机器码自动识别所属公司/租户。
    # key: 机器码（由 utils.machine_id.get_machine_code() 获取）
    # value: 部门 ID，需与 DEPARTMENT_DB_CONFIG 的 key 一致
    MACHINE_DEPT_MAP = {
    }

    # 部门数据库配置映射（隐藏，不对外显示）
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

    # 默认数据库配置（用于环境变量覆盖）
    DB_HOST = os.environ.get("PI_DB_HOST", "localhost")
    DB_PORT = int(os.environ.get("PI_DB_PORT", "3306"))
    DB_USER = os.environ.get("PI_DB_USER", "pi_user")
    DB_PASSWORD = os.environ.get("PI_DB_PASSWORD", "")
    DB_NAME = os.environ.get("PI_DB_NAME", "pi_manager")
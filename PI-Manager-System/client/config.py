# -*- coding: utf-8 -*-
import os

class Config:
    API_BASE_URL = os.environ.get("PI_API_URL", "http://127.0.0.1:8000")
    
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
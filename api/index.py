# api/index.py
import os
import sys

# 让 "src" 可被导入
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

# 从你的应用里拿到 Flask app（WSGI）
from src.main import app as flask_app

# 关键：把模块级变量命名为 `app`，直接暴露 WSGI callable
app = flask_app

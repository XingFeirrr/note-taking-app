# src/main.py
import os
import sys
import logging
from flask import Flask, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv
from sqlalchemy import inspect, text

# --------------------- 基础初始化 ---------------------
# 保证 src 模块可导入
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.models.user import db
from src.routes.user import user_bp
from src.routes.note import note_bp
from src.routes.ai import ai_bp

# 日志配置
logging.basicConfig(level=logging.INFO)

# 路径定义
ROOT_DIR = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
STATIC_DIR = os.path.join(os.path.dirname(__file__), 'static')

# Flask 基本配置
app = Flask(__name__, static_folder=STATIC_DIR)
app.config['SECRET_KEY'] = 'asdf#FGSgvasgf$5$WGT'
CORS(app)

# 加载 .env（仅在本地）
load_dotenv()

# --------------------- 数据库配置 ---------------------
DATABASE_URL = os.getenv('DATABASE_URL')

if DATABASE_URL:
    # ✅ 云端（Supabase/Postgres）环境
    if DATABASE_URL.startswith("postgresql://"):
        DATABASE_URL = DATABASE_URL.replace("postgresql://", "postgresql+pg8000://")

    app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
    logging.info("✅ Using Supabase/Postgres as database (cloud environment).")

else:
    # ✅ 本地开发环境：使用 SQLite
    DB_PATH = os.path.join(ROOT_DIR, 'database', 'app.db')
    # ⚠️ 仅在本地执行 os.makedirs；Vercel 上这一步会报错
    if not os.path.exists(os.path.dirname(DB_PATH)):
        os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{DB_PATH}"
    logging.info(f"💾 Using local SQLite at {DB_PATH}")

# SQLAlchemy 基础配置
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

# --------------------- 本地 SQLite 初始化逻辑 ---------------------
def is_sqlite_uri(uri: str) -> bool:
    return uri.startswith("sqlite:")

with app.app_context():
    if is_sqlite_uri(app.config['SQLALCHEMY_DATABASE_URI']):
        logging.info("🛠 Initializing local SQLite schema...")
        db.create_all()

        # 检查 note 表的 order 列是否存在（仅在 SQLite）
        try:
            conn = db.engine.connect()
            inspector = inspect(db.engine)
            columns = [col['name'] for col in inspector.get_columns('note')]
            if 'order' not in columns:
                conn.execute(text('ALTER TABLE note ADD COLUMN "order" INTEGER DEFAULT 0'))
                logging.info('✅ Added "order" column to note table (SQLite).')
            conn.close()
        except Exception as e:
            logging.warning(f"⚠️ SQLite patch not needed or failed: {e}")
    else:
        logging.info("⛅ Cloud DB detected (Postgres). Skipping create_all().")

# --------------------- 蓝图注册 ---------------------
app.register_blueprint(user_bp, url_prefix='/api')
app.register_blueprint(note_bp, url_prefix='/api')
app.register_blueprint(ai_bp, url_prefix='/api')

# --------------------- 路由 ---------------------
@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve(path):
    if app.static_folder is None:
        return "Static folder not configured", 404

    full_path = os.path.join(app.static_folder, path)
    if path != "" and os.path.exists(full_path):
        return send_from_directory(app.static_folder, path)

    index_path = os.path.join(app.static_folder, 'index.html')
    if os.path.exists(index_path):
        return send_from_directory(app.static_folder, 'index.html')

    return "index.html not found", 404

@app.route('/healthz')
def health_check():
    return "ok", 200

@app.route('/src/')
def home():
    return 'Hello from Vercel!'

# --------------------- 本地调试入口 ---------------------
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)

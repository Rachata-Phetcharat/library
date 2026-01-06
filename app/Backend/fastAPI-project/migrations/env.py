import os
import sys
from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context
from dotenv import load_dotenv

# 1. จัดการ Path เพื่อให้ Alembic มองเห็นโฟลเดอร์ app
# ถอยหลังจาก migrations/ ขึ้นไป 1 ระดับเพื่อหา .env และโฟลเดอร์ app
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

# 2. โหลดค่าจากไฟล์ .env
load_dotenv(os.path.join(BASE_DIR, ".env"))

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
database_url = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# 3. ตั้งค่า config object
config = context.config

# บรรทัดสำคัญ: บังคับให้ Alembic ใช้ URL จาก .env แทนที่ใน alembic.ini
config.set_main_option("sqlalchemy.url", database_url)

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# 4. เชื่อมต่อ Metadata ของ Model เพื่อให้คำสั่ง --autogenerate ทำงานได้
# ตรวจสอบว่าใน app/database.py มีการประกาศ Base ไว้
from app.database import Base 
target_metadata = Base.metadata

def run_migrations_offline() -> None:
    """รันในโหมด Offline"""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online() -> None:
    """รันในโหมด Online (ปกติเราใช้โหมดนี้)"""
    # ใช้ค่าคอนฟิกที่เราเซตไว้ใน config.set_main_option ด้านบน
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, 
            target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
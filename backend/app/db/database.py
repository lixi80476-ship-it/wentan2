# 把 models 里面定义的四张表给创建出来
from app.config import Settings
from sqlalchemy import create_engine
from app.db.models import Base
from sqlalchemy.orm import sessionmaker
settings = Settings()
# 创建数据库引擎 连接数据库的地址 (还没有实际连接)
engine = create_engine(settings.sqlite_url)
# 把四张表全部创建出来(空表)
def init_db():
    Base.metadata.create_all(engine)

SessionLocal = sessionmaker(bind=engine)
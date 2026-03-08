# 用户问了问题后 比如说创建一个我的论文 需要保存 工作区
# 用户的工作区信息 包括论文的内容 以及相关的文件 聊天的历史记录
# models.py定义了这四张表的结构
# projects: id, name, description, created_at
# documents: id,filename, status, project_id, created_at
# chatsessions: id, project_id, created_at
# messages: id, content, session_id, created_at, role
from sqlalchemy import Column, ForeignKey, Integer, String, DateTime
from sqlalchemy.orm import DeclarativeBase
class Base(DeclarativeBase):
    pass
# projects: id, name, description, created_at
class Project(Base):
    __tablename__ = "projects"
    project_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String, index=True)
    created_at = Column(DateTime)

# documents: id,filename, status, project_id, created_at
class Document(Base):
    __tablename__ = "documents"
    document_id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, index=True)
    status = Column(String, index=True)
    project_id = Column(Integer, ForeignKey("projects.project_id"), index=True)
    created_at = Column(DateTime)

# ChatSessions: id, project_id, created_at
class ChatSession(Base):
    __tablename__ = "chat_sessions"
    session_id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.project_id"), index=True)
    created_at = Column(DateTime)

# messages: id, content, session_id, created_at, role
class Message(Base):
    __tablename__ = "messages"
    message_id = Column(Integer, primary_key=True, index=True)
    content = Column(String, index=True)
    session_id = Column(Integer, ForeignKey("chat_sessions.session_id"), index=True)
    created_at = Column(DateTime)
    role = Column(String, index=True)
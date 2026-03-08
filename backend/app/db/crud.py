from datetime import datetime
from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.db.models import Project, Document, ChatSession, Message

# 创建项目 删除项目 获取全部项目 功能 
def create_project(db: Session, name: str, description: str):
  project = Project(name=name, description=description)
  db.add(project)
  db.commit()
  db.refresh(project)

def delete_project(db: Session, project_id: int):
  project = db.query(Project).filter(Project.project_id == project_id).first()
  db.delete(project)
  db.commit()

def get_projects(db: Session):
  return db.query(Project).all()

# 创建文件 删除文件 获取全部文件 功能
def create_document(db: Session, filename: str, project_id: int):
  document = Document(filename=filename, project_id=project_id,status="pending",created_at=datetime.now())
  db.add(document)
  db.commit()
  db.refresh(document)
  return document

def delete_document(db: Session, document_id: int):
  document = db.query(Document).filter(Document.document_id == document_id).first()
  db.delete(document)
  db.commit()

def get_documents(db: Session, project_id: int):
  return db.query(Document).filter(Document.project_id == project_id).all()


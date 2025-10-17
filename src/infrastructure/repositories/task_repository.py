from typing import List, Optional
from datetime import datetime, date
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from domain.contracts.task_repository_interface import TaskRepositoryInterface
from domain.entities.task import Task
from domain.enums.priority import Priority
from domain.enums.status import Status
from infrastructure.database import get_session
from infrastructure.models.task_entity import TaskEntity


class TaskRepository(TaskRepositoryInterface):
    
    def __init__(self, session_factory=get_session):
        self._session_factory = session_factory
    
    def _get_session(self) -> Session:
        return self._session_factory()
    
    def save_all(self, entities: List[Task]) -> bool:
        session = self._get_session()
        try:
            for task in entities:
                existing = session.query(TaskEntity).filter(TaskEntity.id == task.id).first()
                if existing:
                    # Update existing entity
                    existing.title = task.title
                    existing.description = task.description
                    existing.category = task.category
                    existing.priority = task.priority
                    existing.status = task.status
                    existing.due_date = task.due_date
                    existing.completed_at = task.completed_at
                else:
                    # Create new entity
                    entity = TaskEntity(
                        id=task.id,
                        title=task.title,
                        description=task.description,
                        category=task.category,
                        priority=task.priority,
                        status=task.status,
                        created_at=task.created_at,
                        due_date=task.due_date,
                        completed_at=task.completed_at
                    )
                    session.add(entity)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"[ERRO] Erro ao salvar: {e}")
            return False
        finally:
            session.close()
    
    def load_all(self) -> List[Task]:
        session = self._get_session()
        try:
            entities = session.query(TaskEntity).all()
            return [self.toTask(entity) for entity in entities]
        except Exception as e:
            print(f"[ERRO] Erro ao carregar: {e}")
            return []
        finally:
            session.close()
    
    def exists(self, entity_id: str) -> bool:
        session = self._get_session()
        try:
            return session.query(TaskEntity).filter(TaskEntity.id == entity_id).count() > 0
        finally:
            session.close()
    
    def delete_by_id(self, entity_id: str) -> bool:
        session = self._get_session()
        try:
            entity = session.query(TaskEntity).filter(TaskEntity.id == entity_id).first()
            if entity:
                session.delete(entity)
                session.commit()
                return True
            return False
        except Exception:
            session.rollback()
            return False
        finally:
            session.close()
    
    def delete(self, entity_id: str) -> bool:
        """Delete entity by ID (same as delete_by_id, for backwards compatibility)"""
        session = self._get_session()
        try:
            entity = session.query(TaskEntity).filter(TaskEntity.id == entity_id).first()
            if entity:
                session.delete(entity)
                session.commit()
                return True
            return False
        except Exception:
            session.rollback()
            return False
        finally:
            session.close()
    
    def get_by_id(self, entity_id: str) -> Optional[Task]:
        session = self._get_session()
        try:
            entity = session.query(TaskEntity).filter(TaskEntity.id == entity_id).first()
            return self.toTask(entity) if entity else None
        finally:
            session.close()
    
    def count_all(self) -> int:
        session = self._get_session()
        try:
            return session.query(TaskEntity).count()
        finally:
            session.close()
    
    def clear_all(self) -> bool:
        session = self._get_session()
        try:
            session.query(TaskEntity).delete()
            session.commit()
            return True
        except Exception:
            session.rollback()
            return False
        finally:
            session.close()
    
    def find_by_category(self, category: str) -> List[Task]:
        session = self._get_session()
        try:
            entities = session.query(TaskEntity).filter(TaskEntity.category == category).all()
            return [self.toTask(entity) for entity in entities]
        finally:
            session.close()
    
    def find_by_status(self, status: Status) -> List[Task]:
        session = self._get_session()
        try:
            entities = session.query(TaskEntity).filter(TaskEntity.status == status).all()
            return [self.toTask(entity) for entity in entities]
        finally:
            session.close()
    
    def find_by_priority(self, priority: Priority) -> List[Task]:
        session = self._get_session()
        try:
            entities = session.query(TaskEntity).filter(TaskEntity.priority == priority).all()
            return [self.toTask(entity) for entity in entities]
        finally:
            session.close()
    
    def find_overdue_tasks(self, reference_date: date) -> List[Task]:
        session = self._get_session()
        try:
            entities = session.query(TaskEntity).filter(
                and_(TaskEntity.due_date < reference_date, TaskEntity.status == Status.PENDING)
            ).all()
            return [self.toTask(entity) for entity in entities]
        finally:
            session.close()
    
    def find_by_title_containing(self, title_part: str) -> List[Task]:
        session = self._get_session()
        try:
            entities = session.query(TaskEntity).filter(TaskEntity.title.contains(title_part)).all()
            return [self.toTask(entity) for entity in entities]
        finally:
            session.close()
    
    def search_tasks(self, query: str) -> List[Task]:
        session = self._get_session()
        try:
            entities = session.query(TaskEntity).filter(
                or_(TaskEntity.title.contains(query), TaskEntity.description.contains(query))
            ).all()
            return [self.toTask(entity) for entity in entities]
        finally:
            session.close()
    
    def get_tasks_by_date_range(self, start_date: date, end_date: date) -> List[Task]:
        session = self._get_session()
        try:
            entities = session.query(TaskEntity).filter(
                and_(TaskEntity.due_date >= start_date, TaskEntity.due_date <= end_date)
            ).all()
            return [self.toTask(entity) for entity in entities]
        finally:
            session.close()
    
    def create_backup(self) -> bool:
        return True
    
    # =============================================================================
    # BaseRepositoryInterface Implementation (missing methods)
    # =============================================================================
    
    def save(self, entity: Task) -> bool:
        """Save a single entity (create or update)"""
        return self.save_all([entity])
    
    def find_by_id(self, entity_id: str) -> Optional[Task]:
        """Find entity by ID (alias for get_by_id)"""
        return self.get_by_id(entity_id)
    
    def find_all(self) -> List[Task]:
        """Find all entities (alias for load_all)"""
        return self.load_all()
    
    def exists_by_id(self, entity_id: str) -> bool:
        """Check if entity exists by ID (alias for exists)"""
        return self.exists(entity_id)
    
    def count(self) -> int:
        """Count total entities (alias for count_all)"""
        return self.count_all()
    

    
    # =============================================================================
    # Entity Mapping Methods
    # =============================================================================
    
    def toTask(self, entity: TaskEntity) -> Task:
        """Convert database TaskEntity to domain Task"""
        task = Task._create_from_storage(
            title=entity.title,
            description=entity.description,
            category=entity.category,
            priority=entity.priority,
            due_date=entity.due_date
        )
        task.id = entity.id
        task.status = entity.status
        task.created_at = entity.created_at
        task.completed_at = entity.completed_at
        return task
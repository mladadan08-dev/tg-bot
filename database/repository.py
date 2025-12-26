from datetime import datetime

from database.db import SessionLocal
from database.models import User, Message, Knowledge


def get_or_create_user(platform, platform_id):
    platform_id = str(platform_id)
    db = SessionLocal()
    try:
        user = db.query(User).filter_by(
            platform=platform,
            platform_id=platform_id
        ).first()

        if user:
            return user.id

        user = User(platform=platform, platform_id=platform_id)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user.id
    finally:
        db.close()


def save_message(user_id, question, answer):
    db = SessionLocal()
    try:
        msg = Message(
            user_id=user_id,
            question=question,
            answer=answer
        )
        db.add(msg)
        db.commit()
    finally:
        db.close()


def replace_knowledge(source, contents):
    db = SessionLocal()
    try:
        db.query(Knowledge).delete()
        for c in contents:
            db.add(
                Knowledge(
                    source=source,
                    content=c,
                    updated_at=datetime.utcnow()
                )
            )
        db.commit()
    finally:
        db.close()


def get_knowledge():
    db = SessionLocal()
    try:
        rows = db.query(Knowledge.content).all()
        return [r[0] for r in rows]
    finally:
        db.close()

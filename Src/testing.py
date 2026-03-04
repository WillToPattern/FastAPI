from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, Session

# Create engine
engine = create_engine('sqlite:///test.db', echo=True)
Base = declarative_base()

# Define model
class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    email = Column(String(100))

# Create tables
Base.metadata.create_all(engine)

# Fill database with sample data
print("\n📝 Adding users to database...")
with Session(engine) as session:
    # Check if data already exists
    existing = session.query(User).count()
    
    if existing == 0:
        users = [
            User(name="Alice", email="alice@gmail.com"),
            User(name="Bob", email="bob@gmail.com"),
            User(name="Charlie", email="charlie@gmail.com"),
            User(name="Diana", email="diana@gmail.com")
        ]
        session.add_all(users)
        session.commit()
        print("✅ Added 4 users!")
    else:
        print(f"⚠️  Database already has {existing} users, skipping insert")

# VISUALIZE DATABASE
print("\n" + "="*60)
print("📊 DATABASE VISUALIZATION")
print("="*60)

with Session(engine) as session:
    all_users = session.query(User).all()
    
    # Print as table
    print(f"\n{'ID':<5} | {'Name':<15} | {'Email':<30}")
    print("-" * 60)
    
    for user in all_users:
        print(f"{user.id:<5} | {user.name:<15} | {user.email:<30}")
    
    print(f"\nTotal users: {len(all_users)}")
    print("="*60)

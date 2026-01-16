from fastapi import APIRouter, HTTPException, status
from models.user import User, User_Response
from typing import List

router = APIRouter()

# In-memory storage for users

#generate 10 users
users_db = {i: User(id=i, username=f"user{i}", email=f"user{i}@example.com") for i in range(1, 11)}


@router.get("/", response_model=List[User])
def get_all_users():
    """Return all users."""
    return list(users_db.values())


@router.post("/", response_model=User_Response, status_code=status.HTTP_201_CREATED)
def create_user(user: User):
    """Create a new user. Returns 400 if the id already exists."""
    if user.id in users_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"User with id {user.id} already exists"
        )
    users_db[user.id] = user
    return user


@router.get("/{id}", response_model=User)
def get_user(id: int):
    """Return a user by ID or raise 404."""
    if id not in users_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {id} not found"
        )
    return users_db[id]


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(id: int):
    """Remove user by ID or raise 404."""
    if id not in users_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {id} not found"
        )
    del users_db[id]

import pytest

from generators import generate_created_user_dict
from api.user_api import UserAPI

@pytest.fixture
def create_unique_user():
    """Фикстура для создания и автоматического удаления уникального пользователя"""
    user_data = generate_created_user_dict()
    response = UserAPI.create_user(created_data=user_data)
    
    assert response.status_code == 200
    access_token = response.json().get("accessToken")
    
    yield {
        "user_data": user_data,
        "access_token": access_token
    }
    
    UserAPI.delete_user(access_token)
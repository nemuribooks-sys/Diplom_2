from faker import Faker

fake = Faker()

def generate_created_user_dict():
    return {
        "name": fake.user_name(),
        "email": fake.email(),
        "password": fake.password()
        }

def get_valid_ingredients():
    """Получение валидных хешей ингредиентов"""
    return [
        "61c0c5a71d1f82001bdaaa6d",  # Флюоресцентная булка R2-D3
        "61c0c5a71d1f82001bdaaa6f",  # Мясо бессмертных моллюсков Protostomia
        "61c0c5a71d1f82001bdaaa70",  # Соус Spicy-X
        "61c0c5a71d1f82001bdaaa71",  # Биокотлета из марсианской Магнолии
        "61c0c5a71d1f82001bdaaa72"   # Соус традиционный галактический
        ]
def generate_user_credentials():
    """Генерация случайных учетных данных для входа"""
    return {
        "email": fake.email(),
        "password": fake.password()
        }
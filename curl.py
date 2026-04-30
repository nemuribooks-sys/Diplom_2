class URL:
    BASE_URL = "https://stellarburgers.education-services.ru"
    
    CREATING_ORDER = f'{BASE_URL}/api/orders'
    GET_USER_ORDERS = f'{BASE_URL}/api/orders'
    GET_INGREDIENTS = f'{BASE_URL}/api/ingredients'
    PASSWORD_ECOVERY = f'{BASE_URL}/api/password-reset'
    CREATING_USER = f'{BASE_URL}/api/auth/register'
    LOGIN_PAGE = f'{BASE_URL}/api/auth/login'
    DELETE_USER = f'{BASE_URL}/api/auth/user'
    GET_USER_INFO = f'{BASE_URL}/api/auth/user'

"""Тесты для работы с подписками"""
import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_subscribe_to_user(client: AsyncClient):
    """Тест подписки на пользователя"""
    # Создаем двух пользователей
    await client.post("/api/v1/auth/register", json={
        "first_name": "User1",
        "last_name": "Test",
        "username": "subscriber",
        "password": "password123"
    })
    
    await client.post("/api/v1/auth/register", json={
        "first_name": "User2",
        "last_name": "Test",
        "username": "target_user",
        "password": "password123"
    })
    
    # Логинимся как subscriber
    login_response = await client.post("/api/v1/auth/login", data={
        "username": "subscriber",
        "password": "password123"
    })
    token = login_response.json()["access_token"]
    
    # Подписываемся на target_user (используем username или UUID)
    response = await client.post(
        "/api/v1/subscribe/target_user",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code in [200, 201]


@pytest.mark.asyncio
async def test_subscribe_without_auth(client: AsyncClient):
    """Тест подписки без авторизации"""
    response = await client.post("/api/v1/subscribe/someuser")
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_unsubscribe_from_user(client: AsyncClient):
    """Тест отписки от пользователя"""
    # Создаем двух пользователей
    await client.post("/api/v1/auth/register", json={
        "first_name": "User1",
        "last_name": "Test",
        "username": "follower",
        "password": "password123"
    })
    
    await client.post("/api/v1/auth/register", json={
        "first_name": "User2",
        "last_name": "Test",
        "username": "followed",
        "password": "password123"
    })
    
    # Логинимся
    login_response = await client.post("/api/v1/auth/login", data={
        "username": "follower",
        "password": "password123"
    })
    token = login_response.json()["access_token"]
    
    # Подписываемся
    await client.post(
        "/api/v1/subscribe/followed",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # Отписываемся
    response = await client.delete(
        "/api/v1/subscribe/followed",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code in [200, 204]


@pytest.mark.asyncio
async def test_get_user_followers(client: AsyncClient):
    """Тест получения подписчиков пользователя"""
    # Создаем пользователя
    await client.post("/api/v1/auth/register", json={
        "first_name": "Popular",
        "last_name": "User",
        "username": "popular_user",
        "password": "password123"
    })
    
    # Логинимся
    login_response = await client.post("/api/v1/auth/login", data={
        "username": "popular_user",
        "password": "password123"
    })
    token = login_response.json()["access_token"]
    
    # Получаем подписчиков
    response = await client.get(
        "/api/v1/subscribe/followers",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200


@pytest.mark.asyncio
async def test_get_user_following(client: AsyncClient):
    """Тест получения подписок пользователя"""
    # Создаем пользователя
    await client.post("/api/v1/auth/register", json={
        "first_name": "Active",
        "last_name": "User",
        "username": "active_user",
        "password": "password123"
    })
    
    # Логинимся
    login_response = await client.post("/api/v1/auth/login", data={
        "username": "active_user",
        "password": "password123"
    })
    token = login_response.json()["access_token"]
    
    # Получаем подписки
    response = await client.get(
        "/api/v1/subscribe/following",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200


@pytest.mark.asyncio
async def test_cannot_subscribe_to_self(client: AsyncClient):
    """Тест подписки на самого себя"""
    # Создаем пользователя
    await client.post("/api/v1/auth/register", json={
        "first_name": "Test",
        "last_name": "User",
        "username": "self_subscriber",
        "password": "password123"
    })
    
    # Логинимся
    login_response = await client.post("/api/v1/auth/login", data={
        "username": "self_subscriber",
        "password": "password123"
    })
    token = login_response.json()["access_token"]
    
    # Пытаемся подписаться на себя
    response = await client.post(
        "/api/v1/subscribe/self_subscriber",
        headers={"Authorization": f"Bearer {token}"}
    )
    # Должна быть ошибка (400 или 403)
    assert response.status_code in [400, 403]


@pytest.mark.asyncio
async def test_double_subscribe(client: AsyncClient):
    """Тест двойной подписки"""
    # Создаем двух пользователей
    await client.post("/api/v1/auth/register", json={
        "first_name": "User1",
        "last_name": "Test",
        "username": "double_sub",
        "password": "password123"
    })
    
    await client.post("/api/v1/auth/register", json={
        "first_name": "User2",
        "last_name": "Test",
        "username": "target_double",
        "password": "password123"
    })
    
    # Логинимся
    login_response = await client.post("/api/v1/auth/login", data={
        "username": "double_sub",
        "password": "password123"
    })
    token = login_response.json()["access_token"]
    
    # Первая подписка - успешна
    response1 = await client.post(
        "/api/v1/subscribe/target_double",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response1.status_code in [200, 201]
    
    # Вторая подписка - ошибка или просто OK
    response2 = await client.post(
        "/api/v1/subscribe/target_double",
        headers={"Authorization": f"Bearer {token}"}
    )
    # В зависимости от реализации: может быть 400 (уже подписан) или 200 (идемпотентность)
    assert response2.status_code in [200, 201, 400]


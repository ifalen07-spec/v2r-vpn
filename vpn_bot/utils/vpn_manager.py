import uuid
import aiohttp
from typing import Optional, Dict, Any

from config.settings import VPN_SERVER_URL, VPN_USERNAME, VPN_PASSWORD


class VPNManager:
    """Менеджер для управления VPN сервером (3X-UI / Marzban)"""
    
    def __init__(self):
        self.base_url = VPN_SERVER_URL
        self.username = VPN_USERNAME
        self.password = VPN_PASSWORD
        self.token = None
        self.session = None
    
    async def _get_session(self) -> aiohttp.ClientSession:
        """Получение HTTP сессии"""
        if self.session is None or self.session.closed:
            self.session = aiohttp.ClientSession()
        return self.session
    
    async def login(self) -> bool:
        """Авторизация на VPN сервере"""
        try:
            session = await self._get_session()
            
            # Для 3X-UI
            login_data = {
                "username": self.username,
                "password": self.password
            }
            
            async with session.post(f"{self.base_url}/login", json=login_data) as response:
                if response.status == 200:
                    result = await response.json()
                    if result.get("success"):
                        self.token = result.get("token")
                        return True
            
            # Для Marzban
            async with session.post(f"{self.base_url}/api/token", data={
                "username": self.username,
                "password": self.password
            }) as response:
                if response.status == 200:
                    result = await response.json()
                    self.token = result.get("access_token")
                    return True
            
            return False
        except Exception as e:
            print(f"Ошибка авторизации: {e}")
            return False
    
    async def create_user(self, username: str, uuid_key: str, 
                         limit_gb: int = 100, days: int = 30) -> Optional[Dict[str, Any]]:
        """Создание пользователя на VPN сервере"""
        try:
            session = await self._get_session()
            
            # Если нет токена, пробуем авторизоваться
            if not self.token:
                await self.login()
            
            # Для 3X-UI
            user_config = {
                "id": uuid_key,
                "email": username,
                "limitIp": 0,
                "totalGB": limit_gb * 1024 * 1024 * 1024,  # Конвертация в байты
                "expiryTime": days * 24 * 60 * 60 * 1000,  # Конвертация в миллисекунды
                "enable": True,
                "tgId": None,
                "subId": uuid.uuid4().hex[:16]
            }
            
            headers = {"Authorization": f"Bearer {self.token}"} if self.token else {}
            
            async with session.post(
                f"{self.base_url}/panel/api/inbounds/createUser",
                json=user_config,
                headers=headers
            ) as response:
                if response.status == 200:
                    result = await response.json()
                    return result
            
            # Для Marzban
            marzban_config = {
                "username": username,
                "proxies": {"vless": {}},
                "inbounds": {"vless": ["VLESS"]},
                "data_limit": limit_gb * 1024 * 1024 * 1024,
                "expire": days * 24 * 60 * 60
            }
            
            async with session.post(
                f"{self.base_url}/api/users",
                json=marzban_config,
                headers=headers
            ) as response:
                if response.status in [200, 201]:
                    result = await response.json()
                    return result
            
            return None
        except Exception as e:
            print(f"Ошибка создания пользователя: {e}")
            return None
    
    async def get_subscription_link(self, username: str) -> Optional[str]:
        """Получение ссылки подписки"""
        try:
            session = await self._get_session()
            
            # Для Marzban
            headers = {"Authorization": f"Bearer {self.token}"} if self.token else {}
            
            async with session.get(
                f"{self.base_url}/api/user/{username}",
                headers=headers
            ) as response:
                if response.status == 200:
                    result = await response.json()
                    return result.get("subscription_url")
            
            return None
        except Exception as e:
            print(f"Ошибка получения ссылки: {e}")
            return None
    
    async def delete_user(self, username: str) -> bool:
        """Удаление пользователя"""
        try:
            session = await self._get_session()
            headers = {"Authorization": f"Bearer {self.token}"} if self.token else {}
            
            async with session.delete(
                f"{self.base_url}/api/user/{username}",
                headers=headers
            ) as response:
                return response.status in [200, 204]
            
            return False
        except Exception as e:
            print(f"Ошибка удаления пользователя: {e}")
            return False
    
    async def get_user_stats(self, username: str) -> Optional[Dict[str, Any]]:
        """Получение статистики пользователя"""
        try:
            session = await self._get_session()
            headers = {"Authorization": f"Bearer {self.token}"} if self.token else {}
            
            async with session.get(
                f"{self.base_url}/api/user/{username}",
                headers=headers
            ) as response:
                if response.status == 200:
                    return await response.json()
            
            return None
        except Exception as e:
            print(f"Ошибка получения статистики: {e}")
            return None
    
    async def close(self):
        """Закрытие сессии"""
        if self.session and not self.session.closed:
            await self.session.close()


def generate_vless_key(uuid_key: str, server_host: str, server_port: int = 443, 
                       sni: str = None, path: str = "/") -> str:
    """Генерация VLESS ключа для подключения"""
    if sni is None:
        sni = server_host
    
    key = (
        f"vless://{uuid_key}@{server_host}:{server_port}"
        f"?encryption=none&security=tls&type=ws"
        f"&sni={sni}&host={sni}&path={path}"
        f"#VPN-Access"
    )
    return key


def generate_vmess_key(uuid_key: str, server_host: str, server_port: int = 443,
                       path: str = "/") -> str:
    """Генерация VMess ключа (base64 encoded)"""
    import base64
    import json
    
    config = {
        "v": "2",
        "ps": "VPN-Access",
        "add": server_host,
        "port": str(server_port),
        "id": uuid_key,
        "aid": "0",
        "net": "ws",
        "type": "none",
        "host": server_host,
        "path": path,
        "tls": "tls",
        "sni": server_host
    }
    
    json_str = json.dumps(config)
    encoded = base64.b64encode(json_str.encode()).decode()
    return f"vmess://{encoded}"

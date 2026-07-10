# src/dependencies.py

import os
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from .providers.interfaces.leito_provider_interface import LeitoProviderInterface
from .providers.implementations.leito_sqlite_provider import LeitoMockProvider
from .resources.database import get_aghu_db_session

def get_leito_provider() -> LeitoProviderInterface:
    # Retorna o provedor de dados mockados (e pode alternar para o real futuramente)
    return LeitoMockProvider()

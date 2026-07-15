# src/dependencies.py

import os
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from .providers.interfaces.leito_provider_interface import LeitoProviderInterface
from .providers.implementations.leito_sqlite_provider import LeitoMockProvider
from .providers.interfaces.exame_provider_interface import ExameProviderInterface
from .providers.implementations.exame_sqlite_provider import ExameMockProvider
from .providers.interfaces.status_provider_interface import StatusProviderInterface
from .providers.implementations.status_sqlite_provider import StatusMockProvider
from .providers.interfaces.relatorio_provider_interface import RelatorioProviderInterface
from .providers.implementations.relatorio_sqlite_provider import RelatorioMockProvider
from .resources.database import get_aghu_db_session

def get_leito_provider() -> LeitoProviderInterface:
    # Retorna o provedor de dados mockados (e pode alternar para o real futuramente)
    return LeitoMockProvider()

def get_exame_provider() -> ExameProviderInterface:
    # Retorna o provedor de exames mockados
    return ExameMockProvider()

def get_status_provider() -> StatusProviderInterface:
    # Retorna o provedor de status mockados
    return StatusMockProvider()

def get_relatorio_provider() -> RelatorioProviderInterface:
    # Retorna o provedor de relatórios mockados
    return RelatorioMockProvider()

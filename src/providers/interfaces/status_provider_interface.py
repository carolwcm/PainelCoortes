# src/providers/interfaces/status_provider_interface.py

from abc import ABC, abstractmethod
from typing import Dict, Any

class StatusProviderInterface(ABC):
    @abstractmethod
    async def obter_status_monitoramento(self) -> Dict[str, Any]:
        """Busca as métricas e dados de status para os leitos."""
        pass

# src/providers/interfaces/exame_provider_interface.py

from abc import ABC, abstractmethod
from typing import List, Dict, Any

class ExameProviderInterface(ABC):
    @abstractmethod
    async def obter_exames_monitoramento(self) -> List[Dict[str, Any]]:
        """Busca os dados de exames para a coorte microbiológica."""
        pass

# src/providers/interfaces/leito_provider_interface.py

from abc import ABC, abstractmethod
from typing import List, Dict, Any

class LeitoProviderInterface(ABC):
    @abstractmethod
    async def obter_leitos_monitoramento(self) -> List[Dict[str, Any]]:
        """Busca os dados de leitos e pacientes para a coorte microbiológica."""
        pass

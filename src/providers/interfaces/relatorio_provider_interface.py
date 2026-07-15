# src/providers/interfaces/relatorio_provider_interface.py

from abc import ABC, abstractmethod
from typing import Dict, Any

class RelatorioProviderInterface(ABC):
    @abstractmethod
    async def obter_dados_relatorio(self) -> Dict[str, Any]:
        """Busca os dados de relatórios de coortes e precauções."""
        pass

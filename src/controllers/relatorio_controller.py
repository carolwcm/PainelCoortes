# src/controllers/relatorio_controller.py

from typing import Dict, Any
from datetime import datetime
from ..providers.interfaces.relatorio_provider_interface import RelatorioProviderInterface

async def obter_dados_relatorio(provider: RelatorioProviderInterface) -> Dict[str, Any]:
    dados = await provider.obter_dados_relatorio()
    return {
        **dados,
        "resumo": {
            "ultima_atualizacao": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        }
    }

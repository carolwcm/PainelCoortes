# src/controllers/exame_controller.py

from typing import Dict, Any
from datetime import datetime
from ..providers.interfaces.exame_provider_interface import ExameProviderInterface

async def obter_dados_exames(provider: ExameProviderInterface) -> Dict[str, Any]:
    exames = await provider.obter_exames_monitoramento()
    
    return {
        "exames": exames,
        "resumo": {
            "ultima_atualizacao": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        }
    }

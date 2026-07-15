# src/controllers/status_controller.py

from typing import Dict, Any
from datetime import datetime
from ..providers.interfaces.status_provider_interface import StatusProviderInterface

async def obter_dados_status(provider: StatusProviderInterface) -> Dict[str, Any]:
    dados = await provider.obter_status_monitoramento()
    
    return {
        **dados,
        "resumo": {
            "ultima_atualizacao": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        }
    }

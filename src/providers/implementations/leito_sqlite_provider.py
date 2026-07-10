# src/providers/implementations/leito_sqlite_provider.py

from typing import List, Dict, Any
from ..interfaces.leito_provider_interface import LeitoProviderInterface

class LeitoMockProvider(LeitoProviderInterface):
    async def obter_leitos_monitoramento(self) -> List[Dict[str, Any]]:
        # Dados simulados com base exata na imagem de referência
        return [
            {
                "quarto": "0402A",
                "nome_situacao": "RN JESSICA CAROLINE NEVES DOS SANTOS",
                "prontuario": 22339543,
                "sexo": "M",
                "especialidade": "NEONATOLOGIA",
                "regulados": None,
                "data_internacao": "13/06/2026",
                "tempo_permanencia": 27,
                "perfil_resistencia": None,
                "tipo_precaucao": None,
                "observacao": None
            },
            {
                "quarto": "0402B",
                "nome_situacao": "RN MARIA EDUARDA DOS SANTOS",
                "prontuario": 22357479,
                "sexo": "F",
                "especialidade": "NEONATOLOGIA",
                "regulados": None,
                "data_internacao": "09/07/2026",
                "tempo_permanencia": 1,
                "perfil_resistencia": None,
                "tipo_precaucao": None,
                "observacao": None
            },
            {
                "quarto": "0402C",
                "nome_situacao": "RN ALEXSANDRA DA SILVA FERREIRA",
                "prontuario": 22357537,
                "sexo": "M",
                "especialidade": "NEONATOLOGIA",
                "regulados": None,
                "data_internacao": "09/07/2026",
                "tempo_permanencia": 1,
                "perfil_resistencia": None,
                "tipo_precaucao": None,
                "observacao": None
            },
            {
                "quarto": "0402D",
                "nome_situacao": "RN JOYCICLEIDE JULIANA DA SILVA",
                "prontuario": 22323372,
                "sexo": "M",
                "especialidade": "NEONATOLOGIA",
                "regulados": None,
                "data_internacao": "25/05/2026",
                "tempo_permanencia": 46,
                "perfil_resistencia": None,
                "tipo_precaucao": "P. PADRÃO",
                "observacao": "P. PADRÃO. Vírus respiratórios não detectáveis (LACEN) EM 17/06/26. COVID-19 NEG em 17/06/26.(LACEN). 08/07/26 às 12:33h."
            },
            {
                "quarto": "0402E",
                "nome_situacao": "DESOCUPADO",
                "prontuario": None,
                "sexo": None,
                "especialidade": None,
                "regulados": None,
                "data_internacao": None,
                "tempo_permanencia": None,
                "perfil_resistencia": None,
                "tipo_precaucao": None,
                "observacao": None
            },
            {
                "quarto": "0402F",
                "nome_situacao": "RN RAFAELA BEZERRA LIRA",
                "prontuario": 22301063,
                "sexo": "M",
                "especialidade": "NEONATOLOGIA",
                "regulados": None,
                "data_internacao": "24/04/2026",
                "tempo_permanencia": 77,
                "perfil_resistencia": None,
                "tipo_precaucao": "P. CONTATO",
                "observacao": "Swab Retal: Pseudomonas aeruginosa 24/04/26."
            },
            {
                "quarto": "0402G",
                "nome_situacao": "DESOCUPADO",
                "prontuario": None,
                "sexo": None,
                "especialidade": None,
                "regulados": None,
                "data_internacao": None,
                "tempo_permanencia": None,
                "perfil_resistencia": None,
                "tipo_precaucao": None,
                "observacao": None
            },
            {
                "quarto": "0402H",
                "nome_situacao": "RN DANYELLE FERNANDA SILVA DE QUEIROZ",
                "prontuario": 22311799,
                "sexo": "F",
                "especialidade": "NEONATOLOGIA",
                "regulados": None,
                "data_internacao": "09/05/2026",
                "tempo_permanencia": 62,
                "perfil_resistencia": "Burkholderia",
                "tipo_precaucao": "P. CONTATO",
                "observacao": "Swab Retal: Burkholderia cepacia complexo 18/05/26. Liber em: 22/05/26. Ped 1350507. P. CONTATO."
            },
            {
                "quarto": "0402I",
                "nome_situacao": "DESOCUPADO",
                "prontuario": None,
                "sexo": None,
                "especialidade": None,
                "regulados": None,
                "data_internacao": None,
                "tempo_permanencia": None,
                "perfil_resistencia": None,
                "tipo_precaucao": None,
                "observacao": None
            },
            {
                "quarto": "0402J",
                "nome_situacao": "DESOCUPADO",
                "prontuario": None,
                "sexo": None,
                "especialidade": None,
                "regulados": None,
                "data_internacao": None,
                "tempo_permanencia": None,
                "perfil_resistencia": None,
                "tipo_precaucao": None,
                "observacao": None
            },
            {
                "quarto": "0402K",
                "nome_situacao": "RN ALINE SHEILA LOPES DE OLIVEIRA",
                "prontuario": 22357602,
                "sexo": "M",
                "especialidade": "NEONATOLOGIA",
                "regulados": None,
                "data_internacao": "10/07/2026",
                "tempo_permanencia": 0,
                "perfil_resistencia": None,
                "tipo_precaucao": "P. CONTATO/AEROSSOL",
                "observacao": "Paciente em isolamento combinado."
            },
            {
                "quarto": "0402L",
                "nome_situacao": "RN ISABEL QUITERIA DE JESUS",
                "prontuario": 22357610,
                "sexo": "M",
                "especialidade": "NEONATOLOGIA",
                "regulados": None,
                "data_internacao": "10/07/2026",
                "tempo_permanencia": 0,
                "perfil_resistencia": None,
                "tipo_precaucao": "P. CONTATO",
                "observacao": None
            },
            {
                "quarto": "0404A",
                "nome_situacao": "RN DANIELLE BARBOSA RODRIGUES DA SILVA",
                "prontuario": 22353122,
                "sexo": "M",
                "especialidade": "NEONATOLOGIA",
                "regulados": None,
                "data_internacao": "05/07/2026",
                "tempo_permanencia": 5,
                "perfil_resistencia": None,
                "tipo_precaucao": "P. CONTATO/AEROSSOL",
                "observacao": "Isolamento respiratório + contato."
            },
            {
                "quarto": "0404B",
                "nome_situacao": "DESOCUPADO",
                "prontuario": None,
                "sexo": None,
                "especialidade": None,
                "regulados": None,
                "data_internacao": None,
                "tempo_permanencia": None,
                "perfil_resistencia": None,
                "tipo_precaucao": None,
                "observacao": None
            },
            {
                "quarto": "0404C",
                "nome_situacao": "DESOCUPADO",
                "prontuario": None,
                "sexo": None,
                "especialidade": None,
                "regulados": None,
                "data_internacao": None,
                "tempo_permanencia": None,
                "perfil_resistencia": None,
                "tipo_precaucao": None,
                "observacao": None
            }
        ]

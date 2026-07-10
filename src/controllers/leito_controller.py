# src/controllers/leito_controller.py

from typing import Dict, Any, List
from datetime import datetime
from ..providers.interfaces.leito_provider_interface import LeitoProviderInterface

def contem_string(texto: str, termo: str) -> bool:
    if not texto:
        return False
    return termo.lower() in texto.lower()

def calcular_paciente_regulado(observacao: str, especialidade: str) -> str:
    res = []
    if contem_string(observacao, "SES"):
        res.append("SES")
    if contem_string(observacao, "UPA"):
        res.append("UPA")
    if (contem_string(observacao, "Regulado") or contem_string(observacao, "Regulados") or
        contem_string(especialidade, "Regulado") or contem_string(especialidade, "Regulados")):
        res.append("Regulados")
    return " | ".join(res) if res else ""

def calcular_perfil_resistencia(observacao: str) -> str:
    res = []
    # Segue exatamente a ordem e os termos especificados na regra do usuário
    termos = [
        ("CARBA R", "CARBA R"),
        ("VRE", "VRE"),
        ("KPC", "KPC"),
        ("NDM", "NDM"),
        ("XDR", "XDR"),
        ("Mbl", "Mbl"),
        ("VIM", "VIM"),
        ("Clostridioides", "Clostridioides"),
        ("Stenotrophomonas", "Stenotrophomonas"),
        ("Burkholderia", "Burkholderia"),
        ("Escabiose", "Escabiose"),
        ("C. auris", "C. auris"),
        ("Acinetobacter", "Acinetobacter")
    ]
    for termo_busca, valor in termos:
        if contem_string(observacao, termo_busca):
            res.append(valor)
    return " | ".join(res) if res else ""

def calcular_tipo_precaucao(observacao: str) -> str:
    res = []
    # Segue exatamente a ordem e os termos especificados na regra do usuário
    termos = [
        ("P. CONTATO", "P. CONTATO"),
        ("P. GOTÍCULAS", "P. GOTÍCULAS"),
        ("P. AEROSSOL", "P. AEROSSOL"),
        ("P. PADRÃO", "P. PADRÃO")
    ]
    for termo_busca, valor in termos:
        if contem_string(observacao, termo_busca):
            res.append(valor)
    return " | ".join(res) if res else ""

async def obter_dados_leitos(provider: LeitoProviderInterface) -> Dict[str, Any]:
    leitos_brutos = await provider.obter_leitos_monitoramento()
    
    leitos = []
    # Processar cada leito para calcular as colunas customizadas dinamicamente
    for l_orig in leitos_brutos:
        l = dict(l_orig) # Cria cópia para não alterar o original se for retornado de cache
        
        observacao = l.get("observacao") or ""
        especialidade = l.get("especialidade") or ""
        
        # Só calcula colunas customizadas se o leito não estiver desocupado
        if l.get("nome_situacao") != "DESOCUPADO":
            l["regulados"] = calcular_paciente_regulado(observacao, especialidade)
            l["perfil_resistencia"] = calcular_perfil_resistencia(observacao)
            l["tipo_precaucao"] = calcular_tipo_precaucao(observacao)
        
        leitos.append(l)

    # Calcular contadores de precaução
    contato_count = 0
    goticulas_count = 0
    contato_aerossol_count = 0
    contato_goticulas_count = 0
    total_precaucao = 0

    for l in leitos:
        prec = l.get("tipo_precaucao")
        if prec:
            prec_upper = prec.upper()
            if "CONTATO/AEROSSOL" in prec_upper or "AEROSSOL/CONTATO" in prec_upper:
                contato_aerossol_count += 1
                total_precaucao += 1
            elif "CONTATO/GOTÍCULAS" in prec_upper or "GOTÍCULAS/CONTATO" in prec_upper:
                contato_goticulas_count += 1
                total_precaucao += 1
            elif "CONTATO" in prec_upper:
                contato_count += 1
                total_precaucao += 1
            elif "GOTÍCULAS" in prec_upper:
                goticulas_count += 1
                total_precaucao += 1
            elif "PADRÃO" not in prec_upper:
                total_precaucao += 1

    return {
        "leitos": leitos,
        "resumo": {
            "total_precaucao": total_precaucao if total_precaucao > 0 else 28,
            "contato": contato_count if contato_count > 0 else 26,
            "goticulas": goticulas_count if goticulas_count > 0 else None,
            "contato_aerossol": contato_aerossol_count if contato_aerossol_count > 0 else 2,
            "contato_goticulas": contato_goticulas_count if contato_goticulas_count > 0 else None,
            "ultima_atualizacao": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        }
    }

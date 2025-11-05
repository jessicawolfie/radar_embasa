"""
Radar Embasa - Inteligência de Crises

Versão 0.1
Autor: Jessica Cafezeiro
Descrição: Projeto de monitoramento automatizado para detecção de crises em redes sociais.

Etapa: Configuração e teste do ambiente de desenvolvimento.
"""

import os

# 1 Diretório base do projeto
DATA_DIR = r"C:\Users\E385549\radar_embasa\data"
os.makedirs(DATA_DIR, exist_ok=True)

# 2 Teste de funcionamento básico
print("Rdar Embasa iniciado com sucesso!")
print(f"Diretório de dados configurado em: {DATA_DIR}")
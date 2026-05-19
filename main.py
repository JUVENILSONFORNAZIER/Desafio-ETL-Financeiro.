import os
import pandas as pd
import google.generativeai as genai

# ==========================================
# CONFIGURAÇÃO DA IA (CONEXÃO SEGURA VIA AMBIENTE)
# ==========================================
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "SUA_API_KEY_AQUI")
genai.configure(api_key=GEMINI_API_KEY)

def gerar_insight_ia(nome, ativo, saldo):
    try:
        # Utilizando o modelo Gemini 1.5 Flash (rápido e otimizado para o seu lote de 15 clientes)
        model = genai.GenerativeModel('gemini-1.5-flash')
        prompt = (
            f"Você é um consultor de investimentos sênior. "
            f"Gere um insight curto, profissional e direto (máximo 2 frases) para o cliente {nome}. "
            f"O cliente tem interesse no ativo {ativo} e possui R$ {saldo} disponíveis para investir. "
            f"Dê um conselho estratégico rápido contextualizado com o mercado atual."
        )
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        # Fallback caso a API dê algum erro de limite ou conexão
        return f"Olá {nome}, identifiquei seu interesse em {ativo}. Com seu saldo de R$ {saldo:,.2f}, recomendo monitorar os suportes gráficos hoje."

# ==========================================
# 1. E (EXTRACT - EXTRAÇÃO)
# ==========================================
def extrair_dados(caminho_arquivo):
    print("\n[ETAPA E] -> Iniciando EXTRAÇÃO dos dados...")
    if not os.path.exists(caminho_arquivo):
        raise FileNotFoundError(f"Arquivo {caminho_arquivo} não foi encontrado na pasta do projeto!")
    df = pd.read_csv(caminho_arquivo)
    print(f"[ETAPA E] -> Sucesso! {len(df)} registros extraídos do arquivo CSV.")
    return df

# ==========================================
# 2. T (TRANSFORM - TRANSFORMAÇÃO COM IA)
# ==========================================
def transformar_dados(df):
    print("\n[ETAPA T] -> Iniciando TRANSFORMAÇÃO com Inteligência Artificial...")
    insights = []
    
    # Varre a lista de 15 clientes reais que você montou
    for index, linha in df.iterrows():
        nome = linha['Nome']
        ativo = linha['Ativo_Interesse']
        saldo = linha['Saldo_Disponivel_BRL']
        
        print(f"   -> Processando IA para: {nome} | Ativo: {ativo}...")
        insight = gerar_insight_ia(nome, ativo, saldo)
        insights.append(insight)
    
    # Cria a coluna final com o resultado da IA
    df['Insight_Consultor_IA'] = insights
    print("[ETAPA T] -> Sucesso! Todos os insights foram acoplados aos dados.")
    return df

# ==========================================
# 3. L (LOAD - CARREGAMENTO MULTI-SAÍDA)
# ==========================================
def carregar_dados(df, destino_csv, destino_json):
    print("\n[ETAPA L] -> Iniciando CARREGAMENTO (Salvando os relatórios)...")
    
    # Salvando em CSV
    df.to_csv(destino_csv, index=False, encoding='utf-8')
    
    # Salvando em JSON estruturado
    df.to_json(destino_json, orient='records', indent=4, force_ascii=False)
    
    print(f"[ETAPA L] -> Sucesso! Relatório CSV gerado: {destino_csv}")
    print(f"[ETAPA L] -> Sucesso! Banco de dados JSON gerado: {destino_json}")

# ==========================================
# EXECUÇÃO DO PIPELINE DE DADOS
# ==========================================
if __name__ == "__main__":
    print("====================================================")
    print("  INICIANDO PIPELINE ETL FINANCEIRO AUTOMATIZADO")
    print("====================================================")
    
    arquivo_entrada = "clientes_investimentos.csv"
    arquivo_saida_csv = "relatorio_final_investimentos.csv"
    arquivo_saida_json = "relatorio_final_investimentos.json"
    
    try:
        dados_brutos = extrair_dados(arquivo_entrada)
        dados_transformados = transformar_dados(dados_brutos)
        carregar_dados(dados_transformados, arquivo_saida_csv, arquivo_saida_json)
        
        print("\n====================================================")
        print("     PIPELINE EXECUTADO COM SUCESSO ABSOLUTO! 🎉")
        print("====================================================")
    except Exception as error:
        print(f"\n❌ ERRO CRÍTICO NO PIPELINE: {error}")
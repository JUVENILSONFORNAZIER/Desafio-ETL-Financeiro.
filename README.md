# 📊 Pipeline ETL Financeiro com Inteligência Artificial (Google Gemini)

Este projeto implementa um pipeline **ETL (Extract, Transform, Load)** completo em Python, focado no setor financeiro. O sistema extrai dados de uma base de clientes e seus interesses de investimento, utiliza inteligência artificial generativa para criar insights analíticos personalizados e exporta relatórios consolidados em formatos estruturados.

---

## 🏗️ Arquitetura do Pipeline (Processo ETL)

1. **Extração (Extract):** Leitura automatizada de uma base de dados local em formato `.csv` contendo informações de clientes, saldos disponíveis para investimento e ativos de interesse.
2. **Transformação (Transform):** Enriquecimento dos dados através da integração com a API do **Google Gemini (Modelo 1.5-Flash)**. O sistema gera insights preditivos e conselhos estratégicos personalizados de até duas frases para cada perfil de investidor.
3. **Carga (Load):** Consolidação dos dados transformados e exportação automatizada em múltiplos formatos estruturados: formato `.csv` para análises tabulares rápidas e formato `.json` para persistência de dados complexos.

---

## 🛠️ Tecnologias e Ferramentas Utilizadas

* **Linguagem Principal:** Python 3
* **Manipulação de Dados:** Pandas
* **Inteligência Artificial:** Google Generative AI (Gemini API)
* **Controle de Versão:** Git e GitHub

---

## 🚀 Como Executar o Projeto

### 1. Clonar o Repositório
```bash
git clone [https://github.com/JUVENILSONFORNAZIER/Desafio-ETL-Financeiro.git](https://github.com/JUVENILSONFORNAZIER/Desafio-ETL-Financeiro.git)
cd Desafio-ETL-Financeiro


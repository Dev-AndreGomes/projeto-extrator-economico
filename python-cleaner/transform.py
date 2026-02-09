import pandas as pd
from sqlalchemy import create_engine
import sys

# 1. Configuração da conexão
DATABASE_URL = 'postgresql://dados_admin:39728651Dd@localhost:5432/economia_db'

def limpar_dados():
    try:
        engine = create_engine(DATABASE_URL)
        print("🚀 Conectando ao PostgreSQL...")
        
        # 2. Leitura dos dados brutos
        query = "SELECT * FROM indicadores"
        df = pd.read_sql(query, engine)
        
        if df.empty:
            print("⚠️ A tabela 'indicadores' está vazia. Nada para limpar.")
            return

        print(f"📊 Dados brutos carregados: {len(df)} linhas.")

        # 3. Processo de Limpeza (Pipeline de Tech Lead)
        
        # A. Remover duplicatas exatas
        df = df.drop_duplicates()
        
        # B. Tratamento de Datas 
        if 'data' in df.columns:
            df['data'] = pd.to_datetime(df['data'], errors='coerce')
        
        # C. Remover linhas onde o valor principal seja Nulo
        if 'valor' in df.columns:
            df = df.dropna(subset=['valor'])
        
        # D. Resetar o índice após as remoções
        df = df.reset_index(drop=True)

        print(f"✅ Limpeza concluída. Registros válidos: {len(df)}")

        # 4. Salvar para o Power BI
        df.to_sql('economia_limpa', engine, if_exists='replace', index=False)
        
        print("💾 Tabela 'economia_limpa' atualizada com sucesso no banco!")

    except Exception as e:
        print(f"❌ Erro crítico no pipeline: {e}")
        sys.exit(1)

if __name__ == "__main__":
    limpar_dados()
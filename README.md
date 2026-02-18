Eco-Sentinel: Monitoramento Global de Poluição
O Eco-Sentinel é um dashboard interativo desenvolvido em Python para monitorar a qualidade do ar em tempo real em diversas metrópoles globais.
O projeto integra coleta de dados via API, processamento de dados e visualização geoespacial.

#Funcionalidades
Monitoramento em Tempo Real: Coleta de dados de poluentes (CO, NO2, O3, SO2) através da API OpenWeather.
Visualização Geoespacial: Mapa interativo mostrando o Índice de Qualidade do Ar (AQI) em diferentes cidades.
Análise de Métricas: Painel com o total de registros coletados, pior índice detectado e status atualizado.
Filtros Dinâmicos: Possibilidade de filtrar os dados por nível de poluição (Boa, Moderada, Pobre, etc.).

#Tecnologias Utilizadas
Python: Linguagem base para o pipeline de dados.
Streamlit: Framework utilizado para a criação da interface do dashboard.
Pandas: Biblioteca para manipulação e estruturação dos dados históricos.
Plotly: Criação de mapas e gráficos interativos.
Dotenv: Gerenciamento seguro de variáveis de ambiente e chaves de API.

#Estrutura do Projeto
src/: Contém os scripts de coleta (collector.py), processamento (processor.py) e a interface (dashboard.py).
data/: Armazena o histórico de poluição em formato CSV (ignorado no versionamento por segurança).
requisitos.txt: Lista de dependências para instalação do projeto.

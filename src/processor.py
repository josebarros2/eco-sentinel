import csv
import os
from datetime import datetime

def processar_aqi(aqi):
    niveis = {
        1: "Boa",
        2: "Moderada",
        3: "Ruim para grupos sensíveis",
        4: "Pobre",
        5: "Muito Pobre / Crítica"
    }
    return niveis.get(aqi, "Indefinido")

def salvar_dados(dados):

    data_path = "data/historico_poluicao.csv"
    
    aqi = dados['list'][0]['main']['aqi']
    classificacao = processar_aqi(aqi)
    componentes = dados['list'][0]['components']

    lat = dados.get('coord', {}).get('lat', 0)
    lon = dados.get('coord', {}).get('lon', 0)
    
    data_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    nova_linha = {
        'data_hora': data_hora,
        'aqi': aqi,
        'classificacao': classificacao,
        'latitude': lat,
        'longitude': lon,
        'co': componentes['co'],
        'no2': componentes['no2'],
        'o3': componentes['o3']
    }
    
    file_exists = os.path.isfile(data_path)
   
    with open(data_path, mode='a', newline='', encoding='utf-8') as f:
     
        campos = ['data_hora', 'aqi', 'classificacao', 'latitude', 'longitude', 'co', 'no2', 'o3']
        writer = csv.DictWriter(f, fieldnames=campos)
        
        if not file_exists:
            writer.writeheader()
        
        writer.writerow(nova_linha)
    
    print(f"✅ Dados de {classificacao} (Lat: {lat}) salvos com sucesso!")
import requests
import os
from dotenv import load_dotenv

import processor 

load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

def buscar_poluicao(lat, lon):
    url = f"http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={API_KEY}"
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            dados = response.json()
            print("\n✅ DADOS REAIS RECEBIDOS!")
          
            processor.salvar_dados(dados) 
            return dados
        else:
           
            print(f"\n⚠️ API inativa (Status {response.status_code}). Usando simulação...")
            dados_simulados = {
                'list': [{
                    'main': {'aqi': 3},
                    'components': {'co': 250.0, 'no2': 15.0, 'o3': 40.0}
                }]
            }
            processor.salvar_dados(dados_simulados)
            return dados_simulados
            
    except Exception as e:
        print(f"\n❌ Ocorreu um erro: {e}")

if __name__ == "__main__":
    buscar_poluicao(25.2048, 55.2708)  # Dubai, Emirados Árabes
    buscar_poluicao(48.8566, 2.3522)   # Paris, França
    buscar_poluicao(-8.0476, -34.8770) # Recife, Brasil
    buscar_poluicao(40.7128, -74.0060) #Nova Iorque, EUA
    buscar_poluicao(35.6895, 139.6917) #Toquio, Japão
    buscar_poluicao(51.5074, -0.1278) #londres, Reino Unido
    buscar_poluicao(-23.5505, -46.6333)# São Paulo, Brasil
    buscar_poluicao(-22.9068, -43.1729) # Rio de Janeiro, Brasil
    buscar_poluicao(41.9028, 12.4964)   # Roma, Itália (Capital)
    buscar_poluicao(25.7617, -80.1918)  # Miami, EUA
    buscar_poluicao(52.3676, 4.9041)    # Amsterdã, Holanda
    buscar_poluicao(39.9042, 116.4074)  # Pequim, China
    buscar_poluicao(37.5665, 126.9780)  # Seul, Coreia do Sul
    buscar_poluicao(21.3069, -157.8583) # Honolulu, Havaí
    buscar_poluicao(-33.4489, -70.6693) # Santiago, Chile
    buscar_poluicao(59.3293, 18.0686)   # Estocolmo, Suécia
    

from fastapi import FastAPI
import requests

app = FastAPI()

API_KEY = '6a33fa384a1b6557ad8c1d65847bc987' #põe a chavinha do portal da transparencia aqui

@app.get('/')
def home():
    return {'mensagem':'Ollá'}

@app.get('/consulta/{cpf}')
def consultar_cpf(cpf:str):
    headers = {
        'chave-api-dados': API_KEY
    }
    # url da pessoa por cpf
    pessoa_fisica = f"https://api.portaldatransparencia.gov.br/api-de-dados/pessoa-fisica?cpf={cpf}"
    pessoa = requests.get(pessoa_fisica,headers=headers).json()
    # url da viagem por cpf
    viagens_por_cpf = f"https://api.portaldatransparencia.gov.br/api-de-dados/viagens?cpf={cpf}"
    viagem = requests.get(viagens_por_cpf,headers=headers).json()
    # url do peti por cpf
    peti_por_cpf_nis = f"https://api.portaldatransparencia.gov.br/api-de-dados/peti?cpf={cpf}"
    peti = requests.get(peti_por_cpf_nis,headers=headers).json()
    # url do pbc por cpf
    bpc_por_cpf_nis = f"https://api.portaldatransparencia.gov.br/api-de-dados/bpc?cpf={cpf}"
    bpc = requests.get(bpc_por_cpf_nis,headers=headers).json()
    
    #dicionário com o resultado dos dados da pessoa
    resultado = {
        'CPF': cpf,
        'Pessoa': pessoa if pessoa else 'Não encontrada',
        'Viagens': len(viagem) if isinstance(viagem, list) else 0, # esse isinstance confere se é uma lista,
        'Bpc': 'Sim' if bpc else 'Não',
        'Peti': 'Sim' if peti else 'Não'
    }

    return resultado
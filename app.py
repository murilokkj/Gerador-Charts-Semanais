#importa as bibliotecas necessárias
import requests
import pandas as pd
import matplotlib.pyplot as plt
import json


#define a chave da API e o usuário
API_KEY = 'de3c0271e9f2e08cd4b2e266d48f1266'
USER = input('Digite o usuário do Last.FM: ').strip()    

#URL da API e parâmetros da requisição
url = "http://ws.audioscrobbler.com/2.0/"

def stats_album_semanal():

    params = {
        'method' :'user.getWeeklyAlbumChart',
        'user': USER,
        'api_key': API_KEY,
        'format': 'json',
        'limit': 25
    }

    request_url = requests.get(url, params=params)  
    data = request_url.json()

    with open("album.json", "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
def get_capa_album(artist, album):
    
        params = {
            'method' :'album.getInfo',
            'artist': artist,
            'album': album,
            'api_key': API_KEY,
            'format': 'json',
        }

        request_url = requests.get(url, params=params)  
        data = request_url.json()       
        
        with open("cover.json", "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)


stats_album_semanal()
get_capa_album()

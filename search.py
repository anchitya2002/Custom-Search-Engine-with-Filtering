from settings import *
import requests
import pandas as pd 
from storage import DBStorage
from urllib.parse import quote_plus

def search_api(query , pages =int(Result_count/10)):
    results = []
    for i in range(0,pages):
        start =i*10 + i
        url = SEARCH_URL.format(
            key = SEARCH_KEY,
            cx = SEARCH_ID,
            query = quote_plus(query),
            start = start
         )
        response = requests.get(url)
        data = response.json()

        results += data['items']

    res_df =pd.DataFrame.from_dict(results) 
    res_df['rank'] = list(range(1 , res_df.shape[0] + 1)) # new column in pandas
    res_df = res_df[['link' , 'rank' , 'snippet' , 'title']]
    return res_df

def scrape_link(links):
    html =[]
    for link in links:
        try:
            data = requests.get(link ,timeout=5)
            html.append(data)

        except RequestException:
            html.append("")

def search(query):
    columns = ['query', 'rank' , 'link' ,'title' , 'snippet' , 'html' ,'created']
    storage = DBStorage()
    
    stored_results = storage.query_results(query)



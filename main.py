from search import search_api

df = search_api('Baby Stroller')
print(df)

df.to_csv('results.csv', index=False)

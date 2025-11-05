import requests, re
url = "https://kpkoda.ee/kohtutaiturid/kohtutaiturid-kontakt/"
html = requests.get(url).text
for n, e in re.findall(r'([A-ZÕÄÖÜ][a-zõäöü]+ [A-ZÕÄÖÜ][a-zõäöü]+)[\s\S]*?([\w\.-]+@[\w\.-]+)', html):
    print(f"{n};{e}")

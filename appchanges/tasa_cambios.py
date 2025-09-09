import requests as consulta

moneda= input("Ingrese una codigo de moneda").upper()
API_KEY='a528f73ca9648570feee23fa4d69c1e1'
while moneda == '' or not moneda.isalpha():
    moneda= input("Ingrese una codigo de moneda").upper()


#invocando al metodo get con la url especifica
#https://api.exchangeratesapi.io/v1/latest?access_key=a528f73ca9648570feee23fa4d69c1e1&base=EUR&symbols=USD,JPY
r = consulta.get(f'https://api.exchangeratesapi.io/v1/latest?access_key={API_KEY}&base={moneda}&symbols=USD,JPY')

# ejercicio 1, como capturamos el o los rates
respuesta = r.json()#obtenemos la respuesta en formato de diccionario


#ejecicio 2, como capturo errores de peticion http
if r.status_code == 200:
    print("rates: ",respuesta.get('rates'))
    print("USD: ",respuesta['rates']['USD'])
    print("JPY: ",respuesta['rates']['JPY'])
else:
    print("error: ",respuesta['error']['code']+":"+respuesta['error']['message'])    

"""
print("codigo http de respuesta: ",r.status_code)
print("cabecera: ",r.headers['content-type'])
print("encoding: ",r.encoding)
print("respuesta en string",r.text)
print("respuesta en json",r.json() )
"""

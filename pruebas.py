"""
respuesta = {'success': True, 'timestamp': 1757355544, 'base': 'EUR', 'date': '2025-09-08', 'rates': {'USD': 1.175047, 'JPY': 173.442807}} 

print(respuesta['rates'])
print(respuesta.get('rates'))
rates = respuesta.get('rates')
print('USD',rates.get('USD'))
print('JPY',rates.get('JPY'))


error_response={
   "error":{
      "code":"invalid_base_currency",
      "message":"An unexpected error ocurred. [Technical Support: support@apilayer.com]"
   }
}

print("error: ",error_response['error']['code']+":" + error_response['error']['message'])
"""

prueba = "1artuRo"
print( prueba.upper() )

if prueba.isalpha():
    print('Es texto')
else:
    print('Es numero')
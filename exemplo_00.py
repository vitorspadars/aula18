import requests
from pydantic import BaseModel

class PokemonSchema(BaseModel):  # isso é um contrato de dados, um schema de dados, uma view da API
    name: str
    type: str

    class ConfigDict:
        from_attributes = True


def capturar_pokemon(id: int) -> PokemonSchema:
    response = requests.get(f'https://pokeapi.co/api/v2/pokemon/{id}')
    data = response.json()
    data_types = data['types']
    types_list = []
    for type_info in data_types:
        types_list.append(type_info['type']['name'])
    types = ', '.join(types_list)
    return PokemonSchema(name=data['name'], type=types)

if __name__ == '__main__':
    print(capturar_pokemon(151))
    print(capturar_pokemon(66))
    print(capturar_pokemon(15))
    print(capturar_pokemon(1))
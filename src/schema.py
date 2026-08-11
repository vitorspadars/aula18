from pydantic import BaseModel

class PokemonSchema(BaseModel):  # isso é um contrato de dados, um schema de dados, uma view da API
    name: str
    type: str

    class ConfigDict:
        from_attributes = True
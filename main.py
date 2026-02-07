edad:int = 10

PI:float = 3.1416

animal:str = "perro"

mayor_de_edad:bool = False

malteada_de_personajes_de_fnaf:list[str] = ["rockastar freddy", "withered freddy", "funtime freddy", "glamrock freddy", "fredddy", "nightmare freddy", "phantom freddy"]

usuario = {
    "nombre": "SamuelTolosa",
    "edad": 10,
    "profesion": "estudiante",
    "mayor_de_edad": False
}

personaje_de_fnaf:dict[str,str] = {
    "nombre": "funtime freddy",
    "categoria": "funtime",
    "juego": "FNAF 5:Sister Location",
    "año": "dosmildiesciseis"
}

pokemon_estadisticas:dict[str,int] = {
    "health":100,
    "level":100,
    "atq":100,
    "def":100,
    "atq esp":100,
    "def esp":100,
}

if edad >= 18:
    print("eres mayor de edad")
else:
    print("eres menor de edad")
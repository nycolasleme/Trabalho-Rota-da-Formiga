import osmnx as ox

ox.settings.http_user_agent = "RotaFormiga_TCC_Unianchieta/1.0"
ox.settings.requests_timeout = 180

# Lista de servidores alternativos do Overpass API
servidores = [
    "https://overpass.kumi.systems/api",
    "https://maps.mail.ru/osm/tools/overpass/api",
    "https://overpass-api.de/api"
]

for url in servidores:
    try:
        print(f"Tentando baixar via {url} ...")
        ox.settings.overpass_url = url
        G = ox.graph_from_point((-23.1857, -46.8978), dist=1500, network_type="drive")
        ox.save_graphml(G, filepath="jundiai_osm.graphml")
        print("SUCESSO! Arquivo 'jundiai_osm.graphml' salvo na pasta.")
        break
    except Exception as e:
        print(f"Falhou neste servidor: {e}\n")

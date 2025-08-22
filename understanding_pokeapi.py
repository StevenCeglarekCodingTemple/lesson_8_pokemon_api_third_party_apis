import requests

def explore_pokeapi():
    """Explore the PokeAPI structure with Pikachu"""
    
    url = "https://pokeapi.co/api/v2/pokemon/pikachu"
    
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()  # Converting json into a python dictionary
        
        print(f"Name: {data['name'].title()}")
        print(f"ID: {data['id']}")
        print(f"Height: {data['height']} decimeters")
        print(f"Weight: {data['weight']} hectograms")
        
        print("\nStats:")
        for stat_info in data['stats']:
            stat_name = stat_info['stat']['name']
            stat_value = stat_info['base_stat']
            print(f"  {stat_name}: {stat_value}")
        
        print(f"\nSprite URL: {data['sprites']['front_default']}")
        
        print("\nTypes:")
        for type_info in data['types']:
            print(f"  {type_info['type']['name']}")

# Run this to see the API structure
explore_pokeapi()
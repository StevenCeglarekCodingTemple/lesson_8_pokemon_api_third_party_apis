import random
from player import Player
from pokemon import Pokemon

class PokemonGame:
    """Main game class that manages the entire Pokemon CLI Game"""

    def __init__(self):
        self.player = None
        self.wild_pokemon = None

    def start_game(self):
        """Initialize the game and get player info"""
        print("Welcome to Pokemon CLI Adventure")
        player_name = input("What's your name, trainer? ")
        self.player = Player(player_name)
        
        print(f"\nHello {player_name}! Time to choose your starter Pokemon!")
        self.choose_starter()
        
    def choose_starter(self):
        """Let player choose their starting Pokemon"""        

        starters = {
            "1": 'Bulbasaur',
            '2': 'Charmander',
            '3': 'Squirtle'
        }
        
        print("\nChoose your starter Pokemon:")
        print("1. Bulbasaur (Grass type)")
        print("2. Charmander (Fire type)")
        print("3. Squirtle (Water type)")
        
        while True:
            choice = input("Enter 1, 2 or 3: ")
            if choice in starters:
                starter_name = starters[choice]
                starter_data = self.get_pokemon_data(starter_name)
                
                if starter_data:
                    starter = Pokemon(**starter_data)
                    self.player.add_pokemon(starter)
                    print(f"\nYou chose {starter_name}! Great Choice!")
                    break
                else:
                    print("Error loading Pokemon data. Please try again")
            else:
                print("Please enter a valid selection. 1, 2 or 3.")
                
    def get_pokemon_data(self, pokemon_identifier):
        """
        Get Pokemon data from PokeAPI and extract game-relevant information
        
        Args:
            pokemon_identifier: Pokemon name (str) or ID (int)
        
        Returns:
            dict: Pokemon information with keys: name, id, hp, attack, sprite_url, type
            None: if Pokemon not found or error occurred
        """
        url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_identifier}"
        
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            pokemon = {
                'name': data['name'].title(),
                'pokemon_id': data['id'],
                'hp': data['stats'][0]['base_stat'],
                'attack': data['stats'][1]['base_stat'],
                'sprite_url': data['sprites']['front_shiny'],
                'pokemon_type': data['types'][0]['type']['name']
            }
            return pokemon
        else:
            print(f"Error fetching data for pokemon {pokemon_identifier}")
            return None
    
    def show_main_menu(self):
        """Display the main game menu"""
        print(f"\n=== Pokemon Adventure - {self.player.name} ===")
        print("1. Go hunting (find wild Pokemon)")
        print("2. View your collection")
        print("3. Remove Pokemon from collection")
        print("4. Quit game")
        
    def main_game_loop(self):
        """Main game loop"""
        while True:
            self.show_main_menu()
            choice = input("\nWhat would you like to do? ")

            if choice == '1':
                self.go_hunting()
            elif choice == '2':
                self.player.show_collection()
            elif choice == '3':
                self.remove_pokemon_menu()
            elif choice == '4':
                print(f"Thanks for playing!, {self.player.name}! Goodbye")
                break
            else:
                print("Invalid choice. Please try again")
                
# Game initialization template
def create_game():
    """Create and start a new Pokemon game"""
    game = PokemonGame()
    game.start_game()
    game.main_game_loop()
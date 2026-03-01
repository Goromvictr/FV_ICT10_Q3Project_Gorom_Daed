from pyodide.ffi import create_proxy # Import create_proxy to handle JavaScript events
from js import document # Import document to manipulate the DOM

players = [ # List of players
    "Jake Andes",
    "Fil Ayala",
    "Martina Cabrillos",
    "Mary Daed",
    "Gabrielle Damondamon",
    "Mike De Jesus",
    "Joseph Deray",
    "Audrey Dumaguing",
    "Pauline Ecraela",
    "Zion Fabul",
    "Margaux Ferrer",
    "Vic Gorom",
    "Nathan Grande",
    "John Ligas",
    "Marley Manese",
    "Cyrenne Mendez",
    "Danielle Noble",
    "Riso Salapunen",
    "Kirsten Santos",
    "Alexander Tacan",
    "Alfred Taruc",
    "Kurt Tenorio",
    "Nathan Tiongson",
    "Aurora Ubana",
    "Alexi Villanueva",
    "Jarix Zales"
]

def show_players(event): # Function to display the list of players when the button is clicked
    event.preventDefault() # Prevent default button behavior (if any)
    
    # Create the list HTML
    list_html = "<ul>"
    for player in players:
        list_html += f"<li>{player}</li>"
    list_html += "</ul>"
    
    # Display the list
    player_list_div = document.getElementById("player-list")
    player_list_div.innerHTML = list_html
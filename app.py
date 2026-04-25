from flask import Flask, render_template, request, redirect, url_for
import random

app = Flask(__name__)

HISTORY_QUESTIONS = [
    {"question": "In which year did World War II end?", "options": ["1943", "1944", "1945", "1946"], "answer": 2},
    {"question": "Who was the first President of the United States?", "options": ["Thomas Jefferson", "John Adams", "George Washington", "Benjamin Franklin"], "answer": 2},
    {"question": "The Great Wall of China was primarily built to protect against invasions from which direction?", "options": ["South", "East", "West", "North"], "answer": 3},
    {"question": "Which ancient civilization built Machu Picchu?", "options": ["Aztec", "Maya", "Inca", "Olmec"], "answer": 2},
    {"question": "In which century did the French Revolution begin?", "options": ["16th", "17th", "18th", "19th"], "answer": 2},
    {"question": "Who wrote the Indian epic Ramayana?", "options": ["Vyas", "Valmiki", "Kalidas", "Tulsidas"], "answer": 1},
    {"question": "The Taj Mahal was built by Emperor Shah Jahan in memory of whom?", "options": ["His mother", "His wife", "His daughter", "His sister"], "answer": 1},
    {"question": "Which empire was ruled by Genghis Khan?", "options": ["Roman", "Mongol", "Ottoman", "Persian"], "answer": 1},
    {"question": "The Renaissance period began in which country?", "options": ["France", "Germany", "Italy", "Spain"], "answer": 2},
    {"question": "Who discovered America in 1492?", "options": ["Vasco da Gama", "Christopher Columbus", "Amerigo Vespucci", "Ferdinand Magellan"], "answer": 1},
    {"question": "The ancient city of Pompeii was destroyed by which volcano?", "options": ["Mount Etna", "Mount Vesuvius", "Mount Olympus", "Mount Stromboli"], "answer": 1},
    {"question": "Which Indian king built the Brihadeeswarar Temple?", "options": ["Krishnadevaraya", "Rajendra Chola", "Raja Raja Chola I", "Mahendra"], "answer": 2},
    {"question": "World War I began with the assassination of which leader?", "options": ["Winston Churchill", "Archduke Franz Ferdinand", "Kaiser Wilhelm", "Tsar Nicholas"], "answer": 1},
    {"question": "The Maurya Empire was founded by whom?", "options": ["Ashoka", "Chandragupta Maurya", "Bindusara", "Bimbisara"], "answer": 1},
    {"question": "Which civilization developed the first writing system?", "options": ["Egyptians", "Sumerians", "Chinese", "Indus Valley"], "answer": 1},
    {"question": "The Berlin Wall fell in which year?", "options": ["1987", "1988", "1989", "1990"], "answer": 2},
    {"question": "Who was known as the Iron Lady?", "options": ["Angela Merkel", "Margaret Thatcher", "Indira Gandhi", "Golda Meir"], "answer": 1},
    {"question": "The Gupta Empire is known as the Golden Age of which field?", "options": ["Art", "Literature and Science", "Military", "Architecture"], "answer": 1},
    {"question": "Which explorer sailed around the world?", "options": ["Christopher Columbus", "Ferdinand Magellan", "Vasco da Gama", "James Cook"], "answer": 1},
    {"question": "The Quit India Movement was launched in which year?", "options": ["1940", "1942", "1944", "1946"], "answer": 1},
]

GEOGRAPHY_QUESTIONS = [
    {"question": "What is the largest continent by area?", "options": ["Africa", "North America", "Asia", "Europe"], "answer": 2},
    {"question": "Which is the longest river in the world?", "options": ["Amazon", "Nile", "Yangtze", "Mississippi"], "answer": 1},
    {"question": "The capital of Australia is:", "options": ["Sydney", "Melbourne", "Canberra", "Perth"], "answer": 2},
    {"question": "Which mountain range is the longest?", "options": ["Andes", "Rocky Mountains", "Himalayas", "Alps"], "answer": 0},
    {"question": "The Great Barrier Reef is located in which country?", "options": ["Indonesia", "Philippines", "Australia", "Thailand"], "answer": 2},
    {"question": "Which is the smallest country in the world?", "options": ["Monaco", "San Marino", "Vatican City", "Liechtenstein"], "answer": 2},
    {"question": "The Amazon Rainforest is located primarily in which country?", "options": ["Peru", "Colombia", "Brazil", "Venezuela"], "answer": 2},
    {"question": "Which desert is the largest in the world?", "options": ["Gobi", "Sahara", "Arabian", "Kalahari"], "answer": 1},
    {"question": "Mount Everest is located in which mountain range?", "options": ["Andes", "Rockies", "Alps", "Himalayas"], "answer": 3},
    {"question": "Which ocean is the largest?", "options": ["Atlantic", "Indian", "Arctic", "Pacific"], "answer": 3},
    {"question": "The capital of Japan is:", "options": ["Osaka", "Kyoto", "Tokyo", "Yokohama"], "answer": 2},
    {"question": "Which African country has the largest population?", "options": ["Egypt", "South Africa", "Nigeria", "Ethiopia"], "answer": 2},
    {"question": "The K2 mountain is located in which range?", "options": ["Andes", "Himalayas", "Karakoram", "Alps"], "answer": 2},
    {"question": "Which country has the most time zones?", "options": ["Russia", "USA", "China", "France"], "answer": 0},
    {"question": "The Niagara Falls are located between which two countries?", "options": ["USA-Canada", "USA-Mexico", "France-UK", "Australia-NZ"], "answer": 0},
    {"question": "Which is the deepest ocean?", "options": ["Atlantic", "Indian", "Pacific", "Arctic"], "answer": 2},
    {"question": "The capital of India is:", "options": ["Mumbai", "Kolkata", "Chennai", "New Delhi"], "answer": 3},
    {"question": "Which strait separates Asia from North America?", "options": ["Gibraltar", "Bering", "Hormuz", "Malacca"], "answer": 1},
    {"question": "The Danube River flows through how many countries?", "options": ["5", "7", "10", "12"], "answer": 2},
    {"question": "Which country is known as the Land of Rising Sun?", "options": ["China", "Korea", "Japan", "Thailand"], "answer": 2},
]

GAMES = [
    {'id': 1, 'name': 'History Quiz', 'provider': 'Conceptual Gaming', 'image': '📜', 'category': 'history'},
    {'id': 2, 'name': 'Geography Quest', 'provider': 'Conceptual Gaming', 'image': '🌍', 'category': 'geography'},
    {'id': 3, 'name': 'Timeline Challenge', 'provider': 'Conceptual Gaming', 'image': '⏰', 'category': 'history'},
    {'id': 4, 'name': 'World Capitals', 'provider': 'Conceptual Gaming', 'image': '🏛️', 'category': 'geography'},
    {'id': 5, 'name': 'Civilization Match', 'provider': 'Conceptual Gaming', 'image': '🏛️', 'category': 'history'},
    {'id': 6, 'name': 'Flag Quiz', 'provider': 'Conceptual Gaming', 'image': '🚩', 'category': 'geography'},
]

@app.route('/')
def home():
    return render_template('index.html', games=GAMES)

@app.route('/games')
def games():
    category = request.args.get('category')
    if category:
        filtered = [g for g in GAMES if g['category'] == category]
    else:
        filtered = GAMES
    return render_template('games.html', games=filtered)

@app.route('/game/<int:game_id>')
def game(game_id):
    game = next((g for g in GAMES if g['id'] == game_id), None)
    if game:
        return render_template(f'game_{game_id}.html', game=game)
    return redirect(url_for('games'))

@app.route('/api/history-question')
def history_question():
    return random.choice(HISTORY_QUESTIONS)

@app.route('/api/geography-question')
def geography_question():
    return random.choice(GEOGRAPHY_QUESTIONS)

if __name__ == '__main__':
    app.run(debug=True, port=5002)
# simple-text-adventure.py

# This is designed to be very simple, and to showcase
# dictionaries and sets.  In fact, it uses dictionaries
# in some ways that would be better-designed using
# OOP (object-oriented programming).  We'll revisit this
# example and improve upon it when we learn OOP later
# this semester.

# To win the (rather silly) game:
#   get orange
#   go east
#   feed statue

def simpleTextAdventure():
    gameState = getInitialGameState()
    while not gameState['gameOver']:
        currentRoom = getCurrentRoom(gameState)
        print(f'I am in {currentRoom["description"]}')
        print(f'I am carrying {thingsToString(gameState["inventory"])}')
        print(f'I can see {thingsToString(currentRoom["contents"])}')
        verb, noun = getCommand()
        if (verb == 'go'): doGo(gameState, noun)
        elif (verb == 'quit'): print('Goodbye!'); break
        elif (verb == 'get'): doGet(gameState, noun)
        elif (verb in ['put', 'drop']): doPut(gameState, noun)
        elif (verb == 'feed'): doFeed(gameState, noun)

def thingsToString(things):
    things = sorted(things)
    if (len(things) == 0):
        return 'nothing'
    elif (len(things) == 1):
        return thingToString(things[0])
    else:
        result = ''
        for i in range(len(things)):
            if (i > 0):
                if (i == len(things)-1):
                    if (len(things) == 2):
                        result += ' and '
                    else:
                        result += ', and '
                else:
                    result += ', '
            result += thingToString(things[i])
        return result

def thingToString(thing):
    if (thing[-1] == 's'):
        return thing
    elif (thing[0] in 'aeiou'):
        return 'an ' + thing
    else:
        return 'a ' + thing

def doGet(gameState, noun):
    currentRoom = getCurrentRoom(gameState)
    inventory = gameState['inventory']
    contents = currentRoom['contents']
    if (noun in contents):
        contents.remove(noun)
        inventory.add(noun)
    else:
        print('I cannot see that here.')

def doFeed(gameState, noun):
    currentRoom = getCurrentRoom(gameState)
    inventory = gameState['inventory']
    contents = currentRoom['contents']
    if (noun != 'statue'):
        print('I can only feed statues!')
    elif ('statue' not in contents):
        print('I do not see the statue here!')
    elif ('orange' not in inventory):
        print('I need to have food to feed it (like an orange)')
    else:
        inventory.remove('orange')
        print('I fed the statue, and it came alive, and said:')
        print('YOU WIN!!!!!!!')
        gameState['gameOver'] = True

def doPut(gameState, noun):
    currentRoom = getCurrentRoom(gameState)
    inventory = gameState['inventory']
    contents = currentRoom['contents']
    if (noun in inventory):
        inventory.remove(noun)
        contents.add(noun)
    else:
        print('I am not carrying that.')

def doGo(gameState, direction):
    currentRoom = getCurrentRoom(gameState)
    exits = currentRoom['exits']
    if (direction in exits):
        gameState['currentRoomName'] = exits[direction]
    else:
        print(f"I can't go {direction} from here!")

def getCurrentRoom(gameState):
    name = gameState['currentRoomName']
    return gameState[name]

def getCommand():
    while True:
        response = input('Your command --> ')
        print()
        if (response == 'help'):
            print('No help yet!')
        elif (response in ['quit', 'exit', 'bye']):
            return 'quit','now'
        else:
            words = response.split()
            if (len(words) != 2):
                print('Please enter commands in the form VERB NOUN')
                print('Or just enter "help" for more help.')
            else:
                return words

def getInitialGameState():
    return {
        'gameOver': False,
        'currentRoomName' : 'kitchen',
        'inventory': { 'whistle' },
        'kitchen':
            {
                'description':'a bright and airy kitchen',
                'exits': { 'north':'study', 'east':'porch' },
                'contents': { 'plates', 'cup', 'orange' },
            },
        'study':
            {
                'description':'a study full of piles and piles of books',
                'exits': { 'south':'kitchen' },
                'contents': { 'thesaurus', 'dictionary', },
            },
        'porch':
            {
                'description':'a huge covered porch with lots of chairs',
                'exits': { 'west':'kitchen' },
                'contents': { 'statue' },
            },
    }

simpleTextAdventure()
import random

def irregular_verb_quiz():
    # Dictionary containing ONLY the verbs from your uploaded photos
    # 'Infinitive': 'Simple Past'
    verbs = {
        # Image 1 Verbs
        'be': 'was/were', 
        'do': 'did',
        'go': 'went',
        'come': 'came',
        'become': 'became',
        'run': 'ran',
        'sing': 'sang',
        'swim': 'swam',
        'begin': 'began',
        'drink': 'drank',
        'wear': 'wore',
        'steal': 'stole',
        'speak': 'spoke',
        'break': 'broke',
        'wake': 'woke',
        'choose': 'chose',
        'forget': 'forgot',
        'drive': 'drove',
        'write': 'wrote',
        'take': 'took',
        'fly': 'flew',
        'know': 'knew',
        'grow': 'grew',
        'draw': 'drew',
        'hit': 'hit',
        'let': 'let',
        'put': 'put',
        'cut': 'cut',
        'read': 'read',
        'get': 'got',
        'sit': 'sat',
        'build': 'built',
        'send': 'sent',
        'learn': 'learnt', # Accepting learnt as per typical irregular lists
        'keep': 'kept',
        'sleep': 'slept',
        'meet': 'met',
        'feel': 'felt',
        'dream': 'dreamt', # Accepting dreamt
        'leave': 'left',
        'lose': 'lost',
        'catch': 'caught',
        'teach': 'taught',
        'fight': 'fought',
        'buy': 'bought',
        'think': 'thought',
        'bring': 'brought',
        
        # Image 2 Verbs
        'sell': 'sold',
        'tell': 'told',
        'pay': 'paid',
        'say': 'said',
        'stand': 'stood',
        'understand': 'understood',
        'hear': 'heard',
        'have': 'had',
        'make': 'made',
        'find': 'found',
        'eat': 'ate',
        'fall': 'fell',
        'give': 'gave',
        'see': 'saw',
        'win': 'won'
    }

    # Create a list of items and shuffle them to ensure no repeats
    verb_list = list(verbs.items())
    random.shuffle(verb_list)
    
    total_verbs = len(verb_list)
    score = 0

    print("--- Custom Verb List Practice ---")
    print(f"Loaded {total_verbs} verbs from your photos.")
    print("Type 'quit' to stop anytime.\n")

    for index, (infinitive, simple_past) in enumerate(verb_list, 1):
        print(f"Verb {index}/{total_verbs}: {infinitive}")
        user_input = input("Past tense: ").strip().lower()

        if user_input == 'quit':
            print("Goodbye!")
            break

        # Special check for 'be' because it has two forms
        if infinitive == 'be':
             if user_input in ['was', 'were', 'was/were']:
                 print("Correct! ✅\n")
                 score += 1
             else:
                 print(f"Incorrect. The answer is: {simple_past} ❌\n")
        
        # Check for alternative spellings for dream/learn just in case
        elif infinitive == 'learn' and user_input in ['learnt', 'learned']:
             print("Correct! ✅\n")
             score += 1
        elif infinitive == 'dream' and user_input in ['dreamt', 'dreamed']:
             print("Correct! ✅\n")
             score += 1
             
        # Standard check
        elif user_input == simple_past:
            print("Correct! ✅\n")
            score += 1
        else:
            print(f"Incorrect. The answer is: {simple_past} ❌\n")

    if user_input != 'quit':
        print("--- All verbs completed! ---")
        print(f"Your final score: {score}/{total_verbs}")

if __name__ == "__main__":
    irregular_verb_quiz()
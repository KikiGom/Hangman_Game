import random

word_bank = [ "digger" , "shere", "atze", "rede", "goonen", "lowkey",
              "sybau", "gammelfleischparty", "lost", "smash", "babo", "epstein", "obama" ]


word = random.choice(word_bank)

attempts = 4 # Versuche zum Raten

guessed_letters = [] # Leere Liste in dem die Buchstaben hinzugefügt werden 

print("Errate unser Wort:")

print("_ " * len(word)) # Ausgabe der Wortlänge in _

while attempts > 0: 
    #{START DER GROSSEN BOX 
    letter = input("Gebe einen Buchstaben ein: ")
    guessed_letters.append(letter)
    
    if letter in word:
        #{

        print("Hey, der Buchstabe ist im Wort mitdabei :)")
        #}
    else:
        #{
        print("Sorry, versuch es nochmal")
        attempts = attempts - 1
        print("Du hast noch", attempts, "Versuche übrig")
        #}
    #}
        
    #wird geleert 
    anzeige = " " 
    
    for char in word:
        #{
        if char in guessed_letters:
            #{
            anzeige = anzeige + char + " "
            #}
        else:
            #{
            anzeige = anzeige + "_ "
            #}
         #}   
    # --- ENDE DER KLEINEN BOX ---

    print(anzeige) # Druckt das fertige Wort (eingerückt in der while-Schleife!)


    if "_" not in anzeige:
        print("Glückwunsch! Du hastt das Wort erraten :)")
        break

    if attempts == 0:
        print("Du hast keine Versuche mehr")
        print("Das gesuchte Wort:" , word)

     
     

            





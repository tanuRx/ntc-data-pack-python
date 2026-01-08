print("-"*30)
print("-"*6,"   Hello! I am your Movie Facts Bot       ","-"*5,sep="")
print("-"*30)
print("You can ask about movie ratings, directors, genres, years, language, and duration.\n")
while True:
    question=input("User:").lower()
    if "your name" in question:
        print("Hello,I am MOVIEbot 4.0")
    elif "recommend me any movie" in question:
        print("What genre do u like the most?")
        print("great i'll recommend you acc to that")
    elif "action movies" in question:
        print(" Action Movies in database: Inception, Interstellar")
    elif "romance movies" in question:
        print(" Romance Movies in database: Titanic")
    elif "thriller movies" in question:
        print(" Thriller Movies in database: Parasite")
    elif "drama movies" in question:
        print(" Drama Movies in database: Joker, Parasite, Titanic, Interstellar")
    elif "sci-fi movies" in question:
        print(" Sci-Fi Movies in database: Inception, Interstellar")    
    elif "inception rating" in question:
        print("Inception has an IMDb rating of 8.8")
    elif "inception director" in question:
         print(" Inception was directed by Christopher Nolan") 
    elif "titanic rating" in question:
        print(" Titanic has an IMDb rating of 7.9")    
    elif "titanic director" in question:
        print(" Titanic was directed by James Cameron")
    elif "fun fact inception" in question:
        print(" Inception features a rotating hallway fight scene in zero gravity! ")  
    elif "parasite director" in question:
        print(" Parasite was directed by Bong Joon-ho.")
    elif "fun fact parasite" in question:
        print(" Parasite is the first non-English film to win Best Picture Oscar! ") 
    elif "parasite rating" in question:
        print(" Parasite has an IMDb rating of 8.5")  
    elif "joker genre" in question:
        print(" Joker is a Drama/Crime movie. ") 
    elif "joker rating" in question:
        print(" Joker has an IMDb rating of 8.4")   
    elif "fun fact joker" in question:
        print(" Joaquin Phoenix gained 52 pounds for the role of Joker!") 
    elif "interstellar genre" in question:
        print(" Interstellar is Sci-Fi/Drama") 
    elif "fun fact interstellar" in question:
        print(" Fun Fact: Interstellar consulted physicist Kip Thorne for accurate black hole visuals!")    
    elif "interstellar duration" in question:
        print(" Interstellar duration is 169 minutes")      
    elif "interstellar year" in question:
        print(" Interstellar was released in 2014") 
    elif "movies by christopher nolan" in question:
        print(" Movies by Christopher Nolan: Inception, Interstellar")
    elif "movies by james cameron" in question:
        print(" Movies by James Cameron: Titanic")
    elif "movies by bong joon-ho" in question:
        print(" Movies by Bong Joon-ho: Parasite")
    elif "movies by todd phillips" in question:
        print(" Movies by Todd Phillips: Joker")    
    elif "toy story genre" in question:
        print(" Toy Story is Animation/Adventure/Comedy")
    elif "black panther genre" in question:
        print(" Black Panther is Action/Adventure/Sci-Fi")
    elif "frozen genre" in question:
        print(" Frozen is Animation/Family/Musical")
    elif "leonardo dicaprio" in question:
        print(" Leonardo DiCaprio stars in Inception and Titanic")
    elif "morgan freeman" in question:
        print(" Morgan Freeman stars in The Shawshank Redemption and Seven") 
    elif "oscar-winning movies" in question:
        print(" Oscar-winning movies: Titanic, Parasite, Gladiator, La La Land")
    elif "highest rated movie" in question:
        print(" Highest rated movie in database: The Godfather (9.2)")
    elif "godfather director" in question:
        print(" The Godfather was directed by Francis Ford Coppola")
    elif "la la land director" in question:
        print(" La La Land was directed by Damien Chazelle")   
    elif "parasite rating" in question:
        print(" Parasite has an IMDb rating of 8.5")
    elif "joker rating" in question:
        print(" Joker has an IMDb rating of 8.4")
    elif "avengers rating" in question:
        print(" Avengers: Endgame has an IMDb rating of 8.4")
    elif "godfather rating" in question:
        print(" The Godfather has an IMDb rating of 9.2")
    elif "pulp fiction rating" in question:
        print(" Pulp Fiction has an IMDb rating of 8.9")  
    if "harry potter rating" in question:
        print(" Harry Potter and the Sorcerer's Stone has an IMDb rating of 7.6")
    elif "harry potter director" in question:
        print(" Directed by Chris Columbus")
    elif "harry potter genre" in question:
        print(" Fantasy/Adventure")
    elif "harry potter year" in question:
        print(" Released in 2001")
    elif "harry potter duration" in question:
        print(" Duration: 152 minutes")
    elif "harry potter fun fact" in question:
        print(" Fun Fact: J.K. Rowling wrote the first book on a cafe napkin !") 
    elif "squid game rating" in question:
        print(" Squid Game has an IMDb rating of 8.0")
    elif "squid game director" in question:
        print(" Directed by Hwang Dong-hyuk")
    elif "squid game genre" in question:
        print(" Thriller/Drama")
    elif "squid game year" in question:
        print(" Released in 2021")
    elif "squid game duration" in question:
        print(" Total episodes: 9 (approx. [54 to 63] minutes each)")
    elif "squid game fun fact" in question:
        print(" Fun Fact: Squid Game became Netflix's most-watched series in 2021!")    
    elif "one piece rating" in question:
        print(" One Piece anime has an IMDb rating of 8.8")
    elif "one piece author" in question:
        print(" Created by Eiichiro Oda")
    elif "one piece genre" in question:
        print(" Adventure/Fantasy/Comedy")
    elif "one piece year" in question:
        print(" Anime started in 1999, manga in 1997")
    elif "one piece episodes" in question:
        print(" Episodes: Over 1050 and counting!")
    elif "one piece fun fact" in question:
        print(" Fun Fact: Eiichiro Oda drew One Piece’s main story for over 25 years!")  
    elif "highest rated" in question:
        print(" One Piece anime (8.8) has the highest rating among these three")
    elif "longest series" in question:
        print(" One Piece is the longest with over 1050 episodes")
    elif "most recent release" in question:
        print(" Squid Game is the most recent, released in 2021")
    elif "popular worldwide" in question:
        print(" Squid Game went viral globally and became a cultural phenomenon")
    elif "harry potter magic fact" in question:
        print(" Fun Fact: Hogwarts has over 100 spells used in the movies!")
    elif "squid game costumes" in question:
        print(" The masks and green tracksuits became iconic pop culture symbols!")
    elif "one piece pirate fact" in question:
        print(" Luffy’s crew is called the Straw Hat Pirates!")
    elif "avatar rating" in question:
        print(" Avatar has an IMDb rating of 7.8")
    elif "avatar director" in question:
        print(" Directed by James Cameron")
    elif "avatar genre" in question:
        print(" Sci-Fi/Adventure")
    elif "avatar year" in question:
        print(" Released in 2009")
    elif "avatar duration" in question:
        print(" Duration: 162 minutes")
    elif "avatar fun fact" in question:
        print(" Fun Fact: Avatar used revolutionary 3D and motion-capture technology!")
    elif "spiderman web fact" in question:
        print(" Spider-Man uses web-shooters invented by Peter Parker!")
    elif "avatar planet fact" in question:
        print(" Avatar takes place on the alien planet Pandora!")
    elif "spiderman rating" in question or "spider-man rating" in question:
        print("Spider-Man: No Way Home has an IMDb rating of 8.4")
    elif "spiderman director" in question:
        print("Spider-Man: No Way Home was directed by Jon Watts")
    elif "spiderman genre" in question:
        print(" Action/Adventure/Sci-Fi")   
    elif "spiderman year" in question:
        print(" Spider-Man: No Way Home was released in 2021")     
    elif "spiderman actor" in question:
        print(" Spider-Man actors include Tom Holland, Tobey Maguire, Andrew Garfield, and Miles Morales (voice)")
    elif "spiderman villains" in question:
        print(" Villains in No Way Home include Doctor Octopus, Green Goblin, Electro, Sandman, and Lizard")
    elif "spiderman fun fact" in question:
        print(" Fun Fact: Spider-Man: No Way Home brought together three Spider-Men from different universes!")
else:   
    print("sorry i am not capable to answer this.")     
            
       




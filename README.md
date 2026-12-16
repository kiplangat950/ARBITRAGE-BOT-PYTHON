











                                                  code structure
arbitrage_tracker/
├── arbitrage/       
│   ├── __init__.py                    
│   ├── arbitrageopportunity.py   
│   ├── base_account.py            #Parent class containing betting accounts  
│   ├── bet.py                     
│   └── bookmaker_account.py        #Adds bookmaker accounts limits 
├── data/
│   └── arbitrage_data.json                 
├── json_data.py                  
├── main.py                        
├── test_oop.py                           #Testing of oop principles                 
├── .gitignore                    
├── architecture.png               
└── README.md                      

                           python main.py       
                           


                           python test_oop.py




ARBITRAGE : Pyton web application Focus on logging in bookmakers plus placed wagers on detected arbitrage opportunities in varous bookies.


OOP Concepts:


One-to-Many Relationships - In bookmaker_account.py (around line 24), one bookmarker like 

Pinnacle holds multiple bet instances ie account.add_

Many-to-Many Relationships - betting opportunity niche uses many bookmakers accounts

ENCAPSULATION  - self._account _id , self._balance are protected attributes  that is in   

                           base account.py lines 1-9

               -  bookmaker_account.py lines 9 self._max_limit is private

               - bet.py  @stake.setter forces a betting stake to be > 0


   INHERITANCE - Right from line 1 in bookmaker_account.py it imports its modules
                 
                 lines 4-8 inherits data and attributes from base_account.py (account_id,name,balances)

                   

                   



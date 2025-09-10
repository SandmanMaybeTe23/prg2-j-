from random import randint

robot=[            {"name":"Murder_bot", "attack":40,"hp":100},
                   {"name":"sumsaR", "attack":"yea","hp":100000000},
                   {"name":"T-80", "attack":50,"hp":80}     ]



picker=randint(0,2)    
states=robot[picker]
print(states)

picker=randint(0,2)
states_bad=robot[picker]
print(states_bad)

game=True
while game==True:

    print("--------------------------------------------------------------------------------------------------------------")
    print(f"{states["name"]}")
    print("attack right [1] attack left [2]")
    attack_deration=input("")
    print("doge right [1] doge left [2] ")
    doge_deration=input("")
    print("--------------------------------------------------------------------------------------------------------------")
    
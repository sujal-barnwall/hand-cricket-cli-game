import random
toss=random.choice([0,1])

toss_user=int(input("Enter 0 for 'HEADS' and 1 for 'TAILS': "))

if(toss==toss_user):
    print("YOU WIN")
    print("choose BATTING or BOWLING")
    user_side=int(input("Enter 0 for bowling and 1 for BATTING: "))
    if(user_side==0):
        print("USER is BOWLING....")
        
        user=int(input("Enter a number between 1-6 : "))
        comp=random.choice([1,2,3,4,5,6,7,8,9,10,20])
        print(f"COMPUTER hits a {comp} ")
        if(user==comp):
            sum_comp=0
        else:
            sum_comp=comp
        while(user!=comp):
            user=int(input("Enter a number between 1-6 : "))
            comp=random.choice([1,2,3,4,5,6,7,8,9,10,20])
            print(f"COMPUTER hits a {comp} ")
            if(user!=comp):
                sum_comp=sum_comp+comp
            else:
                break
            
        
            
        print("Computer is OUT,with total score of: ",sum_comp)
        print("\n")
        print("IInd INNINGS...")
        print("\n")
        print("USER will now BAT to chase a score of: ",sum_comp)
        
        
        
        user=int(input("Enter a number between 1-6 : "))
        comp=random.choice([1,2,3,4,5,6,7,8,9,10,20])
        print(f"COMPUTER throws a {comp} ")
        sum_user=0
        while(user!=comp ):
            sum_user+=user
            if(sum_user>sum_comp):
                break
            else:
                user=int(input("Enter a number between 1-6 : "))
                comp=random.choice([1,2,3,4,5,6,7,8,9,10,20])
                print(f"COMPUTER throws a {comp} ")
            
        if(user==comp):
            print("USER is OUT with total score of: ",sum_user)
            if(sum_comp==sum_user):
                print("IT IS A TIE...")
            else:
                print("USER LOOSES")
        
        else:
            print(f"The USER has scored over the TARGET by {sum_user-sum_comp} RUNS")
            print("USER WINS")
            print("COMPUTER LOOSES")
        

    else:
        print("USER IS BATTING....")   
        
        user=int(input("Enter a number between 1-6 : "))
        comp=random.choice([1,2,3,4,5,6,7,8,9,10,20])
        print(f"COMPUTER throws a {comp} ")
        
        sum_user=0
       
        while(user!=comp):
            sum_user+=user

            user=int(input("Enter a number between 1-6 : "))
            comp=random.choice([1,2,3,4,5,6,7,8,9,10,20])
            print(f"COMPUTER throws a {comp} ")
            
        print("USER is OUT,with total score of: ",sum_user) 
        print("\n")
        print("IInd INNINGS...")
        print("\n")
        print("USER will now BOWL to take OUT the COMPUTER...")
        
        user=int(input("Enter a number between 1-6 : "))
        comp=random.choice([1,2,3,4,5,6,7,8,9,10,20])
        print(f"COMPUTER hits a {comp} ")
        sum_comp=0
        while(user!=comp ):
            sum_comp+=comp
            if(sum_comp>sum_user):
                break
            else:
                user=int(input("Enter a number between 1-6 : "))
                comp=random.choice([1,2,3,4,5,6,7,8,9,10,20])
                print(f"COMPUTER hits a {comp} ")
            
        if(user==comp):
            print("COMPUTER is OUT with total score of: ",sum_comp)
            if(sum_comp==sum_user):
                print("IT IS A TIE...")
            else:
                print("COMPUTER LOOSES")
        
        else:
            print(f"The COMPUTER has scored over the TARGET by {sum_comp-sum_user} RUNS")
            print("COMPUTER WINS")
            print("USER LOOSES")
        
        


else:
    print("YOU LOOSE")
    comp_side=random.choice([0,1])
    if(comp_side==0):
        print("COMPUTER IS BOWLING....")
        
        user=int(input("Enter a number between 1-6 : "))
        comp=random.choice([1,2,3,4,5,6,7,8,9,10,20])
        print(f"COMPUTER throws a {comp} ")
        if(user==comp):
            sum_user=0
        else:
            sum_user=user
        while(user!=comp):
            user=int(input("Enter a number between 1-6 : "))
            comp=random.choice([1,2,3,4,5,6,7,8,9,10,20])
            print(f"COMPUTER throws a {comp} ")
            if(user!=comp):
                sum_user=sum_user+user
            else:
                break
        print("USER is OUT,with total score of: ",sum_user)
        print("\n")
        print("IInd INNINGS...")
        print("\n")
        print("USER will now BOWL to take OUT the COMPUTER...")
        
        user=int(input("Enter a number between 1-6 : "))
        comp=random.choice([1,2,3,4,5,6,7,8,9,10,20])
        print(f"COMPUTER hits a {comp} ")
        sum_comp=0
        while(user!=comp ):
            sum_comp+=comp
            if(sum_comp>sum_user):
                break
            else:
                user=int(input("Enter a number between 1-6 : "))
                comp=random.choice([1,2,3,4,5,6,7,8,9,10,20])
                print(f"COMPUTER hits a {comp} ")
            
        if(user==comp):
            print("COMPUTER is OUT with total score of: ",sum_comp)
            if(sum_comp==sum_user):
                print("IT IS A TIE...")
            else:
                print("COMPUTER LOOSES")
        
        else:
            print(f"The COMPUTER has scored over the TARGET by {sum_comp-sum_user} RUNS")
            print("COMPUTER WINS")
            print("USER LOOSES")
    
    
    
    
    else:
        print("COMPUTER IS BATTING....")
        
        user=int(input("Enter a number between 1-6 : "))
        comp=random.choice([1,2,3,4,5,6,7,8,9,10,20])
        print(f"COMPUTER hits a {comp} ")
        if(user==comp):
            sum_comp=0
        else:
            sum_comp=comp

        while(user!=comp):
            user=int(input("Enter a number between 1-6 : "))
            comp=random.choice([1,2,3,4,5,6,7,8,9,10,20])
            print(f"COMPUTER hits a {comp} ")
            if(user!=comp):
                sum_comp=sum_comp+comp
            else:
                break
        print("Computer is OUT,with total score of: ",sum_comp)
        print("\n")
        print("IInd INNINGS...")
        print("\n")
        print("USER will now BAT to chase a score of: ",sum_comp)
        user=int(input("Enter a number between 1-6 : "))
        comp=random.choice([1,2,3,4,5,6,7,8,9,10,20])
        print(f"COMPUTER throws a {comp} ")
        sum_user=0
        while(user!=comp ):
            sum_user+=user
            if(sum_user>sum_comp):
                break
            else:
                user=int(input("Enter a number between 1-6 : "))
                comp=random.choice([1,2,3,4,5,6,7,8,9,10,20])
                print(f"COMPUTER throws a {comp} ")
            
        if(user==comp):
            print("USER is OUT with total score of: ",sum_user)
            if(sum_comp==sum_user):
                print("IT IS A TIE...")
            else:
                print("USER LOOSES")
        
        else:
            print(f"The USER has scored over the TARGET by {sum_user-sum_comp} RUNS")
            print("USER WINS")
            print("COMPUTER LOOSES")











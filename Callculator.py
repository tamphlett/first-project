print("Hi World" )
print("I'm Tyler and i'm learning pyhton" )
print("The first task is to create a score")

keep_going = "yes"
while keep_going == "yes":
      
        Number1= float(input( "What is your first number? "))
        Number2= float(input("What is your second number?"))

        operations1= input( "What do you want to do? Adding, subtracting, multiplying or dividing")
        if operations1 == "+":
            print ("Adding? Great! +")
            print (Number1+Number2)
        elif operations1 =="*":
            print ("multiplying? Great! *")
            print (Number1*Number2)
        elif operations1 =="-":
            print("Subtrating? Nice! -")
            print (Number1-Number2)
        elif operations1 =="/":
            print("dividing? Nice! /")
            if Number2 == 0:
               print("I wouldnt do that if I was you")
            else:
               print (Number1/Number2)
        else:
            print("Unknown")
        
            
              
            
        keep_going = input("Do another? yes or no: ")   

print("Goodbye Thank you for using the World 360!")

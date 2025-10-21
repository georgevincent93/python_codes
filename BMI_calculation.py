print("Calculate the BMI index: ")
weight=input("Enter the weight ")
height=input("enter the height ")
BMI= float(weight)/(float(height)**2)
print(f"the BMI is {BMI:0.2f}" )
if(BMI>24.9):

    print("You are overweight")

elif(BMI<18.5):
    
    print("You are underweight")
    
else:
    print("your weight is normal")

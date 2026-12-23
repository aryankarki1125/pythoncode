weight = input("enter your weight:")
unit = input("is the weight in (K)g or (L)bs:").upper()
if unit == 'K':
    f_unit = float(weight) * 2.20462
    print(f"The weight {weight}Kg in Pound is {f_unit}lbs.")

elif unit=='L':
    f_unit= float(weight)/2.20462
    print(f"The weight {weight}lbs in Kilogram is {f_unit}Kg.")

else :
    print("Enter the either K or L.")


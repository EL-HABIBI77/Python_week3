# Question 1
# define our function
def calculate_discount(price, discount_percent):
    # we confirm if the discount is 20% or above
    if discount_percent >= 20:
        #calculation of discount
        discount_amount = (discount_percent/100) * price
        #we subtract discount from the original price
        final_price = price - discount_amount
        return final_price
    else:
        #return price if discount is less than 20%
        return price
    
# question 2
# To get input from the user, we will introduce float, incase of decimals
original_price = float(input("Enter the original price:"))
discount_percentage = float(input("Enter the discount percentage:"))
    #call the function
final_price = calculate_discount(original_price, discount_percentage)
    #showing results
if discount_percentage >= 20:
        print(f"Final price after discount: {final_price}")
else:
        print(f"No discount app. Final price: {final_price}")




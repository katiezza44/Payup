#1 Challenge: Write some functions!

# It's the last day of term, and you've kindly decided to buy ice cream
# for six of your favourite classmates at break time.

# 1. Write a function announcing your ice cream run.
# Example output: "I'm going to the tuck shop! Who wants an ice cream?"

def announce_ice_cream():
    print("I'm going to the tuck shop! Who wants an ice cream?")

# 2. Write a function to calculate the total cost if you buy each classmate
#    an ice cream for $2. In an f-string, print how many ice creams and what
#    the total comes to.
# Example output: 6 ice creams comes to $12.

def calculate_ice_cream_cost(num_classmates):
    cost_per_unit = 2
    total_cost = num_classmates * cost_per_unit
    print(f"{num_classmates} ice creams comes to ${total_cost}.")

total_cost = calculate_ice_cream_cost(10)

# 3. Your classmates thank you over and over. To save time, write a function
#    that prints "No problem!" twice, then call it as many times as you need
#    to reply to all six classmates.

def thank_classmates():
    print("No problem! Thank you for today!")

# 4. Put all your function calls in a new function called ice_cream_run(),
#    and call it to start your ice cream run!


def ice_cream_run():
    announce_ice_cream()
    calculate_ice_cream_cost(6)
    thank_classmates()



#2  Challenge: Write some functions!

# It's your birthday, and you're sharing cupcakes with nine of your
# friends at your party.

# 1. Write a function announcing the cupcakes.
# Example output: "Cupcake time! Come and grab one!"

# 2. Write a function to calculate the total cost if each cupcake costs $3.
#    In an f-string, print how many cupcakes and what the total comes to.
# Example output: 9 cupcakes comes to $27.

# 3. Your friends all sing "Happy Birthday" to you. To save time, write a
#    function that prints "Thank you!" three times, then call it as many
#    times as you need to thank all nine friends.

# 4. Put all your function calls in a new function called birthday_party(),
#    and call it to start the party!
# Final Project - Regular Expressions
# CS 1112 - Spring 2025
# NAME: Adam Ismail
# COMPUTING IDs: tbs3cs@virginia.edu (Adam)
# Resources used (if applicable): None (except class notes)

"""
Key information:
Incident: Occurred in VA (Virginia licence plate)
Vehicle: Toyota Camry, White
Licence plate: 'D' in first part of plate, '6' and '7' in second part of plate
"""

# Code:

import re  # Importing the regular expressions module

'''  
This first block reads through the file "v1_data.txt" and searches for lines that contain 
a Virginia license plate matching a specific pattern. The pattern is designed to: 
- Identify license plates that have an uppercase 'D' somewhere before the dash in the first part of the plate 
- Ensure the second part of the plate contains both the digits 6 and 7 in any order 
- Only lines with plates matching these criteria will be written to a temporary file called "regEx_matched.txt" 

By processing the file in this way, we filter out irrelevant data and focus on the plates of interest, saving time 
for further processing.
'''
with open("v1_data.txt", "r") as state_license_data:
    with open("regEx_matched.txt", 'w') as temp_file:  # Using a different file for data collections
        the_line = state_license_data.readline()  # Read one line
        while the_line:  # Loop until no more lines to read
            # Use regex to find license plates that match the pattern described
            ''' 
            The regex pattern is designed as follows: 
            ^: Start of line. 
            [A-Z]*: Zero or more uppercase letters. 
            D: The letter 'D' must appear here. 
            [A-Z]*: More uppercase letters (optional). 
            -: A literal dash separating the two parts of the plate. 
            \d*: Zero or more digits (any digits before the 6). 
            6: The digit 6 must appear. 
            \d*: Zero or more digits (any digits between 6 and 7). 
            7: The digit 7 must appear. 
            \d*: Zero or more digits after. 
            '''
            regex_found_list = re.findall(r'(^[A-Z]*D[A-Z]*-\d*6\d*7\d*)|(^[A-Z]*D[A-Z]*-\d*7\d*6\d*)', the_line)
            if len(regex_found_list) > 0:  # If any matching plates are found
                temp_file.write(the_line)  # Save the matching line to the temporary file
            the_line = state_license_data.readline()  # Reads the next line

'''  
This block processes the data in "regEx_matched.txt" and builds a dictionary where: 
- Keys are Social Security Numbers (SSNs) 
- Values are lists containing: 
    - Address info (split into parts) 
    - License plate 
    - Car make and model 
    - VIN (Vehicle Identification Number) 
    - Car color 

The information is parsed and categorized, ensuring that relevant data is organized for easy reference. The car 
string is split into its make and model, and the address is broken down into its components.
'''
ssn_dictionary = {}  # Creating an empty dictionary to store car information by SSN
with open("regEx_matched.txt", 'r') as sort_into_dict:
    a_line = sort_into_dict.readline()
    while a_line:
        information = a_line.strip().split("\t")  # Splitting the line into parts based on tabs

        license_plate = information[0]
        state = information[1]
        car = information[2]
        color = information[3]
        vin = information[4]
        ssn = information[5]
        local_address = information[6]

        if " " in car:  # Separating the car make and model
            make, model = car.split(" ", 1)

            # Combines address and state into a list (splitting on commas)
        address_parts = (local_address + "," + " " + state).split(",")

        # Storing the data in the dictionary with SSN as the key
        ssn_dictionary[ssn] = [
            address_parts,
            license_plate,
            make,
            model,
            vin,
            color
        ]
        a_line = sort_into_dict.readline()  # Grabs next line
print(ssn_dictionary)  # Displays the full dictionary (for debugging or verification)

'''  
This function is designed to allow users to search through the dictionary for vehicles  
that match specified attributes such as car color, make, model, and state of registration. 
The function compares each entry in the dictionary against these user inputs and returns  
a list of entries (SSN, address, and license plate) that match all the provided criteria.  
The function helps streamline data retrieval based on specific user-defined parameters. 
'''
def match_attributes(car_color, car_make, car_model, state_insured):
    save_string = []  # Initialize list to store matching records
    for key, val in ssn_dictionary.items():
        # Check if all criteria match
        if ssn_dictionary[key][5] == car_color and ssn_dictionary[key][2] == car_make and ssn_dictionary[key][3] == car_model and ssn_dictionary[key][0][3] == state_insured:
            a_string = key, ssn_dictionary[key][0], ssn_dictionary[key][1]  # Format matched result
            save_string.append(a_string)  # Adding to the result list
    return save_string  # Returning all matched entries


matched_results = match_attributes("White", "Toyota", "Camry", " Virginia")  # Call the function with specific criteria
print("Matched Results:", matched_results)  # Prints the matched data

'''  
After finding the matched entries, this block writes each of the results into a file  
called "culprit.txt". Each line in this output file represents one matched entry,  
containing relevant details such as SSN, address, and license plate. This allows  
for easy sharing and further examination of the matched data. 
'''
with open("culprit.txt", "w") as perpetrators:
    for ele in matched_results:  # Loops through the elements of those matched results
        perpetrators.write(str(ele))
        perpetrators.write("\n")


# Additional tasks:

'''  
This code counts the number of white cars in the dataset. 
It searches through the file "v1_data.txt", looks for instances of "White", and writes those lines 
to a new file called "count_of_white_car.txt". Additionally, it calculates the percentage of  
white cars out of a total assumed count of 50,000 cars, providing a statistical insight into the  
distribution of car colors within the dataset. 
'''
white_cars = 0  # Initialize count of white cars
with open("v1_data.txt", "r") as total_cars:
    with open("count_of_white_car.txt", 'w') as white_car_file:  # Using a different file for data collection
        for line in total_cars:
            if re.findall(r'.*White', line):  # Checks if the car is white
                white_car_file.write(line)  # Writing a matching line to file
                white_cars += 1  # Increment count of white cars
    white_car_file.close()  # Close the file

# Print percentage of white cars assuming 50,000 total cars
print(str((white_cars / 50000) * 100) + "% of all the cars are painted White.")

'''  
This block collects all addresses of Toyota Camrys registered in Virginia into a list. 
It loops through the entire dataset, and if the car is a "Toyota Camry" and the state  
is "Virginia", it stores the local address in a list for further processing or analysis. 
'''
addresses = []  # Initialize empty list for addresses
with open("v1_data.txt", 'r') as sort_into_addresses:
    for line in sort_into_addresses:
        information = line.strip().split("\t")  # Splitting the line by tabs

        license_plate = information[0]
        state = information[1]
        car = information[2]
        color = information[3]
        vin = information[4]
        ssn = information[5]
        local_address = information[6]

        # If the car is a Toyota Camry registered in Virginia, collect the address
        if information[1] == "Virginia" and information[2] == "Toyota Camry":
            addresses.append(information[6])
print(addresses)  # Finally, printing a list of collected addresses
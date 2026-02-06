#import
from parser.json_parser import parse_json
from utils.generators import user_generator
from utils.closures import score_filter

from database.db_manager import (
    initialize_database,
    insert_user,
    get_total_records,
    get_status_counts,
    get_average_score,
    clear_users_table
)

from utils.status import get_status


# Database setup
initialize_database()
clear_users_table()


try: 
    # Parse JSON data
    users = parse_json("data/sample.json") #reads json file and converts it into python list of users
    print(f"Total users loaded: {len(users)}") 

    # only users with score 80 or above are allowed.
    filter_80 = score_filter(80)
    print("Filtering users with score >= 80")

    #  Process users using generator
    processed_count = 0

    for user in user_generator(users):#uses gen to process one user at a time instead of loading everything tog

        if filter_80(user):
            # Add status
            user["status"] = get_status(user["score"])

            # Insert into SQLite
            insert_user(user)
            processed_count += 1 #Increases count for each successful insert.

    print(f"Users inserted into database: {processed_count}")

    # Generate report FROM DATABASE
    total = get_total_records()
    status_counts = get_status_counts()
    average_score = get_average_score()

    print("\n REPORT")
    print("-----------")
    print(f"Total Valid Records: {total}")
    print(f"Average Score: {average_score}")

    for status, count in status_counts.items(): #Prints how many users are active, inactive, or unknown.
        print(f"{status}: {count}")

except Exception as e: #If anything goes wrong, prints the error without crashing the program.
    print("Error:", e)

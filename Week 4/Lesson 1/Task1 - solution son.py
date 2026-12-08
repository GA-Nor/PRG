import os
lesson_folder = os.path.dirname(os.path.abspath(__file__))
data_folder = os.path.join(lesson_folder, "Data")
users_file = os.path.join(data_folder, "users.csv")

try:
    lines = []
    with open(users_file, "r", encoding="utf-8") as file:
        for i in file:
            line = i.strip().split(",")
            lines.append(line)
            print(line)

    output_dir = os.path.join(lesson_folder, "Output")
    if not os.path.exists(output_dir):
        os.mkdir(output_dir)
    else:
        print("Output dir exists")

    output_file = os.path.join(output_dir, "login_report.txt")

    with open(output_file, "w", encoding="utf-8") as file:
        for line in lines:
            firstname = line[1]
            lastname = line[2]
            username = line[0]
            last_login = line[3]
            file.write(f"The user {firstname} {lastname} with the username {username} last logged in {last_login}\n")
        print("Report created")

except OSError as e:
    print(f"OS error occurred: {e}")

import smtplib
import datetime as dt
import os

# --- Read the letter template ---
with open('Mail Merge Project Start/Input/Letters/starting_letter.txt') as file_data:
    template = file_data.read()

# --- Read all names manually from text file ---
with open(r'F:\Mail+Merge+Project+Start\Mail Merge Project Start\Input\Names\invited_names.txt') as names_file:
    names = names_file.readlines()

# --- Create output folder if it doesn't exist ---
output_dir = 'Mail Merge Project Start/Output/ReadyToSend'
os.makedirs(output_dir, exist_ok=True)

# --- Email credentials ---
my_email = "babaralikhanaiexpert098@gmail.com"
password = "cvjwxqokdqfqpbve"

# --- Get current day ---
now = dt.datetime.now()
weekday = now.weekday()

# --- Send personalized emails ---
if True:  # Change to weekday == 1 for Tuesday
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)

        for name in names:
            name = name.strip()  # remove \n or spaces
            personalized = template.replace("[name]", name)

            # Save personalized letter to file
            file_path = os.path.join(output_dir, f"letter_for_{name}.txt")
            with open(file_path, "w") as output_file:
                output_file.write(personalized)

            # Send the email
            connection.sendmail(
                from_addr=my_email,
                to_addrs=my_email,  # you can change this to actual recipient
                msg=f"Subject: Personalized Letter for {name}\n\n{personalized}"
            )

print("✅ All letters created and emails sent successfully!")

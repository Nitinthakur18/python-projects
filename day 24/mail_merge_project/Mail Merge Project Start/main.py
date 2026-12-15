PLACEHOLDER="[name]"

with open("day 24/mail_merge_project/Mail Merge Project Start/Input/Names/invited_names.txt") as names_file:
    names=names_file.readlines()
    
with open("day 24/mail_merge_project/Mail Merge Project Start/Input/Letters/starting_letter.txt") as  letter_file:
    letter_content=letter_file.read()
    for name in names:
        stripped_name=name.strip()
        new_letter=letter_content.replace(PLACEHOLDER,stripped_name)
        with open(f"day 24/mail_merge_project/Mail Merge Project Start/Output/ReadyToSend/letter_for_{stripped_name}.txt","w") as completed_letter:
            completed_letter.write(new_letter)
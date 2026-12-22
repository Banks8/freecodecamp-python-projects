# In this lab I will practice the basics of Python by building a small app that creates a character for an RPG adventure.
full_dot = '●'
empty_dot = '○'


def create_character(name, strength, intelligence, charisma):
    if not isinstance(name, str):
        return 'The character name should be a string'
    elif name == '':
        return 'The character should have a name'
    elif len(name) > 10:
        return 'The character name is too long'
    elif ' ' in name:
        return 'The character name should not contain spaces'
    if not isinstance(strength, int):
        return 'All stats should be integers'
    if not isinstance(intelligence, int):
        return 'All stats should be integers'
    if not isinstance(charisma, int):
        return 'All stats should be integers'
    if strength < 1:
        return 'All stats should be no less than 1'
    if intelligence < 1:
        return 'All stats should be no less than 1'
    if charisma < 1:
        return 'All stats should be no less than 1'
    if strength > 4:
        return 'All stats should be no more than 4'
    if intelligence > 4:
        return 'All stats should be no more than 4'
    if charisma > 4:
        return 'All stats should be no more than 4'
    if strength + intelligence + charisma != 7:
        return 'The character should start with 7 points'
    else:
        return name + '\nSTR ' + full_dot * strength + empty_dot * (10-strength) + '\nINT ' + full_dot * intelligence + empty_dot * (10-intelligence) + '\nCHA ' + full_dot * charisma + empty_dot * (10-charisma)


RPG = create_character('ren', 4, 2, 1)
print(RPG)

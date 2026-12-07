class Shelter:
    def __init__(self, location, capacity, pets, newsletters, adopters):
        self.location = location
        self.capacity = capacity
        self.pets = []
        self.newsletters = newsletters
        self.adopters = adopters

    def add_pet(pet):
        self.pets.append(pet)


# Shelter "has many" pets
# Composition: shelter is "composed of" many pets


class Pet:
    def __init__(self, breed, birthday, sex, health, is_adopted=False):
        self.breed = breed
        self.birthday = birthday
        self.sex = sex
        self.health = health
        self.is_adopted = False


# We swapped from "adoption_status" which implies a string value to "is_adopted" which implies a boolean.


class Adopter:
    def __init__(self, name, email, age, income, accomodation, preference):
        self.name = name
        self.email = email
        self.age = age
        self.income = income
        self.accomodation = accomodation
        self.preference = preference


class Application:
    def __init__(self, application_status, adopter, pet, date, notes, answers):
        self.application_status = application_status
        self.adopter = adopter
        self.pet = pet
        self.date = date
        self.notes = notes
        self.answers = answers


class Newsletter:
    def __init__(self, date, content, mailing_list):
        self.date = date
        self.content = content
        self.mailing_list = mailing_list


# Create a shelter
marcy_shelter = Shelter("882 3rd Avenue", 100)

# Create 2 pets
felix = Pet("cat", "good")
dot = Pet("dog", "okay", is_adopted=True)

# Add pets to the shelter
marcy_shelter.add_pet(felix)
marcy_shelter.add_pet(dot)

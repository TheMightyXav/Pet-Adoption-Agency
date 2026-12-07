from dataclasses import dataclass


class Shelter:
    def __init__(self, location, capacity):
        self.location = location
        self._capacity = capacity
        self._pets = []
        self._adopters = []
        self._applications = []

    @property
    def add_pet(self, pet):
        self.pets.append(pet)

    @property
    def register_adopter(self, adopter):
        self.adopters.append(adopter)

    @property
    def submit_application(self, application):
        self.applications.append(application)

    @property
    def capacity(self):
        return self._capacity

    @capacity.setter
    def capacity(self, value):
        if value < 25:
            raise ValueError(f"Capacity must be at least 25, not {value}")
        self._capacity = value

    def add(self, pet):
        self._pets.append(pet)

    def remove(self, pet):
        self._pets.append(pet)


# Shelter "has many" pets
# Composition: shelter is "composed of" many pets


class Pet:
    def __init__(self, breed, health, shelter, sex, birthday):
        self.breed = breed
        self.health = health
        self.is_adopted = False
        shelter.add_pet(self)
        self.sex = sex
        self.birthday = birthday

    def adopt(self):
        pass

    def is_adoptable():
        pass


def requires_status(status):  # the factory: takes the required status
    def decorator(method):  # the decorator the factory builds and returns
        def wrapper(self):  # closes over both status and method
            if self.status != status:
                raise ValueError(
                    f"Application must be {status} in order to use {method.__name__}"
                )
            return method(self)

        return wrapper

    return decorator


# We swapped from "adoption_status" which implies a string value to "is_adopted" which implies a boolean.


@dataclass
class Adopter:
    name: str
    email: str
    age: int
    income: int
    accomodation: str
    preference: str


class Application:
    def __init__(self, application_status, adopter, pet, date, notes, answers, shelter):
        self.application_status = "received"
        self.adopter = adopter
        self.pet = pet
        self.date = date
        self.notes = notes
        self.answers = answers

    @requires_status("received")
    def in_review(self):
        self.application_status = "in_review"

    @requires_status("in_review")
    def approve(self):
        self.application_status = "approved"

    @requires_status("in_review")
    def reject(self):
        self.application_status = "rejected"


class Newsletter:
    def __init__(self, date, content, mailing_list):
        self.date = date
        self.content = content
        self.mailing_list = mailing_list


# Create a shelter
marcy_shelter = Shelter("882 3rd Avenue", 100)

# Create 2 pets
felix = Pet("cat", "good", marcy_shelter)
dot = Pet("dog", "okay", marcy_shelter)

# Add pets to the shelter
marcy_shelter.add_pet(felix)
marcy_shelter.add_pet(dot)

print

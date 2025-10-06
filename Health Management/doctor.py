class Doctor:
    doctors = []

    def __init__(self, name, specialty, available=True, available_time=None):
        self.name = name
        self.specialty = specialty
        self.available = available
        self.available_time = available_time

    def save(self):
        Doctor.doctors.append(self)

    @staticmethod
    def get_all_doctors():
        return Doctor.doctors

    @staticmethod
    def is_doctor_available(name):
        doctor = next((doc for doc in Doctor.doctors if doc.name == name), None)
        return doctor.available if doctor else False

    @staticmethod
    def get_doctor_available_time(name):
        doctor = next((doc for doc in Doctor.doctors if doc.name == name), None)
        return doctor.available_time if doctor else None

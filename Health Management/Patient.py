class Patient:
    patients = []
    appointments = []

    def __init__(self, card_number, name, age, contact):
        self.card_number = card_number
        self.name = name
        self.age = age
        self.contact = contact

    def save(self):
        Patient.patients.append(self)

    def book_appointment(self, doctor_name, reason, time):
        appointment = {
            "patientCardNumber": self.card_number,
            "patientName": self.name,
            "doctorName": doctor_name,
            "reason": reason,
            "time": time
        }
        Patient.appointments.append(appointment)
        return appointment

    @staticmethod
    def get_all_patients():
        return Patient.patients

    def get_all_appointments(self):
        return Patient.appointments

    @staticmethod
    def get_patient_by_id(card_number):
        return next((pat for pat in Patient.patients if pat.card_number == card_number), None)

import unittest
from Health_line_app import HealthLineApp
from doctor import Doctor
from Patient import Patient
from admin import Admin


class TestHealthLineApp(unittest.TestCase):

    def setUp(self):
        HealthLineApp.patients = []
        HealthLineApp.doctors = []
        HealthLineApp.appointments = []

        Doctor.doctors = []
        Patient.patients = []
        Patient.appointments = []
        Admin.staff_members = []

    def test_app_creation(self):
        new = HealthLineApp("HealthLine")
        self.assertEqual(new.name, "HealthLine")


    def test_that_i_can_create_doctor_and_save_it(self):
        new_doc = Doctor("Dr. lakiki", "Cardiology", available=True, available_time="10AM - 4PM")
        new_doc.save()
        self.assertEqual(len(Doctor.doctors), 1)
        self.assertEqual(Doctor.doctors[0].name, "Dr. sis")

    def test_doctor_availability(self):
        new_doc = Doctor("Dr. lakiki", "Dermatology", available=False)
        new_doc.save()
        self.assertFalse(Doctor.is_doctor_available("Dr. kiki"))
        self.assertTrue(Doctor.is_doctor_available("Unknown") == False)

    def test_doctor_available_time(self):
        new_doc = Doctor("Dr. Adams", "Neurology", available_time="2PM - 6PM")
        new_doc.save()
        self.assertEqual(Doctor.get_doctor_available_time("Dr. Adams"), "2PM - 6PM")

    def test_that_i_can_create_patient_and_save_it(self):
        new_pat = Patient(101, "Ali", 28, "09012345678")
        new_pat.save()
        self.assertEqual(len(Patient.patients), 1)
        self.assertEqual(Patient.patients[0].name, "Ali")

    def test_that_patient_can_book_appointment(self):
        new_pat = Patient(101, "Ali", 28, "09011111111")
        new_pat.save()
        appt = new_pat.book_appointment("Dr. fin", "Checkup", "11AM")
        self.assertEqual(appt["doctorName"], "Dr. fin")
        self.assertEqual(len(Patient.appointments), 1)

    def test_that_i_can_get_patient_by_id(self):
        new_pat = Patient(101, "Ali", 28, "09012345678")
        new_pat2 = Patient(102, "Bad", 30, "09087654321")
        new_pat.save()
        new_pat2.save()
        found = Patient.get_patient_by_id(101)
        self.assertIsNotNone(found)
        self.assertEqual(found.name, "Ali")


    def test_that_i_create_admin_and_save_it(self):
        new_admin = Admin(1, "lili", "HR", "Recruitment")
        new_admin.save()
        self.assertEqual(len(Admin.staff_members), 1)
        self.assertEqual(Admin.staff_members[0].name, "lili")

    def test_that_i_get_staff_by_division(self):
        a1 = Admin(1, "kiki", "HR", "Recruitment")
        a2 = Admin(2, "kiki", "IT", "Networking")
        a1.save()
        a2.save()
        hr_staff = Admin.get_staff_by_division("HR")
        self.assertEqual(len(hr_staff), 1)
        self.assertEqual(hr_staff[0].name, "kiki")

    def test_that_i_can_get_staff_by_specialization(self):
        a1 = Admin(1, "John", "HR", "Recruitment")
        a2 = Admin(2, "Jane", "IT", "Cybersecurity")
        a1.save()
        a2.save()
        hr_specialists = Admin.get_staff_by_specialization("Recruitment")
        self.assertEqual(len(hr_specialists), 1)
        self.assertEqual(hr_specialists[0].division, "HR")



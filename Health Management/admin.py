class Admin:
    staff_members = []

    def __init__(self, staff_id, name, division, specialization):
        self.staff_id = staff_id
        self.name = name
        self.division = division
        self.specialization = specialization

    def save(self):
        Admin.staff_members.append(self)

    @staticmethod
    def get_staff_by_id(staff_id):
        return next((value for value in Admin.staff_members if value.staff_id == staff_id), None)

    @staticmethod
    def get_all_staff():
        return Admin.staff_members

    @staticmethod
    def get_staff_by_division(division):
        return [value for value in Admin.staff_members if value.division == division]

    @staticmethod
    def get_staff_by_specialization(specialization):
        return [value for value in Admin.staff_members if value.specialization == specialization]

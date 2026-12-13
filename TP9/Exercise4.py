
class Patient:
    def __init__(self, patient_id, name):
        self.patient_id = patient_id
        self.name = name


class Doctor:
    def __init__(self, doctor_id, specialization):
        self.doctor_id = doctor_id
        self.specialization = specialization


class Appointment:
    def __init__(self, appointment_id, patient, doctor, date, time):
        self.appointment_id = appointment_id
        self.patient = patient
        self.doctor = doctor
        self.date = date
        self.time = time

    def display_information(self):
        print("\n========== APPOINTMENT INFORMATION ==========")
        print(f"Appointment ID: {self.appointment_id}")
        print(f"Patient ID: {self.patient.patient_id}")
        print(f"Patient Name: {self.patient.name}")
        print(f"Doctor ID: {self.doctor.doctor_id}")
        print(f"Specialization: {self.doctor.specialization}")
        print(f"Date: {self.date}")
        print(f"Time: {self.time}")
        print("=============================================")


class Hospital:
    def __init__(self, name):
        self.name = name
        self.appointments = []

    def book_appointment(self, appointment_id, patient, doctor, date, time):
        appointment = Appointment(
            appointment_id, patient, doctor, date, time
        )
        self.appointments.append(appointment)
        print("Appointment booked successfully!")

    def cancel_appointment(self, appointment_id):
        for appointment in self.appointments:
            if appointment.appointment_id == appointment_id:
                self.appointments.remove(appointment)
                print("Appointment cancelled successfully!")
                return

        print("Appointment not found!")

    def show_all_appointments(self):
        print(f"\n========== {self.name} ==========")

        if len(self.appointments) == 0:
            print("No appointments available.")
        else:
            for appointment in self.appointments:
                appointment.display_information()


patient1 = Patient("P001", "Chao")
patient2 = Patient("P002", "Dara")

doctor1 = Doctor("D001", "Cardiology")
doctor2 = Doctor("D002", "Dentistry")

hospital = Hospital("ITC Hospital")

hospital.book_appointment("A001", patient1, doctor1, "15-12-2026", "09:00 AM")
hospital.book_appointment("A002", patient2, doctor2, "16-12-2026", "10:00 AM")

hospital.show_all_appointments()

hospital.cancel_appointment("A001")

hospital.show_all_appointments()

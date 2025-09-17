from datetime import datetime
from typing import List


class user:
    def __init__(self, user_id: str , name: str , age: int , gender:str ,phoneNumber:int, role:str):

        self.user_id = user_id
        self.name = name
        self.age = age
        self.gender = gender
        self.phoneNumber = phoneNumber
        self.role = role
    def __str__(self):
        return f"user: {self.name} (ID: {self.user_id} ,Age:{self.age}, Gender:{self.gender}, phoneNumber:{self.phoneNumber}, Role:{self.role})"  


#Patient class
class Patient(user):
    def __init__(self,user_id: str, name: str, age : int , gender : str ,phoneNumber:int, role:str):
        super().__init__(user_id, name,age,gender,phoneNumber,role)
        self.medical_records = []

#add medical records for patient

    def add_medical_records(self,medical_record):
        self.medical_records.append(medical_record)    
        print(f"medicalRecord:{self.medical_records}")

#show medical record list

    def show_medical_record(self):
        if not self.medical_records:
            print("There is no medical records in list")
        else:
            print(f"medicalRecord:{self.medical_records}")
            
            for medicalRecord in self.medical_records:
                print(medicalRecord)



    def __str__(self):
        
        return f"Patient:{self.name} (ID:{self.user_id}, Age: {self.age}, Gender: {self.gender} , phoneNumber:{self.phoneNumber}, Role:{self.role})"



  #Doctor class
class Doctor(user):
    def __init__(self, user_id: str, name: str, specialty: str, age : int,gender : str, phoneNumber:int, role:str):
        super().__init__(user_id,name,age,gender,phoneNumber,role)
        self.specialty = specialty
        #self.appointments = []
        self.patients = []

#add patient list
    def add_patient(self,patient):
        self.patients.append(patient)
        print (f"patient : {self.patients} added successfuly.")    

#show patients list
    def list_patients(self):
        if not self.patients:
            print("There is no patients in list!")   
        else:
            print(f"patients list:{self.name}")     

            for patient in self.patients:
                print(patient)
#remove patients
    def remove_patient(self,patient_id):
        for patient in self.patients:
            if patient.patient_id == patient_id:
                self.patients.remove(patient)   
                print(f"patient with id {patient_id} removed successfuly.") 
            else:
                print(f"patient with id {patient_id} is not found!")        



    def __str__(self):
        return f"Doctor: {self.name} (ID: {self.user_id}, Specialty:{self.specialty} , Age: {self.age}, Gender: {self.gender} , phoneNumber:{self.phoneNumber}, Role:{self.role})"
    


 #Nurse class 
class Nurse(user):
    def __init__(self, user_id: str, name: str , age : int , gender : str ,phoneNumber:int, role:str):

      super().__init__(user_id,name,age,gender,phoneNumber,role)
      self.patients = []

    def get_patient(self,patient):
        self.patients==patient
        return(patient)

    def __str__(self):
        return f"Nurse: {self.name} (ID:{self.user_id} , Age: {self.age}, Gender: {self.gender} , phoneNumber:{self.phoneNumber}, Role:{self.role})"
    


 #Department class
class Department:
    
    def __init__(self, dept_id : str, name : str):

        self.dept_id = dept_id
        self.name = name
        self.doctors: List[Doctor] = []
        self.nurses: List[Nurse]= []
        self.rooms: List[Room] = []

    def add_doctor(self, doctor: Doctor):
        self.doctors.append(doctor)

    def add_nurse(self, nurse: Nurse):
        self.nurses.append(nurse)       
        
    def add_room(self, room: Room):
        self.rooms.append(room)


    def __str__(self):
        return f"Department: {self.name} (ID: {self.dept_id})"              
            


class Room:
    def __init__(self, room_id: str, room_type: str, is_occupied: bool = False):
        self.room_id = room_id
        self.room_type = room_type
       #room type = general,private
        self.is_occupied = is_occupied
        self.patient = None

    def assign_patient(self, patient: Patient):
        if not self.is_occupied: 
            self.patient = patient
            self.is_occupied = True
        else:
            raise ValueError("Room is already occupied!")   

    def __str__(self):
        status = "Occupied" if self.is_occupied  else "Available"
        return f"Room: {self.room_id} (type: {self.room_type}, Status:{status})"




class MedicalRecord:
    def __init__(self,record_id: str, patient: Patient, diagnosis: str, treatment: str, date: datetime):
        self.record_id = record_id
        self.patient = patient
        self.diagnosis = diagnosis
        self.treatment = treatment
        self.datetime = date

    def __str__(self):
        return f"MedicalRecord:{self.record_id}, (patient: {self.patient.name}, Diagnosis:{self.diagnosis}, Treatment:{self.treatment}, Date:{self.datetime})"             
        

        
  
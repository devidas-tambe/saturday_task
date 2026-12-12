class ParkingSlot:
    def __init__(self,sid):
        self.sid = sid
        self.vnum = ""
        self.vtype = ""
        self.is_occ = False

    def park_vehicle(self,number,vtype):
        if not self.is_occ:
            self.vnum = number
            self.vtype = vtype
            self.is_occ = True
            print("Vehicle prark succefully")
        else:
            print("slot is not avaliable")

    def remove_vehicle(self):
        if self.is_occ:
            self.vnum = ""
            self.vtype = ""
            self.is_occ = False
            print("vehicle is remove succesfully")
        else:
            print("no vehicle")

    def display(self):
        print(f"""
                slot ID : {self.sid}
                vehicle number : {self.vnum}
                vehicle type : {self.vtype}
                occupancy status : {self.is_occ}
            """)

# p1, p2, p3 , p4 , p5

slots = []

for i in range(1,6):
    slots.append(ParkingSlot(i))

slots[0].park_vehicle("MH12CK2001", "Car")
slots[2].park_vehicle("MH12DT2003", "Boke")

def display_all_slots():
    for i in slots:
        i.diaplay()

def available_slots():
    count=0
    for ele in slots:
        if not ele.
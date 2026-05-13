class alur:
    def __init__(self):
        self.state = "AVAILABLE"
    def validate_duration(self, duration):
        if 1 <= duration <= 4:
            return "DITERIMA"
        return "DITOLAK"

    def request_booking(self, registered, no_violation, available):
        if not registered:
            return "DITOLAK: TIDAK TERDAFTAR"
        if not no_violation:
            return "DITOLAK: ADA PELANGGARAN"
        if not available:
            return "DITOLAK: RUANG TIDAK TERSEDIA"
        return "BOOKING BERHASIL"

    def handle_event(self, event):
        transitions = {
            ("AVAILABLE", "book_room"): "BOOKED",
            ("BOOKED", "cancel_booking"): "AVAILABLE",
            ("BOOKED", "check_in"): "OCCUPIED",
            ("OCCUPIED", "check_out"): "AVAILABLE"
        }
        
        new_state = transitions.get((self.state, event))
        if new_state:
            old_state = self.state
            self.state = new_state
            return f"VALID: {old_state} --[{event}]--> {new_state}"
        else:
            return f"INVALID: Event {event} tidak diizinkan di state {self.state}"

def run_tests(name, nim):
    system = alur()
    print(f"Tester: {name} - {nim}")
    print("="*40)

    print("\n BVA (Duration 1-4) ")
    for d in [0, 1, 4, 5]:
        print(f"Durasi {d} jam => {system.validate_duration(d)}")

    print("\n Decision Table ")
    test_cases_dt = [
        (True, True, True),   
        (True, True, False),  
        (True, False, True),
        (False, True, True)   
    ]
    for reg, viol, avail in test_cases_dt:
        print(f"Input ({reg}, {viol}, {avail}) => {system.request_booking(reg, viol, avail)}")

    print("\n State Transition ")
    print(system.handle_event("book_room"))   
    print(system.handle_event("check_in"))    
    print(system.handle_event("book_room"))   
    print(system.handle_event("check_out"))   

if __name__ == "__main__":
    NAMA_USER = "Muhammad Alif Hisyam"
    NIM_USER = "245150207111100" 
    run_tests(NAMA_USER, NIM_USER)
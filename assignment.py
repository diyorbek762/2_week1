class CinemaHall:
    cinema_name = "Silver Screen"
    max_viewers = 5
    total_halls = 0
    def __init__(self, hall_number, movie_title):
        self.hall_number = hall_number
        self.movie_title = movie_title
        self.viewers = []
        CinemaHall.total_halls += 1

    def seat_viewer(self, name):
        if len(self.viewers) < CinemaHall.max_viewers:
            self.viewers.append(name)
            print(f'Seated {name} in Hall {self.hall_number}')
        else:
            print("Hall is full")
    def remove_viewer(self, name):
        if name in self.viewers:
            self.viewers.remove(name)
            print(f"Removed {name} from Hall {self.hall_number}")
        else:
            print("Viewer not found")
    def display_hall(self):
        print(f"Hall {self.hall_number} showing {self.movie_title} at {self.cinema_name}")
    def print_total_halls(self):
        print(f"Total halls: {self.total_halls}")
hall3 = CinemaHall(3, "Inception")
hall3.display_hall()
hall3.seat_viewer('Aziz')
hall3.seat_viewer('Bobur')
hall3.seat_viewer('Charos')
hall3.seat_viewer('Dilshod')
hall3.seat_viewer('Eldor')
hall3.seat_viewer('Feruza')
hall3.remove_viewer('Bobur')
hall3.remove_viewer('Gulnora')
hall3.print_total_halls()

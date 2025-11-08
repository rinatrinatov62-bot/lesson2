clients = [
    {"id": 1, "name": "Иван Петров", "email": "ivan@mail.com", "phone": "89101112233"},
    {"id": 2, "name": "Мария Смирнова", "email": "maria@mail.com", "phone": "89223334455"},
    # ...
]

countries = [
    {"id": 1, "name": "Франция"},
    {"id": 2, "name": "Япония"},
    {"id": 3, "name": "Италия"},
]
cities = [
    {"id": 1, "name": "Париж", "country_id": 1},
    {"id": 2, "name": "Токио", "country_id": 2},
    {"id": 3, "name": "Рим", "country_id": 3},
]
hotels = [
    {"id": 1, "name": "Hotel Parisienne", "city_id": 1, "stars": 4},
    {"id": 2, "name": "Tokyo Stay", "city_id": 2, "stars": 5},
]
flights = [
    {"id": 1, "from_city_id": 1, "to_city_id": 2, "price": 500, "duration": 720},
    {"id": 2, "from_city_id": 2, "to_city_id": 3, "price": 450, "duration": 600},
]
bookings = [
    {"id": 1, "client_id": 1, "hotel_id": 1, "flight_id": 1, "date_from": "2025-10-01", "date_to": "2025-10-10"},
    {"id": 2, "client_id": 2, "hotel_id": 2, "flight_id": 2, "date_from": "2025-11-05", "date_to": "2025-11-15"},
]
# 1


# 3
client_booking_count = {}

for booking in bookings:
    client_id = booking['client_id']
    client_booking_count['client_id'] = client_booking_count.get(client_id, 0) +1

for client in clients:
    count = client_booking_count.get(client['id'],0)
    print(f'{client['name']}: {count} бронирований')




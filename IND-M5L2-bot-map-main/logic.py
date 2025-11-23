import sqlite3
import matplotlib
matplotlib.use('Agg')  # backend untuk menyimpan file tanpa membuka jendela
import matplotlib.pyplot as plt
import cartopy.crs as ccrs

class DB_Map():
    def __init__(self, database):
        self.database = database

    def create_user_table(self):
        conn = sqlite3.connect(self.database)
        with conn:
            conn.execute('''CREATE TABLE IF NOT EXISTS users_cities (
                                user_id INTEGER,
                                city_id TEXT,
                                FOREIGN KEY(city_id) REFERENCES cities(id)
                            )''')
            conn.commit()

    def add_city(self, user_id, city_name):
        conn = sqlite3.connect(self.database)
        with conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id FROM cities WHERE city=?", (city_name,))
            city_data = cursor.fetchone()
            if city_data:
                city_id = city_data[0]
                conn.execute('INSERT INTO users_cities VALUES (?, ?)', (user_id, city_id))
                conn.commit()
                return 1
            else:
                return 0

    def select_cities(self, user_id):
        conn = sqlite3.connect(self.database)
        with conn:
            cursor = conn.cursor()
            cursor.execute('''SELECT cities.city 
                            FROM users_cities  
                            JOIN cities ON users_cities.city_id = cities.id
                            WHERE users_cities.user_id = ?''', (user_id,))
            return [row[0] for row in cursor.fetchall()]

    def get_coordinates(self, city_name):
        conn = sqlite3.connect(self.database)
        with conn:
            cursor = conn.cursor()
            cursor.execute("SELECT lat, lng FROM cities WHERE city=?", (city_name,))
            return cursor.fetchone()

    def create_graph(self, path, cities):
        """Membuat peta dengan marker kota"""
        if not cities:
            return False

        plt.figure(figsize=(12,6))
        ax = plt.axes(projection=ccrs.PlateCarree())
        ax.stock_img()  # background peta

        for city in cities:
            coords = self.get_coordinates(city)
            if coords:
                lat, lng = coords
                ax.plot(lng, lat, 'ro', markersize=8)
                ax.text(lng+0.5, lat+0.5, city, fontsize=9, color='white')

        plt.savefig(path)
        plt.close()
        return True

    def draw_distance(self, city1, city2, path="distance.png"):
        """Menggambar garis antar dua kota"""
        coords1 = self.get_coordinates(city1)
        coords2 = self.get_coordinates(city2)
        if not coords1 or not coords2:
            return False

        plt.figure(figsize=(12,6))
        ax = plt.axes(projection=ccrs.PlateCarree())
        ax.stock_img()

        lat1, lng1 = coords1
        lat2, lng2 = coords2

        # Marker kota
        ax.plot(lng1, lat1, 'bo', markersize=8)
        ax.plot(lng2, lat2, 'bo', markersize=8)
        ax.text(lng1+0.5, lat1+0.5, city1, fontsize=9, color='white')
        ax.text(lng2+0.5, lat2+0.5, city2, fontsize=9, color='white')

        # Garis antar kota
        ax.plot([lng1, lng2], [lat1, lat2], color='yellow', linewidth=2, linestyle='--')

        plt.savefig(path)
        plt.close()
        return True


if __name__ == "__main__":
    m = DB_Map("database.db")
    m.create_user_table()
    print("Tabel user_cities siap digunakan!")

    # Contoh uji coba peta
    # m.create_graph("test_map.png", ["London","Paris","New York"])
    # m.draw_distance("London","Paris","distance_map.png")

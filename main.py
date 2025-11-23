import matplotlib.pyplot as plt  # Mengimpor modul untuk membuat dan menampilkan plot dari library Matplotlib
import cartopy.crs as ccrs  # Mengimpor modul untuk bekerja dengan proyeksi geografis dari library Cartopy
import cartopy.feature as cfeature  # Mengimpor modul untuk bekerja dengan fitur geografis dari library Cartopy
    
    # Mendefinisikan fungsi untuk membuat peta kontur untuk wilayah tertentu
def create_contour_map(region):
        # Membuat objek Figure dan Axes baru dengan ukuran dan proyeksi yang ditentukan
    fig, ax = plt.subplots(figsize=(5, 5), subplot_kw={'projection': ccrs.PlateCarree()})
        
        # Mengatur batas (extent) plot menggunakan koordinat yang ditentukan
    ax.set_extent(region['extent'], ccrs.PlateCarree())
        
        # Menambahkan fitur geografis (garis pantai) ke plot
    ax.add_feature(cfeature.COASTLINE)
        
        # Menambahkan fitur geografis (batas negara) ke plot dengan gaya garis tertentu
    ax.add_feature(cfeature.BORDERS, linestyle=':')
    
        # Menambahkan gambar peta dunia standar ke plot
    ax.stock_img()
        
        # Menyimpan plot ke file dengan nama yang berasal dari nama wilayah
    plt.savefig(f"{region['name'].replace(' ', '_')}.png")
        
        # Menutup gambar saat ini untuk membebaskan memori
    plt.close()
    
    # Daftar wilayah untuk menghasilkan peta
    regions = [
        {'name': 'Africa', 'extent': [-20, 60, -40, 40]},  # Afrika
        {'name': 'Canada', 'extent': [-140, -50, 40, 85]},  # Kanada
        {'name': 'Japan', 'extent': [129, 146, 30, 46]},  # Jepang
        {'name': 'China', 'extent': [73, 135, 18, 54]},  # Cina
        {'name': 'India', 'extent': [68, 90, 6, 37]}  # India
    ]
    
    # Membuat peta untuk setiap wilayah dalam daftar
    for region in regions:
        create_contour_map(region)
import math

def volume(sisi_alas, tinggi):
    return (1/3) * (sisi_alas ** 2) * tinggi

def luas_permukaan(sisi_alas, tinggi):
    # Mencari tinggi segitiga pada sisi tegak limas (menggunakan pythagoras)
    tinggi_segitiga = math.sqrt(((sisi_alas / 2) ** 2) + (tinggi ** 2))
    # Luas = Luas alas (persegi) + 4 x Luas segitiga tegak
    return (sisi_alas ** 2) + (2 * sisi_alas * tinggi_segitiga)
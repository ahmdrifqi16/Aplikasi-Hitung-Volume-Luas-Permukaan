import math

def volume(jari_jari, tinggi):
    return (1/3) * math.pi * (jari_jari ** 2) * tinggi

def luas_permukaan(jari_jari, tinggi):
    # s = garis pelukis kerucut
    s = math.sqrt((jari_jari ** 2) + (tinggi ** 2))
    return math.pi * jari_jari * (jari_jari + s)
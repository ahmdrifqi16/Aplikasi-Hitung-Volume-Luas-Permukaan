import math

def volume(jari_jari, tinggi):
    return math.pi * (jari_jari ** 2) * tinggi

def luas_permukaan(jari_jari, tinggi):
    return 2 * math.pi * jari_jari * (jari_jari + tinggi)
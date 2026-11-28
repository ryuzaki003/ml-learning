import os

print('Этот код говорит тебе в какой ты стране по ip')

def check_county():
    os.system("curl https://ipinfo.io/country")

check_county()
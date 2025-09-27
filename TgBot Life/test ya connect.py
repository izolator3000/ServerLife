from yadisk import Client
from config import YA_DRIVE_TOKEN, ClientID, ClientSecret

print(Client(ClientID, ClientSecret, YA_DRIVE_TOKEN).check_token())
from yadisk import Client

class YaDiskManager:
    def __init__(self, ClientID, ClientSecret, YA_DRIVE_TOKEN):
        self.client = Client(ClientID, ClientSecret, YA_DRIVE_TOKEN)
        
    def download(self, remote_path, local_path):
        return self.client.download(remote_path, local_path)

    def upload(self, local_path, remote_path):
        return self.client.upload(local_path, remote_path)

    def remove(self, path, permanently=False):
        return self.client.remove(path, permanently=permanently)

    def check_connection(self):
        return self.client.check_token()
import os
import requests
from bs4 import BeautifulSoup

base_url = "https://websvn.kde.org"

def download_file(folder):
    url = base_url + folder
    return get_file_list(url)

def get_file_list(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')
    tag = soup.find_all('tr')
    for i in tag:
        tagsoup = BeautifulSoup(str(i), 'html.parser')
        if 'Files shown:' in tagsoup.text:
            if int(tagsoup.text.split(':')[1].strip('/')) < 0:
                return []
        
        elif tagsoup.find('tr', class_='vc_row_even') or tagsoup.find('tr', class_='vc_row_odd'):
            filelinks = tagsoup.find_all('a', title="View file revision log")
            for link in filelinks:
                filename = link.get('href').split('/')[-1].split('?')[0]
                file_path = link.get('href').split('?')[0].split(filename)[0]
                print(f"{filename} File")
                file = requests.get(base_url + link.get('href').split('?')[0] + '?view=co')
                with open(os.getcwd() + file_path + filename, 'wb') as f:
                    f.write(file.content)

            folderlinks = tagsoup.find_all('a', title="View directory contents")
            for link in folderlinks:
                print(f"{link.get('href')} Folder")
                os.makedirs(os.getcwd() + link.get('href'), exist_ok=True)
                get_file_list(base_url + link.get('href'))

if __name__ == "__main__":
    # /branches/stable/l10n-kf6/
    # /trunk/l10n-kf6/
    folder = input("Enter the folder name to download: ")
    folder = folder + "id/"
    content = download_file(folder)
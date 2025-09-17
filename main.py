import requests
from bs4 import BeautifulSoup
import re
class NobatCrawler:
    def __init__(self):
        pass
    
    def get_name()->str:
        return ""
    def get_field()->list:
        return []
    def get_medical_number() -> int:
        return 0
    def get_address() -> list:
        return []
    def get_comments() -> list:
        return []
    def get_extra_info() -> list:
        return []
    def get_list_profile_link() -> list:
        list_of_doctors_link = []
        for i in range(1, 10):
            response = requests.get(f"https://nobat.ir/find/city-1/c-1/page-{i}")
            content = response.content
            soup = BeautifulSoup(content, 'html.parser')
            
            for link in soup.find_all('a'):
                if link.get('class') and "doctor-ui" in link.get('class'):
                    list_of_doctors_link.append(link.get('href'))
        return list_of_doctors_link
    def get_comment_link() -> str:
        return ""
    def create_path_for_doctors() -> None:
        return None
    def get_page_count() -> int:
        return 9
    def make_request(url:str)-> str:
        return ""

    def dump_nobat(self):
        pass

if __name__ == "__main__":
    nc = NobatCrawler()
    print(nc.dump_nobat())

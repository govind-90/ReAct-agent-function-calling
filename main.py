import os
from dotenv import  load_dotenv
load_dotenv()


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print(os.environ["GOOGLE_API_KEY"])
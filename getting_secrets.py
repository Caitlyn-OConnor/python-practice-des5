from dotenv import load_dotenv
import os 

load_dotenv()


print(os.getenv('super_secret_things'))

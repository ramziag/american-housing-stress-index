import requests as rq
import pandas as pd
from dotenv import load_dotenv
from os import getenv
from pathlib import Path
from pprint import pp
load_dotenv()

# variables
p = Path('.')
url = 'http://api.census.gov/data/2024/acs/acs5'
var_url = 'https://api.census.gov/data/2024/acs/acs5/variables'
my_key = getenv('api_key')
my_vars = 'NAME,B01003_001E'
my_zips = '78002, 78003, 78004, 78005, 78006, 78008, 78009, 78010, 78011, 78012, 78013, 78015, 78016, 78023, 78026, 78027, 78028, 78039, 78050, 78052, 78054, 78055, 78056, 78057, 78059, 78063, 78064, 78065, 78066, 78069, 78070, 78073, 78074, 78101, 78108, 78109, 78112, 78113, 78114, 78115, 78118, 78121, 78123, 78124, 78130, 78131, 78132, 78133, 78135, 78140, 78143, 78147, 78148, 78150, 78152, 78154, 78155, 78156, 78160, 78161, 78163, 78201, 78202, 78203, 78204, 78205, 78206, 78207, 78208, 78209, 78210, 78211, 78212, 78213, 78214, 78215, 78216, 78217, 78218, 78219, 78220, 78221, 78222, 78223, 78224, 78225, 78226, 78227, 78228, 78229, 78230, 78231, 78232, 78233, 78234, 78235, 78236, 78237, 78238, 78239, 78240, 78241, 78242, 78243, 78244, 78245, 78246, 78247, 78248, 78249, 78250, 78251, 78252, 78253, 78254, 78255, 78256, 78257, 78258, 78259, 78260, 78261, 78263, 78264, 78265, 78266, 78268, 78269, 78270, 78278, 78279, 78280, 78283, 78284, 78285, 78288, 78291, 78292, 78293, 78294, 78295, 78296, 78297, 78298, 78299, 78606, 78623, 78624, 78638, 78648, 78655, 78666, 78670, 78676, 78850, 78861, 78883, 78884, 78885, 78886'
payload = {
    'get': my_vars,
    'for': f'zip code tabulation area:{my_zips}',
    'key': my_key
    }

r = rq.get(url, params = payload)
print(r.text)
data = r.json()
df = pd.DataFrame(data)
output_path = p/('output')
df.to_csv(p/'output'/'sa_metro_pop.csv')

# payload = {'get': 'NAME,group(B25091)', 'for': 'zip code tabulation area: 78232', 'key': my_key}
# r = rq.get(url, params = payload)
# data = r.json()
# columns = data[0]
# rows = data[1:]
# df = pd.DataFrame(rows, columns=columns).transpose()
#
# for x in my_groups:
#     r = rq.get(f'{var_url}/{x}.json', params = payload)
#     var_data = r.json()
#     print(str(data['variables'].keys()))
#     df.rename(index={x: var_data['concept']}, inplace=True)
#




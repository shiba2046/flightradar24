from FlightRadar24 import FlightRadar24API
import pandas as pd
fr_api = FlightRadar24API()

zones = fr_api.get_zones()
df = pd.DataFrame(zones)
# airlines_df.head()
df.to_csv('zones.csv', index=False)

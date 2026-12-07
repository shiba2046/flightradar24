from FlightRadar24 import FlightRadar24API
import pandas as pd
fr_api = FlightRadar24API()

airlines = fr_api.get_airlines()
df = pd.DataFrame(airlines)
# airlines_df.head()
df.to_csv('airlines.csv', index=False)

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BreadBasket = pd.read_csv("BreadBasket_DMS.csv")

filtered = BreadBasket[
    BreadBasket['Item'].isin(['Tea', 'Hot chocolate', 'Coffee'])
]



BreadBasket['DateTime'] = pd.to_datetime(
    BreadBasket['Date'] + ' ' + BreadBasket['Time']
)

BreadBasket['Hour'] = BreadBasket['DateTime'].dt.hour

filtered = BreadBasket[
    BreadBasket['Item'].isin(['Tea', 'Hot chocolate', 'Coffee'])
]

sns.countplot(
    data=filtered,
    x='Hour',
    hue='Item'
)

plt.title('Drink Purchases by Hour')
plt.show()



plt.show()
import pandas as pd
df = pd.DataFrame( {
    "Name": ['mohammmad', 'ali', 'abubakkar'],
    "Age":[20,20,19],
    "City":['delhi', 'mumbai','hyderabad'],
    "Marks":[95,90,85]
})
print(df[df['Marks']>90])

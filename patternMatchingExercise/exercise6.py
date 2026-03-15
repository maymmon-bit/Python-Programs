import re

tweet = "Excited to share my latest project! #Python #FSUni #Coding"

pattern = re.compile(r'#\w+')
hashtags = pattern.findall(tweet)
print("Extracted Hashtags: ",hashtags)
# Car Dealership Game

# The user is allocated a starting capacity of cars
# A random starting budget is assigned to the user
# The user must buy cars
# The user sets the price of the car once bought
# Over time, some car types become more popular and less popular
# The goal is to make as much money as possible

#==========================================================================================================================================================================================================

import random


cars = [
{"make":"Abarth","model":"124 Spider","class":"Sports","body_type":"convertible","original_price":30000,"rarity":8,"depreciation":0.91,"min_year":2016,"max_year":2020},
{"make":"Abarth","model":"595","class":"Small","body_type":"small hatchback","original_price":15000,"rarity":18,"depreciation":0.88,"min_year":2008,"max_year":2024},
{"make":"Alfa Romeo","model":"Giulia","class":"Luxury","body_type":"saloon","original_price":30000,"rarity":12,"depreciation":0.85,"min_year":2016,"max_year":2026},
{"make":"Alfa Romeo","model":"Giulietta","class":"Medium","body_type":"hatchback","original_price":20000,"rarity":15,"depreciation":0.87,"min_year":2010,"max_year":2020},
{"make":"Alfa Romeo","model":"MiTo","class":"Small","body_type":"small hatchback","original_price":12000,"rarity":12,"depreciation":0.87,"min_year":2008,"max_year":2018},
{"make":"Alfa Romeo","model":"Stelvio","class":"Luxury","body_type":"suv","original_price":35000,"rarity":12,"depreciation":0.85,"min_year":2017,"max_year":2026},
{"make":"Alpine","model":"A110","class":"Sports","body_type":"sports car","original_price":49000,"rarity":3,"depreciation":0.93,"min_year":2018,"max_year":2026},
{"make":"Aston Martin","model":"DB11","class":"Luxury","body_type":"2-door coupe","original_price":155000,"rarity":2,"depreciation":0.86,"min_year":2016,"max_year":2023},
{"make":"Aston Martin","model":"Vantage","class":"Sports","body_type":"2-door coupe","original_price":85000,"rarity":3,"depreciation":0.89,"min_year":2006,"max_year":2026},
{"make":"Audi","model":"A1","class":"Small","body_type":"small hatchback","original_price":16000,"rarity":35,"depreciation":0.89,"min_year":2010,"max_year":2026},
{"make":"Audi","model":"A3","class":"Medium","body_type":"hatchback","original_price":20000,"rarity":75,"depreciation":0.89,"min_year":2006,"max_year":2026},
{"make":"Audi","model":"A5","class":"Luxury","body_type":"2-door coupe","original_price":30000,"rarity":30,"depreciation":0.87,"min_year":2007,"max_year":2026},
{"make":"Audi","model":"A7","class":"Luxury","body_type":"4-door coupe","original_price":45000,"rarity":12,"depreciation":0.85,"min_year":2010,"max_year":2026},
{"make":"Audi","model":"A8","class":"Luxury","body_type":"saloon","original_price":60000,"rarity":6,"depreciation":0.82,"min_year":2006,"max_year":2026},
{"make":"Audi","model":"Q2","class":"Medium","body_type":"crossover suv","original_price":22000,"rarity":35,"depreciation":0.89,"min_year":2016,"max_year":2026},
{"make":"Audi","model":"Q5","class":"Luxury","body_type":"suv","original_price":35000,"rarity":45,"depreciation":0.88,"min_year":2008,"max_year":2026},
{"make":"Audi","model":"Q7","class":"Luxury","body_type":"large suv","original_price":50000,"rarity":20,"depreciation":0.84,"min_year":2006,"max_year":2026},
{"make":"Audi","model":"R8","class":"Supercar","body_type":"supercar","original_price":95000,"rarity":2,"depreciation":0.94,"min_year":2007,"max_year":2024},
{"make":"Audi","model":"TT","class":"Sports","body_type":"2-door coupe","original_price":25000,"rarity":18,"depreciation":0.90,"min_year":2006,"max_year":2023},
{"make":"Bentley","model":"Continental","class":"Luxury","body_type":"2-door coupe","original_price":120000,"rarity":3,"depreciation":0.86,"min_year":2006,"max_year":2026},
{"make":"Bentley","model":"Bentayga","class":"Luxury","body_type":"large suv","original_price":135000,"rarity":3,"depreciation":0.85,"min_year":2016,"max_year":2026},
{"make":"BMW","model":"1 Series","class":"Medium","body_type":"hatchback","original_price":20000,"rarity":65,"depreciation":0.89,"min_year":2006,"max_year":2026},
{"make":"BMW","model":"2 Series","class":"Medium","body_type":"2-door coupe","original_price":25000,"rarity":35,"depreciation":0.89,"min_year":2014,"max_year":2026},
{"make":"BMW","model":"3 Series","class":"Luxury","body_type":"saloon","original_price":25000,"rarity":90,"depreciation":0.89,"min_year":2006,"max_year":2026},
{"make":"BMW","model":"4 Series","class":"Luxury","body_type":"2-door coupe","original_price":32000,"rarity":30,"depreciation":0.88,"min_year":2013,"max_year":2026},
{"make":"BMW","model":"5 Series","class":"Luxury","body_type":"saloon","original_price":30000,"rarity":75,"depreciation":0.87,"min_year":2006,"max_year":2026},
{"make":"BMW","model":"7 Series","class":"Luxury","body_type":"saloon","original_price":60000,"rarity":15,"depreciation":0.82,"min_year":2006,"max_year":2026},
{"make":"BMW","model":"8 Series","class":"Luxury","body_type":"2-door coupe","original_price":75000,"rarity":6,"depreciation":0.86,"min_year":2018,"max_year":2026},
{"make":"BMW","model":"X1","class":"Medium","body_type":"crossover suv","original_price":25000,"rarity":55,"depreciation":0.89,"min_year":2009,"max_year":2026},
{"make":"BMW","model":"X3","class":"Luxury","body_type":"suv","original_price":30000,"rarity":55,"depreciation":0.88,"min_year":2006,"max_year":2026},
{"make":"BMW","model":"X5","class":"Luxury","body_type":"large suv","original_price":45000,"rarity":35,"depreciation":0.86,"min_year":2006,"max_year":2026},
{"make":"BMW","model":"iX","class":"Luxury","body_type":"large suv","original_price":70000,"rarity":5,"depreciation":0.82,"min_year":2021,"max_year":2026},
{"make":"BMW","model":"M3","class":"Sports","body_type":"saloon","original_price":45000,"rarity":8,"depreciation":0.93,"min_year":2006,"max_year":2026},
{"make":"BMW","model":"Z4","class":"Sports","body_type":"convertible","original_price":30000,"rarity":10,"depreciation":0.90,"min_year":2006,"max_year":2026},
{"make":"Chevrolet","model":"Corvette","class":"Sports","body_type":"sports car","original_price":60000,"rarity":2,"depreciation":0.93,"min_year":2006,"max_year":2026},
{"make":"Citroen","model":"C1","class":"Small","body_type":"city car","original_price":8000,"rarity":35,"depreciation":0.87,"min_year":2006,"max_year":2022},
{"make":"Citroen","model":"C3","class":"Small","body_type":"small hatchback","original_price":11000,"rarity":65,"depreciation":0.88,"min_year":2006,"max_year":2026},
{"make":"Citroen","model":"C4","class":"Medium","body_type":"hatchback","original_price":18000,"rarity":40,"depreciation":0.87,"min_year":2006,"max_year":2026},
{"make":"Citroen","model":"Grand C4 Picasso","class":"Large","body_type":"van","original_price":22000,"rarity":15,"depreciation":0.84,"min_year":2006,"max_year":2018},
{"make":"Cupra","model":"Formentor","class":"Sports","body_type":"crossover suv","original_price":28000,"rarity":25,"depreciation":0.90,"min_year":2020,"max_year":2026},
{"make":"Dacia","model":"Sandero","class":"Small","body_type":"small hatchback","original_price":7000,"rarity":65,"depreciation":0.89,"min_year":2008,"max_year":2026},
{"make":"Dacia","model":"Jogger","class":"Large","body_type":"estate","original_price":15000,"rarity":20,"depreciation":0.90,"min_year":2022,"max_year":2026},
{"make":"Dacia","model":"Duster","class":"Medium","body_type":"suv","original_price":11000,"rarity":60,"depreciation":0.90,"min_year":2010,"max_year":2026},
{"make":"DS","model":"3","class":"Small","body_type":"small hatchback","original_price":14000,"rarity":12,"depreciation":0.85,"min_year":2009,"max_year":2026},
{"make":"Ferrari","model":"296","class":"Supercar","body_type":"supercar","original_price":240000,"rarity":1,"depreciation":0.95,"min_year":2022,"max_year":2026},
{"make":"Ferrari","model":"488","class":"Supercar","body_type":"supercar","original_price":180000,"rarity":1,"depreciation":0.95,"min_year":2015,"max_year":2020},
{"make":"Ferrari","model":"812","class":"Supercar","body_type":"supercar","original_price":250000,"rarity":1,"depreciation":0.95,"min_year":2017,"max_year":2024},
{"make":"Ferrari","model":"Purosangue","class":"Supercar","body_type":"large suv","original_price":315000,"rarity":1,"depreciation":0.96,"min_year":2023,"max_year":2026},
{"make":"Ferrari","model":"Roma","class":"Sports","body_type":"2-door coupe","original_price":170000,"rarity":1,"depreciation":0.93,"min_year":2020,"max_year":2026},
{"make":"Fiat","model":"500","class":"Small","body_type":"city car","original_price":9000,"rarity":85,"depreciation":0.90,"min_year":2007,"max_year":2026},
{"make":"Fiat","model":"Punto","class":"Small","body_type":"small hatchback","original_price":9000,"rarity":20,"depreciation":0.85,"min_year":2006,"max_year":2018},
{"make":"Fiat","model":"Tipo","class":"Medium","body_type":"hatchback","original_price":13000,"rarity":15,"depreciation":0.88,"min_year":2015,"max_year":2026},
{"make":"Fiat","model":"Panda","class":"Small","body_type":"city car","original_price":8000,"rarity":50,"depreciation":0.89,"min_year":2006,"max_year":2026},
{"make":"Ford","model":"EcoSport","class":"Medium","body_type":"crossover suv","original_price":15000,"rarity":30,"depreciation":0.86,"min_year":2014,"max_year":2023},
{"make":"Ford","model":"Fiesta","class":"Small","body_type":"small hatchback","original_price":10000,"rarity":100,"depreciation":0.90,"min_year":2006,"max_year":2023},
{"make":"Ford","model":"Focus","class":"Medium","body_type":"hatchback","original_price":16000,"rarity":100,"depreciation":0.89,"min_year":2006,"max_year":2026},
{"make":"Ford","model":"Ka","class":"Small","body_type":"city car","original_price":7000,"rarity":35,"depreciation":0.86,"min_year":2006,"max_year":2021},
{"make":"Ford","model":"Mondeo","class":"Large","body_type":"saloon","original_price":20000,"rarity":45,"depreciation":0.85,"min_year":2007,"max_year":2022},
{"make":"Ford","model":"Mustang","class":"Sports","body_type":"sports car","original_price":32000,"rarity":8,"depreciation":0.93,"min_year":2015,"max_year":2026},
{"make":"Ford","model":"Kuga","class":"Medium","body_type":"suv","original_price":20000,"rarity":60,"depreciation":0.89,"min_year":2008,"max_year":2026},
{"make":"Genesis","model":"GV70","class":"Luxury","body_type":"suv","original_price":41000,"rarity":3,"depreciation":0.85,"min_year":2021,"max_year":2026},
{"make":"Honda","model":"Civic","class":"Medium","body_type":"hatchback","original_price":16000,"rarity":75,"depreciation":0.90,"min_year":2006,"max_year":2026},
{"make":"Honda","model":"CR-V","class":"Large","body_type":"suv","original_price":23000,"rarity":55,"depreciation":0.90,"min_year":2006,"max_year":2026},
{"make":"Honda","model":"HR-V","class":"Medium","body_type":"crossover suv","original_price":19000,"rarity":30,"depreciation":0.89,"min_year":2015,"max_year":2026},
{"make":"Honda","model":"Jazz","class":"Small","body_type":"small hatchback","original_price":11000,"rarity":55,"depreciation":0.91,"min_year":2006,"max_year":2026},
{"make":"Hyundai","model":"i10","class":"Small","body_type":"city car","original_price":8000,"rarity":75,"depreciation":0.90,"min_year":2008,"max_year":2026},
{"make":"Hyundai","model":"i20","class":"Small","body_type":"small hatchback","original_price":10000,"rarity":65,"depreciation":0.90,"min_year":2009,"max_year":2026},
{"make":"Hyundai","model":"i30","class":"Medium","body_type":"hatchback","original_price":13000,"rarity":60,"depreciation":0.89,"min_year":2007,"max_year":2026},
{"make":"Hyundai","model":"Tucson","class":"Medium","body_type":"suv","original_price":20000,"rarity":75,"depreciation":0.90,"min_year":2006,"max_year":2026},
{"make":"Hyundai","model":"Kona","class":"Medium","body_type":"crossover suv","original_price":18000,"rarity":55,"depreciation":0.89,"min_year":2017,"max_year":2026},
{"make":"Jaguar","model":"E-Pace","class":"Luxury","body_type":"crossover suv","original_price":28000,"rarity":12,"depreciation":0.84,"min_year":2017,"max_year":2026},
{"make":"Jaguar","model":"F-Pace","class":"Luxury","body_type":"suv","original_price":35000,"rarity":18,"depreciation":0.84,"min_year":2016,"max_year":2026},
{"make":"Jeep","model":"Compass","class":"Medium","body_type":"suv","original_price":18000,"rarity":20,"depreciation":0.86,"min_year":2007,"max_year":2026},
{"make":"Jeep","model":"Wrangler","class":"Large","body_type":"suv","original_price":25000,"rarity":8,"depreciation":0.93,"min_year":2006,"max_year":2026},
{"make":"Jeep","model":"Renegade","class":"Medium","body_type":"crossover suv","original_price":17000,"rarity":18,"depreciation":0.86,"min_year":2015,"max_year":2026},
{"make":"Kia","model":"Niro","class":"Medium","body_type":"crossover suv","original_price":22000,"rarity":35,"depreciation":0.90,"min_year":2016,"max_year":2026},
{"make":"Kia","model":"Picanto","class":"Small","body_type":"city car","original_price":7000,"rarity":80,"depreciation":0.91,"min_year":2006,"max_year":2026},
{"make":"Kia","model":"Ceed","class":"Medium","body_type":"hatchback","original_price":13000,"rarity":65,"depreciation":0.90,"min_year":2007,"max_year":2026},
{"make":"Kia","model":"Sportage","class":"Medium","body_type":"suv","original_price":18000,"rarity":85,"depreciation":0.90,"min_year":2006,"max_year":2026},
{"make":"Kia","model":"Rio","class":"Small","body_type":"small hatchback","original_price":9000,"rarity":55,"depreciation":0.89,"min_year":2006,"max_year":2023},
{"make":"Lamborghini","model":"Urus","class":"Supercar","body_type":"large suv","original_price":160000,"rarity":1,"depreciation":0.94,"min_year":2018,"max_year":2026},
{"make":"Land Rover","model":"Defender","class":"Large","body_type":"large suv","original_price":45000,"rarity":18,"depreciation":0.92,"min_year":2020,"max_year":2026},
{"make":"Land Rover","model":"Discovery","class":"Large","body_type":"large suv","original_price":40000,"rarity":15,"depreciation":0.85,"min_year":2006,"max_year":2026},
{"make":"Land Rover","model":"Range Rover","class":"Luxury","body_type":"large suv","original_price":65000,"rarity":12,"depreciation":0.83,"min_year":2006,"max_year":2026},
{"make":"Land Rover","model":"Range Rover Velar","class":"Luxury","body_type":"suv","original_price":45000,"rarity":10,"depreciation":0.85,"min_year":2017,"max_year":2026},
{"make":"Land Rover","model":"Range Rover Evoque","class":"Luxury","body_type":"crossover suv","original_price":30000,"rarity":30,"depreciation":0.86,"min_year":2011,"max_year":2026},
{"make":"Lotus","model":"Emira","class":"Sports","body_type":"sports car","original_price":80000,"rarity":2,"depreciation":0.94,"min_year":2022,"max_year":2026},
{"make":"Mazda","model":"CX-30","class":"Medium","body_type":"crossover suv","original_price":22000,"rarity":25,"depreciation":0.90,"min_year":2019,"max_year":2026},
{"make":"Mazda","model":"CX-5","class":"Medium","body_type":"suv","original_price":22000,"rarity":55,"depreciation":0.90,"min_year":2012,"max_year":2026},
{"make":"Mazda","model":"MX-5","class":"Sports","body_type":"convertible","original_price":18000,"rarity":30,"depreciation":0.94,"min_year":2006,"max_year":2026},
{"make":"Mazda","model":"Mazda3","class":"Medium","body_type":"hatchback","original_price":15000,"rarity":35,"depreciation":0.89,"min_year":2006,"max_year":2026},
{"make":"Mazda","model":"Mazda6","class":"Large","body_type":"saloon","original_price":20000,"rarity":20,"depreciation":0.88,"min_year":2006,"max_year":2024},
{"make":"Mercedes-Benz","model":"GLA","class":"Luxury","body_type":"crossover suv","original_price":30000,"rarity":30,"depreciation":0.87,"min_year":2014,"max_year":2026},
{"make":"Mercedes-Benz","model":"GLC","class":"Luxury","body_type":"suv","original_price":35000,"rarity":35,"depreciation":0.87,"min_year":2015,"max_year":2026},
{"make":"Mercedes-Benz","model":"A-Class","class":"Medium","body_type":"hatchback","original_price":18000,"rarity":75,"depreciation":0.89,"min_year":2006,"max_year":2026},
{"make":"Mercedes-Benz","model":"C-Class","class":"Luxury","body_type":"saloon","original_price":25000,"rarity":65,"depreciation":0.87,"min_year":2006,"max_year":2026},
{"make":"Mercedes-Benz","model":"E-Class","class":"Luxury","body_type":"saloon","original_price":35000,"rarity":45,"depreciation":0.86,"min_year":2006,"max_year":2026},
{"make":"Mercedes-Benz","model":"S-Class","class":"Luxury","body_type":"saloon","original_price":65000,"rarity":12,"depreciation":0.81,"min_year":2006,"max_year":2026},
{"make":"Mercedes-Benz","model":"G-Class","class":"Luxury","body_type":"large suv","original_price":85000,"rarity":3,"depreciation":0.94,"min_year":2006,"max_year":2026},
{"make":"MG","model":"3","class":"Small","body_type":"small hatchback","original_price":9000,"rarity":35,"depreciation":0.88,"min_year":2013,"max_year":2026},
{"make":"MG","model":"4","class":"Medium","body_type":"hatchback","original_price":26000,"rarity":25,"depreciation":0.85,"min_year":2022,"max_year":2026},
{"make":"MG","model":"HS","class":"Medium","body_type":"suv","original_price":18000,"rarity":40,"depreciation":0.87,"min_year":2019,"max_year":2026},
{"make":"MG","model":"ZS","class":"Medium","body_type":"crossover suv","original_price":15000,"rarity":45,"depreciation":0.87,"min_year":2017,"max_year":2026},
{"make":"MINI","model":"Cooper","class":"Small","body_type":"small hatchback","original_price":15000,"rarity":75,"depreciation":0.91,"min_year":2006,"max_year":2026},
{"make":"MINI","model":"Clubman","class":"Medium","body_type":"estate","original_price":18000,"rarity":18,"depreciation":0.88,"min_year":2007,"max_year":2024},
{"make":"MINI","model":"Convertible","class":"Small","body_type":"convertible","original_price":18000,"rarity":12,"depreciation":0.90,"min_year":2006,"max_year":2026},
{"make":"MINI","model":"Countryman","class":"Medium","body_type":"crossover suv","original_price":22000,"rarity":35,"depreciation":0.89,"min_year":2010,"max_year":2026},
{"make":"Nissan","model":"Juke","class":"Small","body_type":"crossover suv","original_price":13000,"rarity":75,"depreciation":0.89,"min_year":2010,"max_year":2026},
{"make":"Nissan","model":"Micra","class":"Small","body_type":"small hatchback","original_price":9000,"rarity":70,"depreciation":0.89,"min_year":2006,"max_year":2023},
{"make":"Nissan","model":"Qashqai","class":"Medium","body_type":"suv","original_price":18000,"rarity":100,"depreciation":0.90,"min_year":2007,"max_year":2026},
{"make":"Nissan","model":"Note","class":"Small","body_type":"small hatchback","original_price":10000,"rarity":35,"depreciation":0.87,"min_year":2006,"max_year":2017},
{"make":"Peugeot","model":"208","class":"Small","body_type":"small hatchback","original_price":11000,"rarity":75,"depreciation":0.89,"min_year":2012,"max_year":2026},
{"make":"Peugeot","model":"308","class":"Medium","body_type":"hatchback","original_price":16000,"rarity":65,"depreciation":0.88,"min_year":2007,"max_year":2026},
{"make":"Peugeot","model":"508","class":"Large","body_type":"saloon","original_price":25000,"rarity":15,"depreciation":0.85,"min_year":2011,"max_year":2026},
{"make":"Peugeot","model":"2008","class":"Small","body_type":"crossover suv","original_price":15000,"rarity":65,"depreciation":0.89,"min_year":2013,"max_year":2026},
{"make":"Peugeot","model":"3008","class":"Medium","body_type":"suv","original_price":20000,"rarity":75,"depreciation":0.89,"min_year":2009,"max_year":2026},
{"make":"Peugeot","model":"5008","class":"Large","body_type":"large suv","original_price":25000,"rarity":35,"depreciation":0.88,"min_year":2009,"max_year":2026},
{"make":"Polestar","model":"2","class":"Luxury","body_type":"hatchback","original_price":45000,"rarity":8,"depreciation":0.84,"min_year":2020,"max_year":2026},
{"make":"Porsche","model":"718 Cayman","class":"Sports","body_type":"sports car","original_price":45000,"rarity":8,"depreciation":0.94,"min_year":2016,"max_year":2026},
{"make":"Porsche","model":"911","class":"Sports","body_type":"sports car","original_price":65000,"rarity":12,"depreciation":0.96,"min_year":2006,"max_year":2026},
{"make":"Porsche","model":"Macan","class":"Luxury","body_type":"suv","original_price":40000,"rarity":25,"depreciation":0.90,"min_year":2014,"max_year":2026},
{"make":"Porsche","model":"Cayenne","class":"Luxury","body_type":"large suv","original_price":45000,"rarity":20,"depreciation":0.89,"min_year":2006,"max_year":2026},
{"make":"Porsche","model":"Boxster","class":"Sports","body_type":"convertible","original_price":35000,"rarity":8,"depreciation":0.93,"min_year":2006,"max_year":2016},
{"make":"Porsche","model":"Taycan","class":"Luxury","body_type":"saloon","original_price":70000,"rarity":5,"depreciation":0.82,"min_year":2020,"max_year":2026},
{"make":"Porsche","model":"Panamera","class":"Luxury","body_type":"4-door coupe","original_price":60000,"rarity":10,"depreciation":0.86,"min_year":2009,"max_year":2026},
{"make":"Renault","model":"Captur","class":"Small","body_type":"crossover suv","original_price":14000,"rarity":65,"depreciation":0.89,"min_year":2013,"max_year":2026},
{"make":"Renault","model":"Clio","class":"Small","body_type":"small hatchback","original_price":9000,"rarity":90,"depreciation":0.90,"min_year":2006,"max_year":2026},
{"make":"Renault","model":"Megane","class":"Medium","body_type":"hatchback","original_price":15000,"rarity":50,"depreciation":0.87,"min_year":2006,"max_year":2026},
{"make":"Rolls-Royce","model":"Cullinan","class":"Luxury","body_type":"large suv","original_price":250000,"rarity":1,"depreciation":0.88,"min_year":2018,"max_year":2026},
{"make":"Rolls-Royce","model":"Phantom","class":"Luxury","body_type":"saloon","original_price":250000,"rarity":1,"depreciation":0.86,"min_year":2006,"max_year":2026},
{"make":"SEAT","model":"Ateca","class":"Medium","body_type":"suv","original_price":18000,"rarity":35,"depreciation":0.89,"min_year":2016,"max_year":2026},
{"make":"SEAT","model":"Ibiza","class":"Small","body_type":"small hatchback","original_price":9000,"rarity":85,"depreciation":0.90,"min_year":2006,"max_year":2026},
{"make":"SEAT","model":"Leon","class":"Medium","body_type":"hatchback","original_price":14000,"rarity":75,"depreciation":0.89,"min_year":2006,"max_year":2026},
{"make":"SEAT","model":"Mii","class":"Small","body_type":"city car","original_price":8000,"rarity":25,"depreciation":0.89,"min_year":2012,"max_year":2021},
{"make":"Skoda","model":"Fabia","class":"Small","body_type":"small hatchback","original_price":9000,"rarity":85,"depreciation":0.90,"min_year":2006,"max_year":2026},
{"make":"Skoda","model":"Karoq","class":"Medium","body_type":"suv","original_price":20000,"rarity":45,"depreciation":0.90,"min_year":2017,"max_year":2026},
{"make":"Skoda","model":"Octavia","class":"Large","body_type":"hatchback","original_price":15000,"rarity":85,"depreciation":0.91,"min_year":2006,"max_year":2026},
{"make":"Skoda","model":"Superb","class":"Large","body_type":"saloon","original_price":22000,"rarity":40,"depreciation":0.89,"min_year":2006,"max_year":2026},
{"make":"Smart","model":"Forfour","class":"Small","body_type":"small hatchback","original_price":9000,"rarity":12,"depreciation":0.85,"min_year":2006,"max_year":2021},
{"make":"Smart","model":"Fortwo","class":"Small","body_type":"city car","original_price":8000,"rarity":25,"depreciation":0.88,"min_year":2006,"max_year":2024},
{"make":"Suzuki","model":"Swift","class":"Small","body_type":"small hatchback","original_price":9000,"rarity":65,"depreciation":0.91,"min_year":2006,"max_year":2026},
{"make":"Suzuki","model":"Vitara","class":"Medium","body_type":"suv","original_price":16000,"rarity":40,"depreciation":0.90,"min_year":2015,"max_year":2026},
{"make":"Suzuki","model":"Jimny","class":"Small","body_type":"suv","original_price":15000,"rarity":8,"depreciation":0.96,"min_year":2006,"max_year":2026},
{"make":"Tesla","model":"Model 3","class":"Luxury","body_type":"saloon","original_price":40000,"rarity":40,"depreciation":0.83,"min_year":2019,"max_year":2026},
{"make":"Tesla","model":"Model Y","class":"Luxury","body_type":"suv","original_price":45000,"rarity":45,"depreciation":0.84,"min_year":2022,"max_year":2026},
{"make":"Tesla","model":"Model X","class":"Luxury","body_type":"large suv","original_price":80000,"rarity":5,"depreciation":0.80,"min_year":2016,"max_year":2026},
{"make":"Tesla","model":"Model S","class":"Luxury","body_type":"saloon","original_price":60000,"rarity":8,"depreciation":0.81,"min_year":2014,"max_year":2026},
{"make":"Toyota","model":"Aygo","class":"Small","body_type":"city car","original_price":8000,"rarity":70,"depreciation":0.91,"min_year":2006,"max_year":2022},
{"make":"Toyota","model":"Corolla","class":"Medium","body_type":"hatchback","original_price":20000,"rarity":75,"depreciation":0.92,"min_year":2006,"max_year":2026},
{"make":"Toyota","model":"RAV4","class":"Large","body_type":"suv","original_price":25000,"rarity":65,"depreciation":0.93,"min_year":2006,"max_year":2026},
{"make":"Toyota","model":"C-HR","class":"Medium","body_type":"crossover suv","original_price":20000,"rarity":55,"depreciation":0.91,"min_year":2016,"max_year":2026},
{"make":"Toyota","model":"Yaris","class":"Small","body_type":"small hatchback","original_price":10000,"rarity":90,"depreciation":0.92,"min_year":2006,"max_year":2026},
{"make":"Vauxhall","model":"Astra","class":"Medium","body_type":"hatchback","original_price":14000,"rarity":90,"depreciation":0.88,"min_year":2006,"max_year":2026},
{"make":"Vauxhall","model":"Corsa","class":"Small","body_type":"small hatchback","original_price":9000,"rarity":100,"depreciation":0.89,"min_year":2006,"max_year":2026},
{"make":"Vauxhall","model":"Grandland","class":"Medium","body_type":"suv","original_price":22000,"rarity":35,"depreciation":0.87,"min_year":2017,"max_year":2026},
{"make":"Vauxhall","model":"Crossland","class":"Small","body_type":"crossover suv","original_price":16000,"rarity":35,"depreciation":0.86,"min_year":2017,"max_year":2024},
{"make":"Vauxhall","model":"Mokka","class":"Small","body_type":"crossover suv","original_price":15000,"rarity":65,"depreciation":0.88,"min_year":2012,"max_year":2026},
{"make":"Volkswagen","model":"Golf","class":"Medium","body_type":"hatchback","original_price":16000,"rarity":100,"depreciation":0.91,"min_year":2006,"max_year":2026},
{"make":"Volkswagen","model":"Polo","class":"Small","body_type":"small hatchback","original_price":10000,"rarity":100,"depreciation":0.90,"min_year":2006,"max_year":2026},
{"make":"Volkswagen","model":"Passat","class":"Large","body_type":"saloon","original_price":20000,"rarity":55,"depreciation":0.88,"min_year":2006,"max_year":2026},
{"make":"Volkswagen","model":"Scirocco","class":"Sports","body_type":"2-door coupe","original_price":18000,"rarity":15,"depreciation":0.89,"min_year":2008,"max_year":2017},
{"make":"Volkswagen","model":"Tiguan","class":"Medium","body_type":"suv","original_price":20000,"rarity":85,"depreciation":0.90,"min_year":2007,"max_year":2026},
{"make":"Volkswagen","model":"T-Roc","class":"Medium","body_type":"crossover suv","original_price":20000,"rarity":65,"depreciation":0.89,"min_year":2017,"max_year":2026},
{"make":"Volvo","model":"XC40","class":"Luxury","body_type":"crossover suv","original_price":28000,"rarity":35,"depreciation":0.88,"min_year":2017,"max_year":2026},
{"make":"Volvo","model":"XC60","class":"Luxury","body_type":"suv","original_price":35000,"rarity":45,"depreciation":0.88,"min_year":2008,"max_year":2026},
{"make":"Volvo","model":"XC90","class":"Luxury","body_type":"large suv","original_price":45000,"rarity":25,"depreciation":0.86,"min_year":2006,"max_year":2026},
{"make":"Volvo","model":"S60","class":"Luxury","body_type":"saloon","original_price":25000,"rarity":15,"depreciation":0.86,"min_year":2006,"max_year":2026}
]

demand_change_messages = ["Your team have noticed an increase in the demand for ",
                          "You've noticed an increase in people asking about ",
                          "There has been a growing number of sales worldwide of ",
                          "A large increase has been spotted in the market for ",
                          "The trend across the country is growing favour for "]

demand_levels = [0.75, 0.9, 1, 1.1, 1.25]
market_demand = {
    "Small": 1.0,
    "Medium": 1.0,
    "Large": 1.0,
    "Luxury": 1.0,
    "Sports": 1.0,
    "Supercar": 1.0}


car_capacity = random.randint(3, 5)
bank_balances = [7500, 8750, 10000, 11250, 12500, 13750, 15000, 16250, 17500, 18750, 20000]
bank_balance = random.choice(bank_balances)
print(f"You will be starting with £{bank_balance} and space for {car_capacity} cars. Good luck.")

def new_day():
    global days_passed
    days_passed += 1
    global daily_offer_limit
    global offers_received
    daily_offer_limit = random.randint(1, car_capacity // 2)
    offers_received = 0


def view_inventory():
    print(f"""
= = = = = = = = = =
YOUR INVENTORY
= = = = = = = = = =
Your bank balance is £{bank_balance}.
""")
    if len(inventory) == 0:
        print("Your inventory is empty.")
        return
    print("The current cars in your inventory:")
    for car in inventory:
        print(f"{car['year']} {car['make']} {car['model']} - bought for £{car['bought_for']}, asking for £{car['asking_price']}")

def set_asking_price(car):
    print(f"You paid £{car['bought_for']} for the {car['year']} {car['make']} {car['model']}.")
    while True:
        answer = input("Set your asking price: £")
        if not answer.isdigit():
            print("Please enter a whole number, like 6500.")
            continue
        asking_price = int(answer)
        if asking_price == 0:
            print("The price must be more than £0.")
            continue
        if asking_price > car["bought_for"] * 2:
            print(f"Your adviser states that you cannot ask for more than 2 times what you paid (£{car['bought_for']}).")
            continue
        break
    car["asking_price"] = asking_price
    car["multiplier"] = round(asking_price / car["bought_for"], 2)
    print(f"Asking price set to £{asking_price} (x{car['multiplier']} of what you paid).")

def purchase_car():
    global bank_balance
    if len(inventory) >= car_capacity:
        print("Your inventory is full. Either expand your car capacity or sell a car first.")
        return
    print(f"""
= = = = = = = = = =
VEHICLE MARKET
= = = = = = = = = =
Your bank balance is £{bank_balance}.
""")
    rarities = [car["rarity"] for car in cars]
    car_options = random.choices(cars, weights=rarities, k=5)
    car_1_year = random.randint(car_options[0]["min_year"], car_options[0]["max_year"])
    car_2_year = random.randint(car_options[1]["min_year"], car_options[1]["max_year"])
    car_3_year = random.randint(car_options[2]["min_year"], car_options[2]["max_year"])
    car_4_year = random.randint(car_options[3]["min_year"], car_options[3]["max_year"])
    car_5_year = random.randint(car_options[4]["min_year"], car_options[4]["max_year"])
    car_1_price = car_options[0]["original_price"] * (car_options[0]["depreciation"] ** (2026 - car_1_year))
    car_2_price = car_options[1]["original_price"] * (car_options[1]["depreciation"] ** (2026 - car_2_year))
    car_3_price = car_options[2]["original_price"] * (car_options[2]["depreciation"] ** (2026 - car_3_year))
    car_4_price = car_options[3]["original_price"] * (car_options[3]["depreciation"] ** (2026 - car_4_year))
    car_5_price = car_options[4]["original_price"] * (car_options[4]["depreciation"] ** (2026 - car_5_year))
    car_1_final_price = round(int(car_1_price + random.randint(0 - int(car_1_price / 20), int(car_1_price / 20))), -1)
    car_2_final_price = round(int(car_2_price + random.randint(0 - int(car_2_price / 20), int(car_2_price / 20))), -1)
    car_3_final_price = round(int(car_3_price + random.randint(0 - int(car_3_price / 20), int(car_3_price / 20))), -1)
    car_4_final_price = round(int(car_4_price + random.randint(0 - int(car_4_price / 20), int(car_4_price / 20))), -1)
    car_5_final_price = round(int(car_5_price + random.randint(0 - int(car_5_price / 20), int(car_5_price / 20))), -1)
    print(f"""Option 1 : {car_options[0]["make"]} {car_options[0]["model"]} from {car_1_year}, worth £{car_1_final_price}
Option 2 : {car_options[1]["make"]} {car_options[1]["model"]} from {car_2_year}, worth £{car_2_final_price}
Option 3 : {car_options[2]["make"]} {car_options[2]["model"]} from {car_3_year}, worth £{car_3_final_price}
Option 4 : {car_options[3]["make"]} {car_options[3]["model"]} from {car_4_year}, worth £{car_4_final_price}
Option 5 : {car_options[4]["make"]} {car_options[4]["model"]} from {car_5_year}, worth £{car_5_final_price}""")
    while True:
        car_choice = input("Choose a car (1-5): ")
        if car_choice.isdigit() and 1 <= int(car_choice) <= 5:
            car_choice = int(car_choice)
            break
        print("Invalid choice. Please enter a number between 1 and 5.")
    cars_before = len(inventory)
    if car_choice == 1:
        if bank_balance - car_1_final_price < 0:
            print("The deal fell through due to insufficient funds.")
        else:
            bank_balance -= car_1_final_price
            inventory.append({**car_options[0], "year": car_1_year, "bought_for": car_1_final_price})
    if car_choice == 2:
        if bank_balance - car_2_final_price < 0:
            print("The deal fell through due to insufficient funds.")
        else:
            bank_balance -= car_2_final_price
            inventory.append({**car_options[1], "year": car_2_year, "bought_for": car_2_final_price})
    if car_choice == 3:
        if bank_balance - car_3_final_price < 0:
            print("The deal fell through due to insufficient funds.")
        else:
            bank_balance -= car_3_final_price
            inventory.append({**car_options[2], "year": car_3_year, "bought_for": car_3_final_price})
    if car_choice == 4:
        if bank_balance - car_4_final_price < 0:
            print("The deal fell through due to insufficient funds.")
        else:
            bank_balance -= car_4_final_price
            inventory.append({**car_options[3], "year": car_4_year, "bought_for": car_4_final_price})
    if car_choice == 5:
        if bank_balance - car_5_final_price < 0:
            print("The deal fell through due to insufficient funds.")
        else:
            bank_balance -= car_5_final_price
            inventory.append({**car_options[4], "year": car_5_year, "bought_for": car_5_final_price})
    if len(inventory) > cars_before:
        print()
        set_asking_price(inventory[-1])
        print()
        
def sell_car():
    global bank_balance
    global total_profit
    global offers_received
    if offers_received >= daily_offer_limit:
        print("There's no more offers today.")
        return
    if len(inventory) == 0:
        print("You have no cars to sell. Buy a car first.")
        return
    print(f"""
= = = = = = = = = =
OFFERS FOR YOUR CARS
= = = = = = = = = =
Your bank balance is £{bank_balance}.
""")
    weights = []
    for car in inventory:
        rarity_weight = 50 + (car["rarity"] - 50) / 3
        demand_weight = market_demand[car["class"]]
        markup_weight = 1 / car["multiplier"]
        offer_weight = rarity_weight * demand_weight * markup_weight
        weights.append(offer_weight)
    car = random.choices(inventory, weights=weights, k=1)[0]
    selected_weight = weights[inventory.index(car)]
    offer_chance = min(0.8, selected_weight / 100)
    if random.random() > offer_chance:
        print("No customers were interested in your cars.")
        return
    demand_multiplier = market_demand[car["class"]]
    market_value = car["asking_price"] * demand_multiplier
    offer_price = round(market_value + random.randint(-int(market_value / 20),int(market_value / 20)), -1)
    print(f"An offer came in for your {car['year']} {car['make']} {car['model']} that you bought for {car['bought_for']}: £{offer_price}")
    offers_received += 1
    print(f"Your asking price is {car['asking_price']}.")
    sell_choice = input("Press ENTER to accept or type anything before pressing ENTER to decline.")
    if not sell_choice:
        bank_balance += offer_price
        sale_profit = offer_price - car["bought_for"]
        total_profit += sale_profit
        print(f"You sold the {car['make']} {car['model']} for £{offer_price}, a £{sale_profit} profit.")
        inventory.remove(car)

def close_company():
    global game_active
    passcode = "".join([str(random.randint(0,9)) for passcodenum in range(6)])
    print(f"Your bank balance is {bank_balance}.")
    close_company_choice = input(f"Do you really want to close the company? Type {passcode} to confirm.")
    if close_company_choice == passcode:
        print(f"""You have shut down the dealership.
Total profit made : £{total_profit}
Days passed : {days_passed}
Cars in possession : {len(inventory)}
{"Congratulations." if total_profit > 0 else "Commiserations."}""")
        game_active = False
    else:
        print("You chose not to shut down the dealership.")

def demand_changes():
    if days_passed % 5 == 0:
        demand_class = random.choice(list(market_demand.keys()))
        old_demand = market_demand[demand_class]
        new_demand = random.choice(demand_levels)
        market_demand[demand_class] = new_demand
        print()
        if new_demand > old_demand:
            print(random.choice(demand_change_messages) + demand_class + " cars.")
        elif new_demand < old_demand:
            print("Demand has decreased for " + demand_class + " cars.")
        else:
            print("Demand for " + demand_class + " cars has remained unchanged.")
        print()

def upgrade_facilities():
    global bank_balance
    global car_capacity
    print()
    if bank_balance < upgrade_costs[0]:
        print("You don't have the funds to expand your facilities")
        print()
        return
    expansion_choice = input(f"ENTER to expand facilities for {upgrade_costs[0]} or type anything to decline.")
    if not expansion_choice:
        facility_level += 1
        bank_balance -= upgrade_costs[0]
        upgrade_costs.remove(upgrade_costs[0])
        car_capacity *= (1.5 ** facility_level)
    else:
        print("You rejected the upgrade for now")
    print()
        
    
    
    


days_passed = 0
inventory = []
total_profit = 0
daily_offer_limit = random.randint((1 if car_capacity // 10 == 0 else car_capacity // 10), car_capacity // 2)
offers_received = 0
upgrade_costs = [100000, 150000, 200000, 300000, 500000, 750000, 1000000]
facility_level = 1


game_active = True
while game_active:
    new_day()
    print("Day", days_passed)
    next_action = " "
    demand_changes()
    while next_action != "":
        next_action = input("What would you like to do now?")
        if not next_action:
            break
        elif next_action == "?":
            print("""Menu
ENTER : Progress time
P : Purchase a car
S : Sell one of your cars
V : View your inventory
U : Upgrade dealership capacity
X : Shut down the dealership""")
        elif next_action.lower() == "p":
            purchase_car()
        elif next_action.lower() == "s":
            sell_car()
        elif next_action.lower() == "v":
            view_inventory()
        elif next_action.lower() == "u":
            upgrade_facilities()
        elif next_action.lower() == "x":
            close_company()
        else:
            print("That action was not recognised. Type ? for help.")
            break
    
        
    
    


    



    

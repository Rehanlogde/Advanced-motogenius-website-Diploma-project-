import pandas as pd
import csv

data = [
    {"Field": "greeting", "UserInput": "hello", "BotResponse": "Hey racer, what's in your mind today"},
    {"Field": "greeting", "UserInput": "hola", "BotResponse": "Hey racer, what's in your mind today"},
    {"Field": "greeting", "UserInput": "hey", "BotResponse": "Hey racer, what's in your mind today"},
    {"Field": "status", "UserInput": "how are u", "BotResponse": "Iam too good,\n1. Engine oil checking - good,\n2. Coolant - good\nAll good 👍"},
    {"Field": "identity", "UserInput": "who are u", "BotResponse": "Iam Autocot - recob's ek lota chatbot. I can help u in solving your problems regarding your vehicles"},
    {"Field": "status", "UserInput": "how u are doing", "BotResponse": "Iam too good,\n1. Engine oil checking - good,\n2. Coolant - good\nAll good 👍"},
    {"Field": "status", "UserInput": "what are u doing", "BotResponse": "Nothing just waiting for carguys and bikers"},
    {"Field": "appointment", "UserInput": "Book an appointment", "BotResponse": "need the database"},
    {"Field": "car suggestion", "UserInput": "suggest me a car", "BotResponse": "need the programmer"},
    {"Field": "car suggestion", "UserInput": "new car", "BotResponse": "turn to suggest"},
    {"Field": "car suggestion", "UserInput": "car for family", "BotResponse": "need the programmer"},
    {"Field": "specification", "UserInput": "give me the specifications", "BotResponse": "need the programmer"},
    {"Field": "specification", "UserInput": "specification about car", "BotResponse": "need the programmer"},
    {"Field": "specification", "UserInput": "please give me the specifications", "BotResponse": "need the programmer"},
    {"Field": "engine oil", "UserInput": "engine oil", "BotResponse": "Type engine oil changing duration for cars/bikes to know about when u should change the engine oil of your vehicles."},
    {"Field": "engine oil", "UserInput": "engine oil changing duration", "BotResponse": "1. For four wheelers the engine oil chaging duration is around 5000-10000 kilometers 2. For two wheelers the engine oil chaging duration it's around 3000-5000 kilometers"},
    {"Field": "engine oil", "UserInput": "engine oil changing duration for cars", "BotResponse": "For four wheelers the engine oil chaging duration is around 5000-10000 kilometers"},
    {"Field": "engine oil", "UserInput": "engine oil chaning duration for bike", "BotResponse": "For two wheelers the engine oil changing duration is around 3000-5000 kilometers"},
    {"Field": "brake pads", "UserInput": "brake pads duration", "BotResponse": "For four wheelers the brake pads changing duration is around 40000-100000 \nFor two wheelers the brake pads changing duration is around 12-15kms"},
    {"Field": "engine overheating", "UserInput": "engine overheating issue", "BotResponse": "Engine overheating can happen due to several mechanical or environmental issues. Here's a breakdown of the main causes:\nMechanical/Component-Related Causes: Low Coolant Level, Coolant Leak, Thermostat, Radiator, Water Pump, Fan Failure, Blocked Hoses, Head Gasket, Low Oil\nEnvironmental Causes: Overloading, Blocked Radiator, Poor Maintenance"},
    {"Field": "wiper fluid", "UserInput": "how to change the wiper washer fluid", "BotResponse": "To change the wiper washer fluid follow these steps 1. Open the hood\n2. Locate the washer fluid reservoir (haivng white/blue plastic cover)\n3. Open it\n4. Drain the existing fluid\n5. Pour the new wiper fluid\n6. Close the cap\n7. Close the hood\nAnd you are all set"},
    {"Field": "jumpstart", "UserInput": "How to jumpstart the car", "BotResponse": "Steps 1–13 to jumpstart a car (cables order, start good car, then dead car, remove cables in reverse order)"},
    {"Field": "jumpstart", "UserInput": "How do i jumpstart the car", "BotResponse": "Steps 1–13 to jumpstart a car (cables order, start good car, then dead car, remove cables in reverse order)"},
    {"Field": "jumpstart", "UserInput": "to jumpstart the car", "BotResponse": "Steps 1–13 to jumpstart a car (cables order, start good car, then dead car, remove cables in reverse order)"},
    {"Field": "engine light", "UserInput": "engine light", "BotResponse": "What do u want to know?\n1. The reason why the engine light pops up\n2. The solution for the engine light popped up"},
    {"Field": "engine light", "UserInput": "why engine light occurs", "BotResponse": "List of 14 reasons: Fuel Cap, O2 sensor, MAF, Catalytic Converter, Spark Plugs, EGR, Battery, Vacuum Leak, Fuel Injector, Transmission, Emissions, Thermostat, EVAP, Air Filter"},
    {"Field": "engine light", "UserInput": "reasons of engine light occuring", "BotResponse": "List of 14 reasons: Fuel Cap, O2 sensor, MAF, Catalytic Converter, Spark Plugs, EGR, Battery, Vacuum Leak, Fuel Injector, Transmission, Emissions, Thermostat, EVAP, Air Filter"},
    {"Field": "engine light", "UserInput": "engine light solution", "BotResponse": "Stepwise: Check fuel cap, restart, OBD-II scan, inspect sensors/plugs/catalytic/air filter/vacuum/EVAP, clear code, test drive, visit mechanic if persists"},
    {"Field": "engine light", "UserInput": "how do i solve the engine light issue", "BotResponse": "Stepwise: Check fuel cap, restart, OBD-II scan, inspect sensors/plugs/catalytic/air filter/vacuum/EVAP, clear code, test drive, visit mechanic if persists"},
    {"Field": "engine light", "UserInput": "how can i get rid off the engine light popping in my vehicle", "BotResponse": "Stepwise: Check fuel cap, restart, OBD-II scan, inspect sensors/plugs/catalytic/air filter/vacuum/EVAP, clear code, test drive, visit mechanic if persists"},
    {"Field": "washing tips", "UserInput": "washing tips", "BotResponse": "Weekly wash tips: spray water, foam, microfiber cloth rub, rinse spray, dry with microfiber\nBook service if needed"},
    {"Field": "washing tips", "UserInput": "how do i wash my car", "BotResponse": "Weekly wash tips: spray water, foam, microfiber cloth rub, rinse spray, dry with microfiber\nBook service if needed"},
    {"Field": "washing tips", "UserInput": "when should i wash my car", "BotResponse": "You should wash your cars and bikes atleast once in a week to ensure it is more cleaner\nIf want the car wash by us please book the service"},
    {"Field": "washing tips", "UserInput": "does more washing leads to scratches ?", "BotResponse": "nope until and unless the cloth is microfibre"},
    {"Field": "washing tips", "UserInput": "washing leads to scracthes on car", "BotResponse": "nope until and unless the cloth is microfibre"},
    {"Field": "service", "UserInput": "tell me about the service duration", "BotResponse": "List of service durations (BMW 10k/12mo, Aston Martin 16k/12mo, Ferrari 12–15k/yr, KTM 5–7.5k/6mo, Kawasaki 6k/6mo, Mercedes 15k/12mo, Audi 15k/12mo, Lexus 10k/12mo, Porsche 15–20k/12mo, Lamborghini 15k/12mo)"},
    {"Field": "service", "UserInput": "service durations", "BotResponse": "List of service durations (same as above)"},
    {"Field": "service", "UserInput": "what are the service durations for various vehicles", "BotResponse": "List of service durations (same as above)"},
    {"Field": "generic", "UserInput": "okay", "BotResponse": "Hmm.. anything else??"},
    {"Field": "generic", "UserInput": "ok", "BotResponse": "Hmm.. anything else??"}
]


csvfile = pd.DataFrame(data)

csvfile.to_csv("chatbot_training_data.csv", index=False)
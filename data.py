import sqlite3

conn = sqlite3.connect('microdatawarehouse.db')

conn.execute('''
    CREATE TABLE IF NOT EXISTS sales (
        PRODUCT_ID TEXT PRIMARY KEY,
        PRODUCT_NAME TEXT,
        CATEGORY TEXT,
        PRICE REAL,
        QUANTITY INTEGER
    )
''')

conn.execute('''
    CREATE TABLE IF NOT EXISTS customers (
        CUSTOMER_ID TEXT PRIMARY KEY,
        CUSTOMER_NAME TEXT,
        REGION TEXT,
        TOTAL_PURCHASES REAL
    )
''')

conn.execute('''
    CREATE TABLE IF NOT EXISTS employees (
        EMPLOYEE_ID TEXT PRIMARY KEY,
        EMPLOYEE_NAME TEXT,
        DEPARTMENT TEXT,
        SALARY REAL
    )
''')

sales_data = [
    ('P001', 'Super Mario 64', 'Video Game', 59.99, 100),
    ('P002', 'The Legend of Zelda: Ocarina of Time', 'Video Game', 69.99, 80),
    ('P003', 'GoldenEye 007', 'Video Game', 49.99, 200),
    ('P004', 'Mario Kart 64', 'Video Game', 59.99, 1500),
    ('P005', 'Star Fox 64', 'Video Game', 54.99, 50),
    ('P006', 'Banjo-Kazooie', 'Video Game', 44.99, 30),
    ('P007', 'Donkey Kong 64', 'Video Game', 59.99, 250),
    ('P008', 'Diddy Kong Racing', 'Video Game', 49.99, 180),
    ('P009', 'Perfect Dark', 'Video Game', 59.99, 60),
    ('P010', 'Paper Mario', 'Video Game', 39.99, 100),
    ('P011', 'Pokémon Stadium', 'Video Game', 49.99, 120),
    ('P012', 'Wave Race 64', 'Video Game', 29.99, 300),
    ('P013', 'F-Zero X', 'Video Game', 39.99, 200),
    ('P014', 'Yoshi\'s Story', 'Video Game', 34.99, 40),
    ('P015', 'Kirby 64: The Crystal Shards', 'Video Game', 44.99, 90),
    ('P016', 'Conker\'s Bad Fur Day', 'Video Game', 69.99, 220),
    ('P017', 'Super Smash Bros.', 'Video Game', 59.99, 150),
    ('P018', 'Mario Party', 'Video Game', 49.99, 180),
    ('P019', 'Turok: Dinosaur Hunter', 'Video Game', 39.99, 80),
    ('P020', 'Pilotwings 64', 'Video Game', 29.99, 250),
    ('P021', '1080° Snowboarding', 'Video Game', 34.99, 120),
    ('P022', 'Excitebike 64', 'Video Game', 39.99, 100),
    ('P023', 'Mischief Makers', 'Video Game', 24.99, 200),
    ('P024', 'Blast Corps', 'Video Game', 29.99, 150),
    ('P025', 'Jet Force Gemini', 'Video Game', 44.99, 180),
    ('P026', 'Pokémon Snap', 'Video Game', 39.99, 100),
    ('P027', 'Ogre Battle 64', 'Video Game', 59.99, 90),
    ('P028', 'Harvest Moon 64', 'Video Game', 49.99, 80),
    ('P029', 'Body Harvest', 'Video Game', 34.99, 220),
    ('P030', 'Mario Tennis', 'Video Game', 29.99, 200)
]

customers_data = [
    ('C001', 'SLEEVE MC DICHAEL', 'North', 5000.00),
    ('C002', 'ONSON SWEEMEY', 'South', 7500.00),
    ('C003', 'DARRYL ARCHIDELD', 'East', 4200.00),
    ('C004', 'ANATOLI SMORIN', 'West', 6800.00),
    ('C005', 'RAY MC SCRIFF', 'North', 3900.00),
    ('C006', 'GLENNALYNN SMANDLE', 'South', 9200.00),
    ('C007', 'KEVIN NOGILNY', 'East', 5600.00),
    ('C008', 'BOBSON DUGNUT', 'West', 7100.00),
    ('C009', 'WILLIE DUSTICE', 'North', 4800.00),
    ('C010', 'JEROMY GRIDE', 'South', 6300.00),
    ('C011', 'SCOTT DORK', 'East', 5200.00),
    ('C012', 'SHONE FUKS', 'West', 8900.00),
    ('C013', 'MIKE TRUCK', 'North', 6500.00),
    ('C014', 'DWIGT RORTUGAL', 'South', 7800.00),
    ('C015', 'TIM SANDERS', 'East', 4500.00),
    ('C016', 'KARL DANDLETON', 'West', 6200.00),
    ('C017', 'TODD BONZALLES', 'North', 5800.00),
    ('C018', 'MIKE HERNANDEZ', 'South', 9500.00),
    ('C019', 'TONY SMARICK', 'East', 7300.00),
    ('C020', 'RICKY NOGGIN', 'West', 5400.00),
    ('C021', 'ART SHIRE', 'North', 6900.00),
    ('C022', 'BARRY BOPPER', 'South', 8200.00),
    ('C023', 'BROCK LEE', 'East', 4900.00),
    ('C024', 'SHAWN FURCOTTE', 'West', 7600.00),
    ('C025', 'DEAN WESREY', 'North', 6100.00),
    ('C026', 'SCOTT BORK', 'South', 8500.00),
    ('C027', 'JIMMY DUGNUT', 'East', 5700.00),
    ('C028', 'ALAN SMAIL', 'West', 7200.00),
    ('C029', 'BOBSON SANDERS', 'North', 6700.00),
    ('C030', 'STEVE MC DICHAEL', 'South', 9100.00)
]

employees_data = [
    ('E001', 'Bugs Bunny', 'Sales', 65000.00),
    ('E002', 'Daffy Duck', 'Marketing', 72000.00),
    ('E003', 'Porky Pig', 'Engineering', 85000.00),
    ('E004', 'Elmer Fudd', 'Sales', 68000.00),
    ('E005', 'Sylvester', 'Marketing', 75000.00),
    ('E006', 'Tweety', 'Engineering', 82000.00),
    ('E007', 'Yosemite Sam', 'Sales', 71000.00),
    ('E008', 'Foghorn Leghorn', 'Marketing', 69000.00),
    ('E009', 'Marvin the Martian', 'Engineering', 88000.00),
    ('E010', 'Speedy Gonzales', 'Sales', 66000.00),
    ('E011', 'Tasmanian Devil', 'Marketing', 74000.00),
    ('E012', 'Pepe Le Pew', 'Engineering', 79000.00),
    ('E013', 'Wile E. Coyote', 'Sales', 67000.00),
    ('E014', 'Road Runner', 'Marketing', 73000.00),
    ('E015', 'Lola Bunny', 'Engineering', 84000.00),
    ('E016', 'Gossamer', 'Sales', 70000.00),
    ('E017', 'Granny', 'Marketing', 76000.00),
    ('E018', 'Michigan J. Frog', 'Engineering', 81000.00),
    ('E019', 'Barnyard Dawg', 'Sales', 69000.00),
    ('E020', 'Miss Prissy', 'Marketing', 78000.00),
    ('E021', 'Charlie Dog', 'Engineering', 86000.00),
    ('E022', 'Hippety Hopper', 'Sales', 72000.00),
    ('E023', 'Claude Cat', 'Marketing', 75000.00),
    ('E024', 'Henery Hawk', 'Engineering', 83000.00),
    ('E025', 'Sam Sheepdog', 'Sales', 68000.00),
    ('E026', 'Marc Antony', 'Marketing', 77000.00),
    ('E027', 'Cecil Turtle', 'Engineering', 80000.00),
    ('E028', 'Mac Gopher', 'Sales', 71000.00),
    ('E029', 'Concord Condor', 'Marketing', 74000.00),
    ('E030', 'Egghead Jr.', 'Engineering', 87000.00)
]

conn.executemany('INSERT INTO sales VALUES (?, ?, ?, ?, ?)', sales_data)
conn.executemany('INSERT INTO customers VALUES (?, ?, ?, ?)', customers_data)
conn.executemany('INSERT INTO employees VALUES (?, ?, ?, ?)', employees_data)

conn.commit()
conn.close()
from pyscript import display
# Restaurant Order System using Python Data Types

# String data type
shop_name = "Orlock's Trading Tavern"
owner_name = "Orlock the Trader"

# Integer data type
year_established = 1013
year_since = 2025

# Float data type
tax_rate = 0.14 

# Boolean data type
has_delivery = True
is_dine_in = True
is_takeaway = True
has_built_in_wedding = True
has_fire_exits = False
is_free = False

display(shop_name, target="name1")
display(f"Owner: {owner_name}", target="owner")
display(f"Since {year_since}", target="since")
display("Menu Pricelist", target="heading1")
display(f"Open: {business_hours[0]} - {business_hours[1]}", target="openingHours")
display("Dine-in Available", target="orderType")

# List data type
product_names = ["Poutine", "Pumpkin soup", "Sunshine", "Fried Chicken"]
beverages = ["Normal Water", "Soda", "Magic Elixir", "Pork Soda"]
desserts = ["Ice Cream", "Assorted Fruitflies", "Red Velvet Cheesecake", "Ice Scramble"]
shakes = ["Mango Shake","Watermelon Shake","Vanilla Milkshake", "Chocolate Milkshake"]
weapons = ["Sword", "Axe", "Crossbow", "Wand", "Raygun", "Really cool looking kazoo"]
heros_for_hire = ["King", "Demon Hunter", "Knight", "Mage", "Pablo", "Sorceress"] 
magical_items = ["Magic lamp", "Immortality Pendant", "Powerful Space Crystals", "Pablos rent money",]
music = ["Arctic Monkeys Whatever People Say I Am, Thats What Im Not Vinyl LP", "Glass Animals How to Be a Human Being Limited Edition Vinyl", "Radiohead In Rainbows LP", "Peppa Pig Sing-Along Playlist CD LImited Edition", "Kpop Demon Hunters Motion Picture Soundtrack LP with Bonus Tracks"]
miscallaenious = ["matches", "shrek ice cream", "Davey Jones Locker key", "Portal to the Shadow Realm"]

# Tuple data type
business_hours = ("1:00 AM", "11 PM")
age_rate = ("-6","100000")

# Dictionary data type
menu_prices = {
    "Poutine": 120.00,
    "Pumpkin soup": 120.00,
    "Normal Water": 10.00,
    "Ice Cream": 70.03,
    "Assorted Fruitflies": 2000.00,
    "Red Velvet Cheesecake": 200.00,
    "Ice Scramble": 80.00, 
    "Mango Shake": 110.50,
    "Watermelon Shake": 110.50,
    "Vanilla Milkshake": 120.00,
    "Chocolate Milkshake": 120.00,
    "Sunshine": 1000.56,
    "Soda": 50.99,
    "Magic Elixir": 350.00,
    "Fried Chicken": 130.99,
    "Pork Soda": 41.60,
    "Sword": 20.00,
    "Axe": 25.00,
    "Crossbow": 30.00,
    "Wand": 200.00,
    "Raygun": 500.00,
    "Really cool looking kazoo": 30.00,
    "King": 20000.00,
    "Demon Hunter": 13.00,
    "Knight": 500.00,
    "Mage": 0.00,
    "Pablo": 10000.00,
    "Sorceress": 900.00,
    "Magic lamp": 20.00,
    "Immortality Pendant": 10000.00,
    "Powerful Space Crystals": 300.00,
    "Pablos rent money": 1.00,
    "Arctic Monkeys Whatever People Say I Am, Thats What Im Not Vinyl LP": 1500.00,
    "Glass Animals How to Be a Human Being Limited Edition Vinyl": 1500.00,
    "Radiohead In Rainbows LP": 3000.00,
    "Peppa Pig Sing-Along Playlist CD LImited Edition": 12000.00,
    "Kpop Demon Hunters Motion Picture Soundtrack LP with Bonus Tracks": 5000.00,
    "matches": 15000.00,
    "shrek ice cream": 100000.00,
    "Davey Jones Locker key": 5.00,
    "Portal to the Shadow Realm": 30.00

}

# Set data type
common_allergens = {"gluten", "dairy", "nuts", "insects", "garlic for vampires", "fruits", "water", "the sun"}

# Displaying restaurant information
display(restaurant_name, target="name1")
display(f"Owner: {owner_name}", target="owner")
display(f"Since {year_since}", target="since")
display(f"Menu Pricelist", target="heading1")

# Display menu items
display(product_names[0], target="prod1")
display(f"₱{menu_prices['Poutine']:.2f}", target="price1")
display(product_names[1], target="prod2")
display(f"₱{menu_prices['Pumpkin soup']:.2f}", target="price2")
display(beverages[0], target="prod3")
display(f"₱{menu_prices['Normal Water']:.2f}", target="price3")
display(desserts[0], target="prod4")
display(f"₱{menu_prices['Ice Cream']:.2f}", target="price4")
display(desserts[1], target="prod5")
display(f"₱{menu_prices['Assorted Fruitflies']:.2f}", target="price5")
display(desserts[2], target="prod6")
display(f"₱{menu_prices['Red Velvet Cheesecake']:.2f}", target="price6")
display(desserts[3], target="prod7")
display(f"₱{menu_prices['Ice Scramble']:.2f}", target="price7")
display(shakes[0], target="prod8")
display(f"₱{menu_prices['Mango Shake']:.2f}", target="price8")
display(shakes[1], target="prod9")
display(f"₱{menu_prices['Watermelon Shake']:.2f}", target="price9")
display(shakes[2], target="prod10")
display(f"₱{menu_prices['Vanilla Milkshake']:.2f}", target="price10")
display(shakes[3], target="prod11")
display(f"₱{menu_prices['Chocolate Milkshake']:.2f}", target="price11")
display(product_names[2], target="prod12")
display(f"₱{menu_prices['Sunshine']:.2f}", target="price12")
display(beverages[1], target="prod13")
display(f"₱{menu_prices['Soda']:.2f}", target="price13")
display(beverages[2], target="prod14")
display(f"₱{menu_prices['Magic Elixir']:.2f}", target="price14")
display(product_names[4], target="prod15")
display(f"₱{menu_prices['Fried Chicken']:.2f}", target="price15")
display(beverages[3], target="prod16")
display(f"₱{menu_prices['Pork Soda']:.2f}", target="price16")
display(weapons[0], target="prod17")
display(f"₱{menu_prices['Sword']:.2f}", target="price17")
display(weapons[1], target="prod18")
display(f"₱{menu_prices['Axe']:.2f}", target="price18)
display(weapons[2], target="prod19")
display(f"₱{menu_prices['Crossbow']:.2f}", target="price19)
display(weapons[3], target="prod20")
display(f"₱{menu_prices['Wand']:.2f}", target="price20")
display(weapons[4], target="prod21")
display(f"₱{menu_prices['Raygun']:.2f}", target="price21")
display(weapons[5], target="prod22")
display(f"₱{menu_prices['Really cool looking kazoo']:.2f}", target="price22")
display(heros_for_hire[0], target="prod23")
display(f"₱{menu_prices['King']:.2f}", target="price23")
display(heros_for_hire[1], target="prod24")
display(f"₱{menu_prices['Demon Hunter']:.2f}", target="price24")
display(heros_for_hire[2], target="prod25")
display(f"₱{menu_prices['Knight']:.2f}", target="price25")
display(heros_for_hire[3], target="prod26")
display(f"₱{menu_prices['Mage']:.2f}", target="price26")
display(heros_for_hire[4], target="prod27")
display(f"₱{menu_prices['Pablo']:.2f}", target="price27")
display(heros_for_hire[5], target="prod28")
display(f"₱{menu_prices['Sorceress']:.2f}", target="price28")
display(magical_items[0], target="prod29")
display(f"₱{menu_prices['Magic lamp']:.2f}", target="price29")
display(magical_items[1], target="prod30")
display(f"₱{menu_prices['Immortality Pendant']:.2f}", target="price30")
display(magical_items[2], target="prod31")
display(f"₱{menu_prices['Powerful Space Crystals']:.2f}", target
="price31")
display(magical_items[3], target="prod32")
display(f"₱{menu_prices['Pablos rent money']:.2f}", target
="price32")
display(music[0], target="prod33")
display(f"₱{menu_prices['Arctic Monkeys Whatever People Say I Am, Thats What Im Not Vinyl LP']:.2f}", target="price33")
display(music[1], target="prod34")
display(f"₱{menu_prices['Glass Animals How to Be a Human Being Limited Edition Vinyl']:.2f}", target="price34")
display(music[2], target="prod35")
display(f"₱{menu_prices['Radiohead In Rainbows LP']:.2f}",
    target="price35")
display(music[3], target="prod36")
display(f"₱{menu_prices['Peppa Pig Sing-Along Playlist CD LImited Edition']:.2f}", target="price36")
display(music[4], target="prod37")
display(f"₱{menu_prices['Kpop Demon Hunters Motion Picture Soundtrack LP with Bonus Tracks']:.2f}", target="price37")
display(miscallaenious[0], target="prod38")
display(f"₱{menu_prices['matches']:.2f}", target="price38")
display(miscallaenious[1], target="prod39")
display(f"₱{menu_prices['shrek ice cream']:.2f}", target="price39")
display(miscallaenious[2], target="prod40")
display(f"₱{menu_prices['Davey Jones Locker key']:.2f}", target="price40")
display(miscallaenious[3], target="prod41")
display(f"₱{menu_prices['Portal to the Shadow Realm']:.2f}", target="price41")


# Display additional information
display(f"Open: {business_hours[0]} - {business_hours[1]}", target="openingHours")


# Display order type

display(f"Dine-in Available", target="orderType")

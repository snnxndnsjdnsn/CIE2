import pytest 
def vehical_details(vnumber, name, type, date):
    result = (
        f"Vehical Number: {name}\n"
        f"Owner Name: {name}\n"
        f"Vehical Type: {type}\n"
        f"Year of manufacture: {date}"
    )
    return result

if __name__ == "__main__":
    vnumber = "KA6332"
    name = "Sam"
    type = "car"
    date = "2023"

    print(vehical_details(vnumber, name, type, date))